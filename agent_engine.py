"""5-Node Agent Pipeline supporting 2-Round Clue-Driven Branching, SSE Streaming, and DeepSeek FC."""

import json
import re
import threading
import time
from typing import Any, Dict, Iterator, List, Optional, Tuple
import urllib.error
import urllib.request

import rules
from store_data import StoreDatabase
import tools


TOOL_LABELS: Dict[str, str] = {
    "query_business_funnel": "拉取门店经营漏斗与活跃渠道大盘",
    "query_reviews_feedback": "检索顾客评价与差评语义聚类",
    "query_ingredient_ledger": "核查品控开盒台账与效期批次",
    "query_marketing_and_competitors": "拉取抖音投流与同品类脱敏大盘",
}


def _execute_with_lock(
    db: StoreDatabase,
    tool_name: str,
    arguments: Dict[str, Any],
    lock: Optional[threading.Lock] = None,
) -> Dict[str, Any]:
    if lock is not None:
        with lock:
            return tools.execute_tool(db, tool_name, arguments)
    return tools.execute_tool(db, tool_name, arguments)


def _split_natural_chunks(text: str) -> List[str]:
    """Split text into natural phrase/punctuation chunks for smooth SSE streaming."""
    if not text:
        return []
    tokens = re.split(r"([，。！？；：\n]+)", text)
    chunks: List[str] = []
    buf = ""
    for tok in tokens:
        if not tok:
            continue
        buf += tok
        if len(buf) >= 12 or tok.endswith("\n") or any(p in tok for p in "。！？；"):
            chunks.append(buf)
            buf = ""
    if buf:
        chunks.append(buf)
    return chunks


def _synthesize_what_if_replace(computed: Dict[str, Any]) -> str:
    ing = computed.get("ingredients", {})
    rev = computed.get("reviews", {})
    fun = computed.get("funnel", {})
    batches = ing.get("batches", [])
    expired = ing.get("expired", [])
    expiring = ing.get("expiring", [])

    lines: List[str] = []
    if not expired and not expiring:
        lines.append("### 推演结论：当前台账全部批次已处于新鲜期")
        lines.append(
            f"- **品控状态**：台账中 {ing.get('total', len(batches))} 批食材均在安全效期内，已无超时或临期风险。"
        )
        if rev:
            lines.append(
                f"- **后续恢复节奏**：当前近7天评分 **{rev.get('rating')}** 分（差评 **{rev.get('negative_count')}** 条），"
                "建议配合老客回访或致歉换购券加速稀释历史差评，后续 3–5 天复购将逐步回暖。"
            )
        return "\n".join(lines)

    abn_names = [
        f"「{b['name']}」（{b['batch_id']} / {b.get('supplier', '未登记供应商')}，{'已超时 ' + str(abs(b['remaining_hours'])) + 'h' if b['status'] == 'expired' else '仅剩 ' + str(b['remaining_hours']) + 'h'}）"
        for b in (expired + expiring)
    ]
    linked = sorted({sku for b in (expired + expiring) for sku in b.get("linked_skus", [])})
    linked_str = "、".join([f"「{s}」" for s in linked]) or "相关主力轻食碗"

    lines.append("### 换新批次后的影响推演（基于当前门店实时数据）")
    lines.append(f"- **立即生效**：下架并更换 {'、'.join(abn_names)} 后，{linked_str} 的口感与氧化隐患会即刻消除，品控台账异常清零。")
    if rev:
        lines.append(
            f"- **差评止血**：近7天累计 **{rev.get('negative_count')} 条**差评（评分跌至 **{rev.get('rating')}**），换新后可直接阻断同因品质差评继续新增。"
        )
    if fun:
        lines.append(
            f"- **复购与周卡挽回**：目前老客复购率为 **{fun.get('repeat_rate')}%**（较上期 {fun.get('repeat_rate_pp'):+}pp）、"
            f"周卡续费率为 **{fun.get('pass_renewal_rate')}%**（较上期 {fun.get('pass_renewal_pp'):+}pp）。"
            "仅靠换批次能止损未来订单，建议同步批准下方的**「8元致歉换购券」**触达受损周卡老客，加速把续费拉回常态。"
        )
    lines.append("- **预期边界**：历史已生成的差评和 7 天累计评分不会瞬间清零，需随未来 3–5 天新鲜出餐评价逐步修复。")
    return "\n".join(lines)


def _synthesize_sku_specific(
    slots: Dict[str, Any],
    computed: Dict[str, Any],
    user_message: str,
) -> str:
    skus = computed.get("skus", [])
    sku_focus = slots.get("sku_focus", "")
    matched_sku: Optional[Dict[str, Any]] = None
    for s in skus:
        if (sku_focus and sku_focus in s["name"]) or any(w in s["name"] for w in ["三文鱼", "牛油果", "周卡"] if w in user_message):
            matched_sku = s
            break
    if not matched_sku and skus:
        matched_sku = skus[0]

    if not matched_sku:
        return "暂未检索到对应单品销量明细，请先展开漏斗数据核对。"

    name = matched_sku["name"]
    pct = matched_sku["pct"]
    orders = matched_sku["orders"]
    prev_orders = matched_sku["prev_orders"]
    rev_amt = matched_sku.get("revenue", 0)
    price = matched_sku.get("unit_price", 0)

    ing = computed.get("ingredients", {})
    batches = ing.get("batches", [])
    linked_batches = [
        b for b in batches
        if any(sku in name or name in sku for sku in b.get("linked_skus", []))
        or ("三文鱼" in name and "三文鱼" in b["name"])
        or ("牛油果" in name and "牛油果" in b["name"])
        or ("鸡胸" in name and "鸡胸" in b["name"])
    ]
    rev = computed.get("reviews", {})
    matched_reviews = rev.get("matched_items") or []

    lines: List[str] = []
    if pct is not None and pct > -10.0:
        lines.append(f"### 单品诊断：「{name}」当前表现稳健，未受明显拖累")
    else:
        lines.append(f"### 单品诊断：「{name}」近7天销量明显下滑（{pct:+}%）")

    lines.append(
        f"- **动销数据**：近7天售出 **{orders} 单**（上期 {prev_orders} 单，环比 **{pct:+}%**），"
        f"贡献营收 **¥{rev_amt:,}**，单价 ¥{price}。"
    )

    if linked_batches:
        b_desc = []
        for b in linked_batches:
            st = (
                f"已超时 {abs(b['remaining_hours'])}h"
                if b["status"] == "expired"
                else f"临期仅剩 {b['remaining_hours']}h"
                if b["status"] == "expiring"
                else f"新鲜（剩余 {b['remaining_hours']}h）"
            )
            sup = f"，供应商 {b['supplier']}" if b.get("supplier") else ""
            b_desc.append(f"{b['name']}（{b['batch_id']}{sup}，{st}）")
        lines.append(f"- **关联原料批次**：{'；'.join(b_desc)}。")

    if rev:
        if "三文鱼" in name:
            sal_bad = [r for r in matched_reviews if r.get("rating", 5) <= 2]
            if not sal_bad:
                lines.append("- **口碑核验**：近7天未检出针对「三文鱼」的品质差评，口感口碑健康。")
            else:
                lines.append(f"- **口碑核验**：检出 {len(sal_bad)} 条三文鱼相关低分评价，需关注出餐细节。")
        else:
            lines.append(f"- **口碑核验**：关联评论区共 {rev.get('negative_count', 0)} 条差评，门店当前评分 {rev.get('rating')} 分。")

    if pct is not None and pct > -10.0:
        lines.append(f"- **经营建议**：可把「{name}」作为近期稳住复购与周卡核销的优先推荐单品。")
    return "\n".join(lines)


def _synthesize_channel_compare(computed: Dict[str, Any]) -> str:
    channels = computed.get("channels", {})
    if not channels:
        return "暂未获取到分渠道对比数据。"

    lines = ["### 渠道表现拆解（基于当前已接入平台口径）"]
    for ch in channels.values():
        c_pct = ch.get("revenue_pct", 0)
        lines.append(
            f"- **{ch.get('label', '')}**：近7天营收 **¥{ch.get('revenue', 0):,}**（上期 ¥{ch.get('prev_revenue', 0):,}，环比 **{c_pct:+}%**），"
            f"订单 **{ch.get('orders', 0)} 单**（上期 {ch.get('prev_orders', 0)} 单），老客复购 **{ch.get('repeat_rate', 0)}%**（{ch.get('repeat_pp', 0):+}pp）。"
        )

    if not any(k in channels for k in ("meituan", "eleme", "jd")):
        lines.append("- **跨平台口径提示**：当前默认仅展示原生「抖音本地生活」数据；美团、饿了么与京东外卖近30天报表已预置就绪，可在左侧「经营口碑」勾选合并或更新上传。")
    else:
        rev = computed.get("reviews", {})
        items = rev.get("items", [])
        if items:
            ext_rev = sum(1 for r in items if r.get("platform") in ("meituan", "eleme", "jd"))
            dy_rev = len(items) - ext_rev
            lines.append(f"- **评价样本分布**：活跃口径共含抖音评价 **{dy_rev} 条**、外部导入平台评价 **{ext_rev} 条**。")

    return "\n".join(lines)


def _synthesize_batch_detail(computed: Dict[str, Any], user_message: str) -> str:
    ing = computed.get("ingredients", {})
    batches = ing.get("batches", [])
    if not batches:
        return "品控台账暂无批次记录。"

    abnormal = [b for b in batches if b["status"] in ("expired", "expiring")]
    lines: List[str] = []
    if abnormal:
        top = abnormal[0]
        lines.append(
            f"### 品控批次溯源：已定位「{top['name']}」异常批次 `{top['batch_id']}`"
        )
        for b in abnormal:
            state_txt = (
                f"已超时 **{abs(b['remaining_hours'])} 小时**（过期）"
                if b["status"] == "expired"
                else f"临期仅剩 **{b['remaining_hours']} 小时**"
            )
            sup = f"供应商 **{b['supplier']}**，" if b.get("supplier") else ""
            lines.append(
                f"- **{b['name']}（`{b['batch_id']}`）**：{sup}开盒时间 `{b['opened_at']}`，保质期 {b['shelf_life_hours']}h，当前 {state_txt}；"
                f"关联菜品：{'、'.join(b.get('linked_skus', []))}。"
            )
        normal = [b for b in batches if b["status"] == "normal"]
        if normal:
            n_str = "、".join([f"{b['name']}（{b['batch_id']}，剩余 {b['remaining_hours']}h）" for b in normal])
            lines.append(f"- **其余正常批次**：{n_str}。")
        lines.append("- **源头建议**：如同一供应商近期连续出现口感/保鲜异常，可在「品控台账」核对进货记录，考虑更换供应商或缩减单次拆盒量。")
    else:
        lines.append("### 品控批次核查：当前全部批次均在新鲜安全期内")
        for b in batches:
            lines.append(
                f"- **{b['name']}（`{b['batch_id']}`）**：开盒 `{b['opened_at']}`，剩余 **{b['remaining_hours']}h**（正常）。"
            )

    rev = computed.get("reviews", {})
    if rev and rev.get("negative_count", 0) > 0:
        lines.append(
            f"- **关联口碑**：评论区近期有 **{rev['negative_count']} 条**差评，可点下方按钮或右侧卡片一键更换新批次。"
        )
    return "\n".join(lines)


def _synthesize_benchmark_detail(computed: Dict[str, Any], user_message: str) -> str:
    bench = computed.get("market_benchmark") or {}
    mkt = computed.get("marketing", {})
    fun = computed.get("funnel", {})
    if not bench:
        return "暂未获取到同品类脱敏大盘对标数据。"

    lines: List[str] = []
    med = bench.get("median_bundle_price", 38.0)
    avg_p = bench.get("avg_bundle_price", 38.6)
    p25 = bench.get("p25_bundle_price", 35.0)
    pool = bench.get("sample_pool_size", 18)
    pct_lbl = bench.get("overall_percentile_label", f"第 {bench.get('overall_rank', 10)}/{pool} 位")

    if bench.get("price_war_active") or med <= 33.5:
        lines.append(f"### 同品类脱敏大盘异动：500m 中位价下探至 ¥{med}（本店综合 {pct_lbl}）")
    else:
        lines.append(f"### 同品类脱敏大盘平稳：500m 中位价 ¥{med}（本店综合 {pct_lbl}）")

    lines.append(
        f"- **大盘价格带（样本池 {pool} 家 · 不披露单店）**：商圈均值 **¥{avg_p}**、中位数 **¥{med}**、P25 低价线 **¥{p25}**；"
        f"低价套餐占比 **{bench.get('low_price_bundle_share_pct', 18)}%**。"
    )
    if mkt:
        lines.append(
            f"- **本店投流对照**：千川 CTR **{mkt['ad_ctr']}%**（上期 {mkt['prev_ad_ctr']}%），"
            f"GMV ROI **{mkt['ad_roi']}** / 净 ROI **{mkt['net_roi']}**，达人核销 {mkt['kol_orders']} 单。"
        )
    if fun:
        lines.append(
            f"- **进店与新客表现**：曝光进店率 **{fun['visit_rate']}%**（{fun['visit_rate_pp']:+}pp），"
            f"新客订单 **{fun['new_customer_orders']} 单**（{fun['new_orders_pct']:+}%）。"
        )
    return "\n".join(lines)


def _synthesize_local_reply(
    slots: Dict[str, Any],
    verdict: Dict[str, Any],
    tool_results: Dict[str, Dict[str, Any]],
    user_message: str = "",
    branch_decision: Optional[Dict[str, Any]] = None,
) -> str:
    """Crisp, executive, tailored diagnosis grounded strictly in live tool results (zero emoji)."""
    if slots.get("intent") == "out_of_scope":
        return (
            "我是「商家经营助手」AI 助理（当前服务门店：春信轻食 · 上海杨浦店），目前专注于门店经营诊断、品控批次溯源、"
            "评价分析以及自有投流与同品类大盘对标。\n\n你可以问我：**“近7天全渠道生意为什么变差了？”**"
        )

    computed = verdict.get("computed", {})
    gaps = verdict.get("data_gaps", [])
    qfocus = slots.get("question_focus", "general")

    # Handle tailored free-form follow-up topics when required data is present without fatal gaps
    if not (gaps and "funnel" not in computed and qfocus not in ("batch_detail", "benchmark_detail", "what_if_replace")):
        if qfocus == "what_if_replace" and "ingredients" in computed:
            return _synthesize_what_if_replace(computed)
        if qfocus == "sku_specific" and "skus" in computed:
            return _synthesize_sku_specific(slots, computed, user_message)
        if qfocus == "channel_compare" and "channels" in computed:
            return _synthesize_channel_compare(computed)
        if qfocus == "batch_detail" and "ingredients" in computed:
            return _synthesize_batch_detail(computed, user_message)
        if qfocus == "benchmark_detail" and "market_benchmark" in computed:
            return _synthesize_benchmark_detail(computed, user_message)

    lines: List[str] = []
    anomalies = verdict.get("anomalies", [])
    healthy = verdict.get("healthy_dimensions", [])
    causes = verdict.get("primary_causes", [])

    if gaps and "funnel" not in computed and len(computed) == 0:
        lines.append("### 核心判断：关键数据样本不足或工具异常，暂不做武断归因")
    elif causes:
        lines.append(f"### 核心判断：{causes[0]}")
    else:
        lines.append("### 核心判断：已完成跨模块经营体检")

    f = computed.get("funnel")
    if f:
        net_p = f.get("net_profit", 0)
        gm = f.get("gross_margin_pct", 62.0)
        waste = f.get("ingredient_waste_cost", 420)
        lines.append(
            f"- **大盘与净毛利**：近7天营收 **¥{f['revenue']:,}**（较上期 **{f['revenue_pct']:+}%**），"
            f"毛利率 **{gm}%**、食材损耗 ¥{waste:,}，估算净毛利 **¥{net_p:,}**（较上期 {f.get('net_profit_pct', 0):+}%）。"
        )
        lines.append(
            f"- **漏斗定位**：新客 **{f['new_customer_orders']} 单**（{f['new_orders_pct']:+}%），"
            f"老客复购 **{f['repeat_rate']}%**（{f['repeat_rate_pp']:+}pp），"
            f"周卡续费 **{f['pass_renewal_rate']}%**（{f['pass_renewal_pp']:+}pp）。"
        )

    sku_drops = computed.get("sku_drops", [])
    if sku_drops:
        sku_str = "、".join([f"「{s['name']}」({s['pct']:+}%)" for s in sku_drops])
        lines.append(f"- **拖累单品**：{sku_str} 下滑最集中。")

    crit = [a for a in anomalies if a["code"] != "revenue_drop"]
    if crit:
        lines.append("\n**关键归因摘要**")
        for a in crit[:3]:
            lines.append(f"- **{a['title']}** — {a['detail']}")

    if healthy:
        lines.append(f"\n**已排除项**：{healthy[0]}" + (f"；{healthy[1]}" if len(healthy) > 1 else "") + "。")

    if gaps:
        lines.append("\n### 数据缺口与工具异常（未脑补）")
        for g in gaps:
            lines.append(f"- {g}")

    return "\n".join(lines)


def _call_deepseek_chat(
    api_key: str,
    messages: List[Dict[str, Any]],
    tool_schemas: Optional[List[Dict[str, Any]]] = None,
    base_url: str = "https://api.deepseek.com/chat/completions",
    model: str = "deepseek-chat",
) -> Dict[str, Any]:
    payload: Dict[str, Any] = {
        "model": model,
        "messages": messages,
        "temperature": 0.2,
    }
    if tool_schemas:
        payload["tools"] = tool_schemas
        payload["tool_choice"] = "auto"

    req = urllib.request.Request(
        base_url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=35) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _select_used_memories(
    db: StoreDatabase,
    tool_calls_log: List[Dict[str, Any]],
    branch_decision: Optional[Dict[str, Any]],
    reply: str,
) -> List[Dict[str, str]]:
    """Select which enabled long-term memories are contextually relevant to this turn."""
    enabled = [m for m in (getattr(db, "memories", None) or []) if m.get("enabled")]
    if not enabled:
        return []
    tools_set = {t.get("tool") for t in tool_calls_log}
    branch_type = (branch_decision or {}).get("branch_type", "")
    picked: List[Dict[str, str]] = []
    for m in enabled:
        cat = m.get("category", "")
        if cat == "货源偏好" and ("query_ingredient_ledger" in tools_set or "牛油果" in reply or "鸡胸" in reply):
            picked.append({"id": m["id"], "category": cat, "content": m["content"]})
        elif cat == "经营原则" and (
            "query_marketing_and_competitors" in tools_set
            or branch_type in ("acquisition_marketing", "weather_delivery")
            or "致歉券" in reply
            or "打折" in reply
        ):
            picked.append({"id": m["id"], "category": cat, "content": m["content"]})
        elif cat == "运力经验" and (branch_type == "weather_delivery" or "雨" in reply or "置休" in reply):
            picked.append({"id": m["id"], "category": cat, "content": m["content"]})
        elif cat == "口径习惯" and "query_business_funnel" in tools_set:
            picked.append({"id": m["id"], "category": cat, "content": m["content"]})
        elif cat == "消耗周期" and "query_ingredient_ledger" in tools_set:
            picked.append({"id": m["id"], "category": cat, "content": m["content"]})
    if not picked:
        picked = [{"id": m["id"], "category": m.get("category", ""), "content": m["content"]} for m in enabled[:2]]
    return picked[:3]


def _build_historical_comparison(
    db: StoreDatabase,
    tool_calls_log: List[Dict[str, Any]],
    branch_decision: Optional[Dict[str, Any]],
    verdict: Dict[str, Any],
    reply: str,
    write_blocked: bool,
) -> Optional[Dict[str, Any]]:
    """Compare current live diagnosis against the most relevant past conversation in chat_history."""
    if write_blocked:
        return {
            "blocked": True,
            "reason": "本次数据样本不足或接口降级，暂不与历史对话横向对比，且本次不写入历史归档。",
        }

    history_items = getattr(db, "chat_history", None) or []
    tools_set = {t.get("tool") for t in tool_calls_log}
    branch_type = (branch_decision or {}).get("branch_type", "")
    f = db.data.get("funnel", {})
    r = db.data.get("reviews", {})
    m = db.data.get("marketing", {})

    def _find_by_topic(topic: str) -> Optional[Dict[str, Any]]:
        for h in history_items:
            if h.get("is_preset") and h.get("topic") == topic:
                return h
        return None

    # 1. Weather / Rain anti-misjudgment (strictly driven by branch or real rain_pause signal, never negative exclusions)
    if branch_type == "weather_delivery" or bool(db.data.get("weather_ops", {}).get("had_rain_pause")):
        ref = _find_by_topic("weather")
        if ref:
            rev_pct = round((f.get("revenue", 0) - f.get("prev_revenue", 1)) / max(1, f.get("prev_revenue", 1)) * 100, 1)
            return {
                "blocked": False,
                "history_id": ref["id"],
                "history_title": ref["title"],
                "history_date": ref.get("date_short", "11-18"),
                "folder": ref.get("folder", "履约天气"),
                "status_label": "同类规律复现 · 保持稳健",
                "status_tone": "green",
                "past_metrics": ref.get("metrics_brief", "雨天午市大盘 -14% · 未盲目打折次日回稳"),
                "current_metrics": f"近7日整体仅 {rev_pct:+}% · 评分 {r.get('rating', 4.8)} 分 · 仅单日暴雨短时置休",
                "delta_summary": "与 11-18 雨天排查表现高度一致：上次坚持不打折次日即自然回弹，本次继续维持正价即可。",
            }

    # 2. Marketing / Benchmark / Acquisition (driven by branch/tools, not generic mentions)
    if (
        branch_type == "acquisition_marketing"
        or "query_marketing_and_competitors" in tools_set
    ):
        ref = _find_by_topic("marketing")
        if ref:
            net_roi = m.get("net_roi", m.get("ad_roi", 1.5))
            ctr = m.get("ad_ctr", 3.8)
            new_ord = f.get("new_customer_orders", 138)
            worse = float(net_roi) < 1.1 or float(ctr) < 2.8
            return {
                "blocked": False,
                "history_id": ref["id"],
                "history_title": ref["title"],
                "history_date": ref.get("date_short", "11-22"),
                "folder": ref.get("folder", "投流大盘"),
                "status_label": "较 11-22 明显滑坡" if worse else "与 11-22 同样稳健",
                "status_tone": "red" if worse else "green",
                "past_metrics": ref.get("metrics_brief", "千川净 ROI 1.68 · CTR 4.1% · 新客 142 单"),
                "current_metrics": f"净 ROI {net_roi} · CTR {ctr}% · 新客 {new_ord} 单",
                "delta_summary": (
                    "相比 11-22 盈利期，当前旧素材持续老化且叠加商圈低价分流，净 ROI 已跌破保本线，需立即停损换新素材。"
                    if worse
                    else "相比 11-22 复盘基线，投流效率与新客转化保持在健康盈利区间，可继续沿用当前投放节奏。"
                ),
            }

    # 3. Quality / Reviews / Ingredients (default primary store story)
    if (
        "query_ingredient_ledger" in tools_set
        or "query_reviews_feedback" in tools_set
        or "query_business_funnel" in tools_set
    ):
        ref = _find_by_topic("quality")
        if ref:
            neg = int(r.get("negative_count", 0))
            rating = r.get("rating", 4.8)
            pass_renew = f.get("pass_renewal_rate", 27.5)
            abn_ing = sum(1 for b in db.data.get("ingredients", []) if b.get("status") != "normal")
            if neg <= 2 and abn_ing == 0:
                tone, label = "green", "较 11-26 明显好转"
                delta = "相比 11-26 初现 2 条牛油果苗头差评，当前台账已全部新鲜、差评清零回稳，整改措施已见效。"
            else:
                tone, label = "red", "较 11-26 持续恶化"
                delta = f"11-26 初查时仅 2 条口感苗头反馈；本次差评扩至 {neg} 条且仍有 {abn_ing} 批异常食材，拖累周卡复购，必须立刻换批止损。"
            return {
                "blocked": False,
                "history_id": ref["id"],
                "history_title": ref["title"],
                "history_date": ref.get("date_short", "11-26"),
                "folder": ref.get("folder", "品控口碑"),
                "status_label": label,
                "status_tone": tone,
                "past_metrics": ref.get("metrics_brief", "差评 2 条 · 周卡核销 71.2% · 评分 4.58"),
                "current_metrics": f"差评 {neg} 条 · 评分 {rating} · 异常批次 {abn_ing} 批 · 周卡续费 {pass_renew}%",
                "delta_summary": delta,
            }

    return None


def _run_deepseek_reasoning_stream(
    db: StoreDatabase,
    user_message: str,
    history: List[Dict[str, Any]],
    slots: Dict[str, Any],
    api_key: str,
    lock: Optional[threading.Lock] = None,
) -> Iterator[Tuple[str, Dict[str, Any]]]:
    """Run real DeepSeek Function Calling loop with 2-round clue branching, guards, and SSE events."""
    enabled_mems = [m for m in (getattr(db, "memories", None) or []) if m.get("enabled")]
    mem_block = ""
    if enabled_mems:
        mem_lines = "\n".join([f"- [{m['category']}] {m['content']}" for m in enabled_mems[:6]])
        mem_block = (
            "\n\n【门店长期记忆（仅用于遵循老板经营原则与偏好；严禁代替本轮实时工具数据，一切数字以工具返回为准）】\n"
            + mem_lines
        )

    system_prompt = (
        "你是「商家经营助手」AI 助理，当前已登录的服务门店是「春信轻食 FreshBowl · 上海杨浦店」。请用克制、干练、老板听得懂的语言总结结论，禁用 Emoji。\n"
        "严格执行以下规则：\n"
        "1. 分层查数：Round 1 优先只查主线索工具；Round 2 根据线索按需补查（复购/周卡跌只查评价与品控，跳过营销大盘；新客/进店跌只查营销大盘，跳过品控；雨天置休微跌只查评价，并在正文明确劝阻「切勿因单日雨天波动盲目打折」）。\n"
        "2. 禁止编造与重试：严禁编造未返回的数字、差评或批次；遇到 error(503) 或 insufficient_data 立即停止重调，如实说明缺口。\n"
        "3. 隐私边界与溯源：仅可引用同品类脱敏大盘的排名/均值/中位数/P25，严禁编造具体竞品店名；涉及超期/临期批次时，必须点明批次号及进货供应商，提示从源头换批或换供。\n"
        "4. 篇幅红线：最终回复严格控制在 180 字以内（1句核心判断 + 2-3条带数字短句 + 1句已排除项），下方会自动挂载审批卡与 Todo。"
        + mem_block
    )

    messages: List[Dict[str, Any]] = [{"role": "system", "content": system_prompt}]
    for h in history[-6:]:
        if h.get("role") in ("user", "assistant") and h.get("content"):
            messages.append({"role": h["role"], "content": h["content"]})

    user_with_slots = f"{user_message}\n[系统已识别口径: date_range={slots['date_range']}, channel={slots['channel']}, segment={slots['segment']}]"
    messages.append({"role": "user", "content": user_with_slots})

    r1_plan_names = {p["name"] for p in rules.plan_round1_tools(slots)}
    r1_schemas = [s for s in tools.TOOL_SCHEMAS if s["function"]["name"] in r1_plan_names] or tools.TOOL_SCHEMAS

    tool_calls_log: List[Dict[str, Any]] = []
    tool_results_map: Dict[str, Dict[str, Any]] = {}
    failed_tools_seen = set()
    final_text = ""
    branch_decision: Optional[Dict[str, Any]] = None
    max_tool_round = 1
    hit_critical_gap = False

    for round_idx in range(1, 5):
        if round_idx == 1:
            active_schemas: Optional[List[Dict[str, Any]]] = r1_schemas
        elif round_idx == 2 and branch_decision and branch_decision.get("next_tools"):
            allowed_r2 = set(branch_decision["next_tools"]) - failed_tools_seen - set(tool_results_map.keys())
            active_schemas = [s for s in tools.TOOL_SCHEMAS if s["function"]["name"] in allowed_r2]
        else:
            active_schemas = [
                s
                for s in tools.TOOL_SCHEMAS
                if s["function"]["name"] not in failed_tools_seen
                and s["function"]["name"] not in tool_results_map
            ]
        if not active_schemas:
            break

        resp = _call_deepseek_chat(api_key, messages, active_schemas)
        choice = resp["choices"][0]["message"]
        tcalls = choice.get("tool_calls") or []

        if not tcalls:
            if tool_results_map and round_idx > 1:
                verdict_pre = rules.evaluate_findings(tool_results_map, slots)
                guard_msg = {
                    "role": "system",
                    "content": (
                        "【Node 4 固定规则精确算账与熔断校验摘要，最终回复严格控制在180字内并遵守以下精确数字与缺口】\n"
                        + json.dumps(
                            {
                                "anomalies": verdict_pre.get("anomalies", []),
                                "healthy_dimensions": verdict_pre.get("healthy_dimensions", []),
                                "data_gaps": verdict_pre.get("data_gaps", []),
                                "primary_causes": verdict_pre.get("primary_causes", []),
                            },
                            ensure_ascii=False,
                        )
                    ),
                }
                messages.append(guard_msg)
                resp_checked = _call_deepseek_chat(api_key, messages, None)
                final_text = resp_checked["choices"][0]["message"].get("content") or choice.get("content") or ""
            else:
                final_text = choice.get("content") or ""
            break

        messages.append(choice)
        max_tool_round = max(max_tool_round, round_idx)
        executed_in_round: List[str] = []

        for tc in tcalls:
            fn_name = tc["function"]["name"]
            if fn_name in failed_tools_seen:
                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tc["id"],
                        "content": json.dumps(
                            {"status": "error", "tool": fn_name, "error": "该工具本轮已故障降级，禁止重复重试。"},
                            ensure_ascii=False,
                        ),
                    }
                )
                continue
            try:
                fn_args = json.loads(tc["function"].get("arguments") or "{}")
            except json.JSONDecodeError:
                fn_args = {}
            yield (
                "tool_start",
                {
                    "round": round_idx,
                    "tool": fn_name,
                    "arguments": fn_args,
                    "label": TOOL_LABELS.get(fn_name, fn_name),
                },
            )
            res = _execute_with_lock(db, fn_name, fn_args, lock=lock)
            tool_calls_log.append(res)
            tool_results_map[fn_name] = res
            executed_in_round.append(fn_name)
            if res.get("status") == "error":
                failed_tools_seen.add(fn_name)
            if res.get("status") == "insufficient_data" and fn_name == "query_business_funnel":
                hit_critical_gap = True
            partial_widgets = ["funnel"] if fn_name == "query_business_funnel" and res.get("status") == "ok" else []
            yield (
                "tool_done",
                {
                    "round": round_idx,
                    "tool": fn_name,
                    "result": res,
                    "partial_widgets": partial_widgets,
                },
            )
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tc["id"],
                    "content": json.dumps(res, ensure_ascii=False),
                }
            )

        if hit_critical_gap:
            all_tools = [s["function"]["name"] for s in tools.TOOL_SCHEMAS]
            branch_decision = {
                "round": round_idx,
                "branch_type": "fault_fallback",
                "branch_reason": "Node 4 熔断触发：核心漏斗样本不足（仅1天局部数据且缺基线），停止继续追查避免强行归因。",
                "next_tools": [],
                "skipped_tools": [t for t in all_tools if t not in tool_results_map],
                "skipped_reason": "核心大盘样本不足，已熔断退出",
            }
            yield ("branch_decision", branch_decision)
            break

        if round_idx == 1 and "query_business_funnel" in tool_results_map:
            branch_decision = rules.decide_branch_from_round1(
                {"query_business_funnel": tool_results_map["query_business_funnel"]},
                slots,
            )
            yield (
                "branch_decision",
                {
                    "round": branch_decision["round"],
                    "branch_type": branch_decision["branch_type"],
                    "branch_reason": branch_decision["branch_reason"],
                    "next_tools": branch_decision["next_tools"],
                    "skipped_tools": branch_decision["skipped_tools"],
                    "skipped_reason": branch_decision["skipped_reason"],
                },
            )
            if not branch_decision.get("next_tools"):
                break
            messages.append(
                {
                    "role": "system",
                    "content": (
                        f"【第 1 轮漏斗分叉指导】{branch_decision['branch_reason']} "
                        f"请仅补充调用：{', '.join(branch_decision['next_tools'])}；"
                        f"跳过无关维度：{', '.join(branch_decision.get('skipped_tools') or [])}。"
                    ),
                }
            )
        elif round_idx >= 2 and executed_in_round and branch_decision is not None:
            branch_decision["next_tools"] = executed_in_round

    if not tool_results_map and not hit_critical_gap:
        for p in rules.plan_round1_tools(slots):
            yield (
                "tool_start",
                {
                    "round": 1,
                    "tool": p["name"],
                    "arguments": p["arguments"],
                    "label": TOOL_LABELS.get(p["name"], p["name"]),
                },
            )
            res = _execute_with_lock(db, p["name"], p["arguments"], lock=lock)
            tool_calls_log.append(res)
            tool_results_map[p["name"]] = res
            yield ("tool_done", {"round": 1, "tool": p["name"], "result": res, "partial_widgets": []})

    verdict = rules.evaluate_findings(tool_results_map, slots)
    if not final_text and tool_results_map:
        guard_msg = {
            "role": "system",
            "content": (
                "【Node 4 固定规则精确算账与熔断校验摘要，请严格按此总结，控制在180字内，严禁编造缺失维度】\n"
                + json.dumps(
                    {
                        "anomalies": verdict.get("anomalies", []),
                        "healthy_dimensions": verdict.get("healthy_dimensions", []),
                        "data_gaps": verdict.get("data_gaps", []),
                        "primary_causes": verdict.get("primary_causes", []),
                    },
                    ensure_ascii=False,
                )
            ),
        }
        messages.append(guard_msg)
        resp_final = _call_deepseek_chat(api_key, messages, None)
        final_text = resp_final["choices"][0]["message"].get("content") or ""
    if not final_text:
        final_text = _synthesize_local_reply(slots, verdict, tool_results_map, user_message, branch_decision)

    yield (
        "_deepseek_done",
        {
            "reply": final_text,
            "tool_calls": tool_calls_log,
            "tool_results_map": tool_results_map,
            "verdict": verdict,
            "branch_decision": branch_decision,
            "round_count": max_tool_round,
        },
    )


def stream_5_node_pipeline(
    db: StoreDatabase,
    user_message: str,
    history: Optional[List[Dict[str, Any]]] = None,
    clarification_count: int = 0,
    llm_config: Optional[Dict[str, Any]] = None,
    lock: Optional[threading.Lock] = None,
    simulate_pacing: bool = True,
) -> Iterator[Tuple[str, Dict[str, Any]]]:
    """Execute the 5-Node 2-Round Branching Pipeline, yielding SSE (event_name, payload) pairs."""
    hist = history or []
    cfg = llm_config or {"mode": "local", "api_key": ""}

    def _data_version() -> int:
        if lock is not None:
            with lock:
                return db.data_version
        return db.data_version

    # Node 1: Intent & Slot Validation
    slots = rules.analyze_intent_and_slots(user_message, hist, clarification_count)
    node1 = {
        "id": 1,
        "name": "意图与槽位校验",
        "owner": "LLM + 规则",
        "status": "done",
        "detail": f"意图={slots['intent']} · {slots['slot_note']}",
    }
    yield ("node_update", {"node": node1})
    yield ("thought", {"text": f"已完成意图与槽位校验（{slots['slot_note']}）"})

    # Node 2: Clarification check
    if slots["needs_clarification"]:
        if clarification_count == 0:
            clarification_text = "收到，为了精准定位原因、避免泛泛查表，你这轮想先从哪个口径切入？"
        else:
            clarification_text = (
                "没关系，不用记具体维度。你可以直接点下面任意一个推荐方向"
                "（或回复“都看”，我会立即按近7天全渠道帮你全面排查）："
            )
        node2 = {
            "id": 2,
            "name": "主动信息澄清",
            "owner": "LLM + 规则(<=2轮)",
            "status": "waiting",
            "detail": f"第 {clarification_count + 1} 轮澄清等待确认",
        }
        nodes = [
            node1,
            node2,
            {"id": 3, "name": "多源工具拉取", "owner": "LLM + Tools", "status": "skipped", "detail": "待澄清后执行"},
            {"id": 4, "name": "规则校验与归因", "owner": "规则 + LLM", "status": "skipped", "detail": "待取数后执行"},
            {"id": 5, "name": "建议与画布编排", "owner": "LLM + 规则", "status": "skipped", "detail": "待归因后执行"},
        ]
        yield ("node_update", {"node": node2})
        for chunk in _split_natural_chunks(clarification_text):
            yield ("text_delta", {"delta": chunk})
            if simulate_pacing:
                time.sleep(0.02)

        yield (
            "final_payload",
            {
                "mode_used": "local_rule",
                "needs_clarification": True,
                "clarification_options": slots["clarification_options"],
                "reply": clarification_text,
                "slots": slots,
                "nodes": nodes,
                "tool_calls": [],
                "branch_decision": None,
                "verdict": None,
                "ui_directives": {
                    "active_widgets": [],
                    "highlights": [],
                    "reveal_prompts": [],
                    "action_cards": [],
                    "evidence_pills": [],
                    "suggested_todo": None,
                },
                "data_version": _data_version(),
            },
        )
        return

    node2_detail = "口径明确，跳过澄清" if not slots.get("forced_default") else "落入默认 7天/全渠道"
    node2 = {
        "id": 2,
        "name": "主动信息澄清",
        "owner": "LLM + 规则(<=2轮)",
        "status": "skipped",
        "detail": node2_detail,
    }
    yield ("node_update", {"node": node2})

    mode_used = "local_dynamic"
    api_error_note = None
    tool_calls_log: List[Dict[str, Any]] = []
    tool_results_map: Dict[str, Dict[str, Any]] = {}
    branch_decision: Optional[Dict[str, Any]] = None
    verdict: Dict[str, Any] = {}
    reply = ""

    if slots["intent"] != "out_of_scope" and cfg.get("mode") == "deepseek" and cfg.get("api_key"):
        try:
            yield (
                "node_update",
                {"node": {"id": 3, "name": "多源工具拉取", "owner": "DeepSeek FC", "status": "running", "detail": "DeepSeek 按线索分叉调度工具中"}},
            )
            for ev_name, ev_data in _run_deepseek_reasoning_stream(
                db, user_message, hist, slots, cfg["api_key"], lock=lock
            ):
                if ev_name == "_deepseek_done":
                    tool_calls_log = ev_data["tool_calls"]
                    tool_results_map = ev_data["tool_results_map"]
                    verdict = ev_data["verdict"]
                    reply = ev_data["reply"]
                    branch_decision = ev_data.get("branch_decision")
                else:
                    yield (ev_name, ev_data)
            mode_used = "deepseek_api"
        except (urllib.error.URLError, urllib.error.HTTPError, KeyError, Exception) as exc:
            api_error_note = f"DeepSeek API 调用异常（{exc}），已安全降级为本地动态推理。"
            yield ("thought", {"text": api_error_note})
            tool_calls_log = []
            tool_results_map = {}

    if mode_used != "deepseek_api":
        if slots["intent"] == "out_of_scope":
            verdict = {"computed": {}, "anomalies": [], "healthy_dimensions": [], "data_gaps": [], "primary_causes": [], "actions": []}
            reply = _synthesize_local_reply(slots, verdict, {}, user_message)
        else:
            # Round 1: Node 3 -> Node 4
            yield (
                "node_update",
                {"node": {"id": 3, "name": "多源工具拉取", "owner": "LLM + Tools + 规则", "status": "running", "detail": "第 1 轮：拉取核心大盘线索"}},
            )
            round1_plan = rules.plan_round1_tools(slots)
            round1_map: Dict[str, Dict[str, Any]] = {}
            for p in round1_plan:
                tname = p["name"]
                yield (
                    "tool_start",
                    {
                        "round": 1,
                        "tool": tname,
                        "arguments": p["arguments"],
                        "label": TOOL_LABELS.get(tname, tname),
                    },
                )
                res = _execute_with_lock(db, tname, p["arguments"], lock=lock)
                tool_calls_log.append(res)
                tool_results_map[tname] = res
                round1_map[tname] = res
                partial_widgets: List[str] = []
                if tname == "query_business_funnel" and res.get("status") == "ok":
                    partial_widgets = ["funnel"]
                elif tname == "query_ingredient_ledger" and res.get("status") == "ok":
                    partial_widgets = ["ingredients"]
                elif tname == "query_reviews_feedback" and res.get("status") == "ok":
                    partial_widgets = ["reviews"]
                elif tname == "query_marketing_and_competitors" and res.get("status") == "ok":
                    partial_widgets = ["marketing"]
                yield (
                    "tool_done",
                    {
                        "round": 1,
                        "tool": tname,
                        "result": res,
                        "partial_widgets": partial_widgets,
                    },
                )

            # Node 4: Evaluate Round 1 & Decide Branching
            yield (
                "node_update",
                {"node": {"id": 4, "name": "规则校验与归因", "owner": "规则 + LLM", "status": "running", "detail": "计算第 1 轮环比与异动阈值，判定分叉方向"}},
            )
            branch_decision = rules.decide_branch_from_round1(round1_map, slots)
            branch_payload = {
                "round": branch_decision["round"],
                "branch_type": branch_decision["branch_type"],
                "branch_reason": branch_decision["branch_reason"],
                "next_tools": branch_decision["next_tools"],
                "skipped_tools": branch_decision["skipped_tools"],
                "skipped_reason": branch_decision["skipped_reason"],
            }
            yield ("branch_decision", branch_payload)
            yield ("thought", {"text": branch_decision["branch_reason"]})

            if simulate_pacing:
                time.sleep(0.35)

            # Round 2: Targeted Follow-up Tools back in Node 3
            next_calls = branch_decision.get("next_tool_calls", [])
            if next_calls:
                yield (
                    "node_update",
                    {
                        "node": {
                            "id": 3,
                            "name": "多源工具拉取",
                            "owner": "LLM + Tools + 规则",
                            "status": "running",
                            "detail": f"第 2 轮分叉补查：{', '.join(branch_decision['next_tools'])}",
                        }
                    },
                )
                for p in next_calls:
                    tname = p["name"]
                    yield (
                        "tool_start",
                        {
                            "round": 2,
                            "tool": tname,
                            "arguments": p["arguments"],
                            "label": TOOL_LABELS.get(tname, tname),
                        },
                    )
                    res = _execute_with_lock(db, tname, p["arguments"], lock=lock)
                    tool_calls_log.append(res)
                    tool_results_map[tname] = res
                    yield (
                        "tool_done",
                        {
                            "round": 2,
                            "tool": tname,
                            "result": res,
                            "partial_widgets": [],
                        },
                    )

            verdict = rules.evaluate_findings(tool_results_map, slots)
            reply = _synthesize_local_reply(slots, verdict, tool_results_map, user_message, branch_decision)
            if api_error_note:
                reply = f"> {api_error_note}\n\n" + reply

    has_tool_issue = any(t.get("status") != "ok" for t in tool_calls_log)
    round_count = 2 if (branch_decision and branch_decision.get("next_tools")) else 1
    node3 = {
        "id": 3,
        "name": "多源工具拉取",
        "owner": "LLM + Tools + 规则",
        "status": "degraded" if has_tool_issue else "done",
        "detail": f"完成 {round_count} 轮共 {len(tool_calls_log)} 个工具" + ("（含容错降级）" if has_tool_issue else ""),
    }
    yield ("node_update", {"node": node3})

    node4 = {
        "id": 4,
        "name": "规则校验与归因",
        "owner": "规则 + LLM",
        "status": "done",
        "detail": f"识别 {len(verdict.get('anomalies', []))} 项异动，{len(verdict.get('data_gaps', []))} 项缺口",
    }
    yield ("node_update", {"node": node4})

    ui_directives = rules.build_ui_directives(verdict, tool_results_map, slots)
    node5 = {
        "id": 5,
        "name": "建议与画布编排",
        "owner": "LLM + 规则",
        "status": "done",
        "detail": f"首屏展开 {ui_directives['active_widgets'][0] if ui_directives['active_widgets'] else '无'}，备选 {len(ui_directives['reveal_prompts'])} 项按需模块",
    }
    yield ("node_update", {"node": node5})

    for chunk in _split_natural_chunks(reply):
        yield ("text_delta", {"delta": chunk})
        if simulate_pacing:
            time.sleep(0.022)

    branch_summary = None
    if branch_decision:
        branch_summary = {
            "round": branch_decision["round"],
            "branch_type": branch_decision["branch_type"],
            "branch_reason": branch_decision["branch_reason"],
            "next_tools": branch_decision["next_tools"],
            "skipped_tools": branch_decision["skipped_tools"],
            "skipped_reason": branch_decision["skipped_reason"],
        }

    used_memories = _select_used_memories(db, tool_calls_log, branch_summary, reply)
    write_blocked = bool(has_tool_issue or verdict.get("data_gaps"))
    historical_comparison = _build_historical_comparison(
        db, tool_calls_log, branch_summary, verdict, reply, write_blocked
    )
    memory_context = {
        "used_memories": used_memories,
        "total_enabled": len([m for m in (getattr(db, "memories", None) or []) if m.get("enabled")]),
        "short_term_turns": len(hist),
        "write_blocked": write_blocked,
        "guardrail_note": (
            "故障/缺数轮次已拦截写入历史归档，防止脏数据污染"
            if write_blocked
            else "实时经营数值已强制重新拉库，历史对话仅作对比参考"
        ),
    }

    yield (
        "final_payload",
        {
            "mode_used": mode_used,
            "needs_clarification": False,
            "clarification_options": [],
            "reply": reply,
            "slots": {k: v for k, v in slots.items() if not k.startswith("_")},
            "nodes": [node1, node2, node3, node4, node5],
            "tool_calls": tool_calls_log,
            "branch_decision": branch_summary,
            "verdict": verdict,
            "ui_directives": ui_directives,
            "memory_context": memory_context,
            "historical_comparison": historical_comparison,
            "data_version": _data_version(),
        },
    )


def generate_review_reply(
    db: StoreDatabase,
    review_id: str,
    llm_config: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Generate a grounded, sincere, merchant-ready draft reply for a specific customer review (HITL check)."""
    cfg = llm_config or {"mode": "local", "api_key": ""}
    rev_data = db.data.get("reviews", {})
    target = None
    for bucket in ("items", "all_items"):
        for item in rev_data.get(bucket) or []:
            if item.get("id") == review_id:
                target = item
                break
        if target:
            break
    if not target:
        raise ValueError(f"未找到评价记录: {review_id}")

    customer = target.get("customer_name", "顾客")
    tier = target.get("customer_tier", "门店顾客")
    order_id = target.get("order_id", "")
    order_items = target.get("order_items") or [target.get("sku", "轻食碗")]
    rating = int(target.get("rating", 5))
    text = str(target.get("text", ""))
    linked_bid = target.get("linked_batch_id")

    # Gather live kitchen & store evidence
    linked_batch = None
    for b in db.data.get("ingredients", []):
        if linked_bid and b.get("batch_id") == linked_bid:
            linked_batch = b
            break
    if not linked_batch and rating <= 3:
        for b in db.data.get("ingredients", []):
            if any(k in b.get("name", "") for k in ("牛油果", "鸡胸") if k in text):
                linked_batch = b
                break

    basis: List[str] = [f"核实订单 {order_id}（{tier}）"]
    kitchen_fact = "后厨当前在用食材均在安全效期内。"
    if linked_batch:
        b_st = linked_batch.get("status", "normal")
        if b_st == "expired":
            kitchen_fact = f"后厨已核查到对应批次 {linked_batch['batch_id']}（{linked_batch['name']}，供应商：{linked_batch.get('supplier', '冷链直供')}）存在超时 {abs(linked_batch.get('remaining_hours', 0))}h 情况，现已紧急下架并更换新鲜批次。"
            basis.append(f"联动品控台账 {linked_batch['batch_id']}（{linked_batch.get('supplier', '')}·已核实超时）")
        elif b_st == "expiring":
            kitchen_fact = f"后厨已核查到对应批次 {linked_batch['batch_id']}（{linked_batch['name']}）临近效期末端，已提前撤下并收紧开盒巡检频次。"
            basis.append(f"联动品控台账 {linked_batch['batch_id']}（临期已预警）")
        else:
            kitchen_fact = f"后厨已核查对应批次 {linked_batch['batch_id']}（{linked_batch['name']}）并已完成换新开盒，目前全部处于新鲜期。"
            basis.append(f"已确认批次 {linked_batch['batch_id']} 完成换新")
    weather = db.data.get("weather_ops", {})
    if rating <= 3 and ("慢" in text or "凉" in text or weather.get("had_rain_pause")):
        basis.append("结合杨浦当日强降雨运力波动说明")
    if rating <= 3 and ("周卡" in tier or "老客" in tier or "周卡" in text):
        basis.append("遵循老客挽回策略（附定向 8 元致歉换购券）")
    elif rating >= 4:
        basis.append("强化招牌复购与周卡会员引导")

    draft_text = ""
    mode_used = "local_dynamic"

    if cfg.get("mode") == "deepseek" and cfg.get("api_key"):
        try:
            prompt_sys = (
                "你是「春信轻食 FreshBowl · 上海杨浦店」的主理人助理，负责帮老板拟写对外公开的顾客评价回复。\n"
                "要求：\n"
                "1. 真诚、克制、有人情味，绝不用空洞模板腔（禁用“亲亲”“非常抱歉给您带来不便”等敷衍套话，禁用 Emoji）。\n"
                "2. 有理有据：自然结合订单菜品、顾客身份及后厨真实核查结果作答；差评要坦诚认责、说明具体整改动作并给出体面补偿（如联系售后补发 8 元定向致歉换购券）；好评要真诚致谢并自然欢迎常来。\n"
                "3. 严格控制在 75–125 字之间，直接输出回复正文，不要加引号或前缀。"
            )
            prompt_user = (
                f"顾客：{customer}（{tier}）\n"
                f"订单号：{order_id}，下单商品：{'、'.join(order_items)}\n"
                f"评分：{rating} 星，评价原文：{text}\n"
                f"店内真实核查情况：{kitchen_fact}\n"
                "请拟写一条有理有据、老板审核后即可发布的商家回复。"
            )
            resp = _call_deepseek_chat(
                cfg["api_key"],
                [
                    {"role": "system", "content": prompt_sys},
                    {"role": "user", "content": prompt_user},
                ],
                tools_schema=None,
            )
            draft_text = (resp["choices"][0]["message"].get("content") or "").strip().strip('"').strip("“”")
            if draft_text:
                mode_used = "deepseek_api"
        except Exception:
            draft_text = ""

    if not draft_text:
        if rating <= 3:
            if linked_batch:
                coupon_tip = "作为老客，我们已为您备好 1 张 8 元无门槛致歉换购券，私信订单尾号即可直接补发。" if ("周卡" in tier or "老客" in tier or "周卡" in text) else "欢迎私信订单号，我们为您安排重新补做或定向致歉补偿。"
                draft_text = (
                    f"{customer}您好，看到您对「{target.get('sku', '轻食碗')}」的反馈我们第一时间核查了后厨开盒台账，"
                    f"确因当日 {linked_batch['name']}（批次 {linked_batch['batch_id']}）临近效期影响了口感，非常愧对您的信任。"
                    f"目前我们已立刻下架该批次、更换新鲜原料并加强早晚巡检。{coupon_tip}"
                )
            elif "酱" in text or "油醋汁" in text:
                draft_text = (
                    f"{customer}您好，核对了您的订单（{order_id}），这次打包漏放足量油醋汁且品控把关不够细致，确实是我们的疏忽。"
                    "我们已同步后厨在出餐台增加酱料复核环节并收紧鲜果开盒时长；欢迎私信门店为您补发一份定向致歉券，盼有机会重新让您满意。"
                )
            else:
                draft_text = (
                    f"{customer}您好，已核实您的订单 {order_id}。很抱歉本次出餐与履约体验未达预期，"
                    "我们已将您反馈的细节同步给当班厨师与出餐台逐项复盘整改。欢迎联系门店客服，我们为您送上专属致歉心意券，期待下次给您交出满分表现。"
                )
        else:
            draft_text = (
                f"谢谢{customer}的认可！「{target.get('sku', '这道轻食碗')}」我们每天早班都会按开盒效期新鲜备料，"
                "能成为您杨浦午休的安心选择特别开心。后续欢迎常来，也随时把您喜欢的口味告诉我们。"
            )

    return {
        "review_id": review_id,
        "draft_text": draft_text,
        "grounded_basis": basis,
        "mode_used": mode_used,
    }


def run_5_node_pipeline(
    db: StoreDatabase,
    user_message: str,
    history: Optional[List[Dict[str, Any]]] = None,
    clarification_count: int = 0,
    llm_config: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Synchronous wrapper executing the 5-Node 2-Round Pipeline (used by /api/chat)."""
    final_res: Optional[Dict[str, Any]] = None
    for ev_name, ev_data in stream_5_node_pipeline(
        db,
        user_message=user_message,
        history=history,
        clarification_count=clarification_count,
        llm_config=llm_config,
        lock=None,
        simulate_pacing=False,
    ):
        if ev_name == "final_payload":
            final_res = ev_data
    return final_res or {}
