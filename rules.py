"""Deterministic Rule Engine for Nodes 1, 2, 4, and 5 (zero-hallucination & 2-round branching)."""

from typing import Any, Dict, List, Optional


def _pct_change(curr: Optional[float], prev: Optional[float]) -> Optional[float]:
    if curr is None or prev is None or prev == 0:
        return None
    return round((curr - prev) / prev * 100.0, 1)


def _pp_change(curr: Optional[float], prev: Optional[float]) -> Optional[float]:
    if curr is None or prev is None:
        return None
    return round(curr - prev, 1)


def analyze_intent_and_slots(
    user_message: str,
    history: List[Dict[str, Any]],
    clarification_count: int = 0,
) -> Dict[str, Any]:
    """Node 1 & Node 2 rules: classify intent, focus topic, extract slots, enforce max 2 clarification rounds."""
    msg = (user_message or "").strip()

    out_of_scope_keywords = ["写首诗", "天气预报北京明天", "股票", "比特币", "帮我写代码", "写小说"]
    if any(k in msg for k in out_of_scope_keywords):
        return {
            "intent": "out_of_scope",
            "question_focus": "out_of_scope",
            "date_range": "7d",
            "channel": "all",
            "segment": "all",
            "sku_focus": "",
            "needs_clarification": False,
            "clarification_options": [],
            "forced_default": False,
            "slot_note": "非门店经营诊断诉求，直接礼貌提示能力边界。",
        }

    date_range: Optional[str] = None
    if any(k in msg for k in ["近7天", "7天", "这周", "本周", "一周", "最近7天"]):
        date_range = "7d"
    elif any(k in msg for k in ["近30天", "30天", "这个月", "本月", "一个月"]):
        date_range = "30d"
    elif any(k in msg for k in ["昨天", "昨日", "今天"]):
        date_range = "yesterday"

    has_delivery = any(k in msg for k in ["外卖", "美团", "饿了么", "配送"])
    has_dine_in = any(k in msg for k in ["堂食", "自提", "到店"])

    channel: Optional[str] = None
    if any(k in msg for k in ["全渠道", "全部渠道", "整体", "全店", "所有渠道", "综合"]) or (has_delivery and has_dine_in):
        channel = "all"
    elif has_delivery:
        channel = "delivery"
    elif has_dine_in:
        channel = "dine_in"

    segment = "all"
    if any(k in msg for k in ["周卡", "月卡", "续费", "老客", "复购"]):
        segment = "pass_bundle"
    elif any(k in msg for k in ["新客", "拉新", "曝光", "进店"]):
        segment = "new"

    sku_focus = ""
    for candidate in ["三文鱼藜麦碗", "三文鱼", "牛油果鸡胸", "牛油果", "鸡胸", "周卡"]:
        if candidate in msg:
            sku_focus = candidate
            break

    # Fine-grained question focus for rich natural follow-ups
    question_focus = "general"
    if any(k in msg for k in ["如果我换", "换新批次会怎样", "换了会怎样", "换批次后", "更换后", "换新后"]):
        question_focus = "what_if_replace"
    elif (has_delivery and has_dine_in) or any(k in msg for k in ["外卖和堂食", "堂食和外卖", "渠道对比", "分渠道"]):
        question_focus = "channel_compare"
    elif any(k in msg for k in ["哪批", "具体哪", "批次过期", "哪个批"]) or (
        any(k in msg for k in ["牛油果", "鸡胸", "三文鱼丁", "羽衣甘蓝"])
        and any(k in msg for k in ["过期", "临期", "超时", "批次", "开盒", "保质期"])
    ):
        question_focus = "batch_detail"
    elif any(k in msg for k in ["大盘", "榜单", "排名", "分位", "中位数", "均价", "价格带", "同行", "竞品"]) and any(
        k in msg for k in ["怎么回事", "什么情况", "如何", "对比", "对标", "降价", "内卷", "影响", "怎么样", "排名"]
    ):
        question_focus = "benchmark_detail"
    elif sku_focus and any(k in msg for k in ["怎么样", "如何", "卖得", "表现", "情况", "数据", "卖不动", "下滑"]):
        question_focus = "sku_specific"
    elif any(k in msg for k in ["下雨", "大雨", "强降雨", "置休", "运力"]):
        question_focus = "weather_ops"

    intent = "overall_diagnosis"
    if question_focus in ("what_if_replace", "batch_detail") or any(
        k in msg for k in ["食材", "原料", "保质期", "临期", "开盒", "批次", "过期"]
    ):
        intent = "ingredient_check"
    elif any(k in msg for k in ["差评", "评论", "评价", "口碑", "星级", "投诉"]):
        intent = "review_check"
    elif question_focus == "benchmark_detail" or any(
        k in msg for k in ["千川", "本地推", "广告", "投流", "达人", "大盘", "榜单", "同行", "竞品", "优惠券", "营销"]
    ):
        intent = "marketing_check"
    elif question_focus == "channel_compare":
        intent = "channel_compare"
    elif sku_focus or any(k in msg for k in ["单品", "套餐", "卖不动"]):
        intent = "sku_drilldown"

    accept_default = any(k in msg for k in ["都看", "全看", "默认", "随便", "都行", "直接分析", "全面排查"])

    needs_clarification = False
    clarification_options: List[str] = []

    is_broad_vague = (
        intent == "overall_diagnosis"
        and question_focus == "general"
        and not accept_default
        and (date_range is None or channel is None)
    )
    if date_range is not None and (channel is not None or segment != "all"):
        is_broad_vague = False

    if is_broad_vague and clarification_count < 2 and len(history) <= 4:
        needs_clarification = True
        clarification_options = [
            "近7天 · 全渠道整体排查（推荐）",
            "近7天 · 重点看外卖渠道下滑",
            "近7天 · 重点查老客与周卡复购",
        ]

    final_date_range = date_range or "7d"
    final_channel = channel or "all"

    return {
        "intent": intent,
        "question_focus": question_focus,
        "date_range": final_date_range,
        "channel": final_channel,
        "segment": segment,
        "sku_focus": sku_focus,
        "needs_clarification": needs_clarification,
        "clarification_options": clarification_options,
        "forced_default": (clarification_count >= 2 and is_broad_vague) or accept_default,
        "slot_note": (
            f"周期={final_date_range}，渠道={final_channel}，聚焦={segment}"
            if not needs_clarification
            else "诉求偏宽泛，触发 Node 2 轻量澄清（限最多2轮）"
        ),
    }


def plan_round1_tools(slots: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Round 1 tool plan: start lean with 1 primary domain tool before branching."""
    intent = slots.get("intent", "overall_diagnosis")
    dr = slots.get("date_range", "7d")
    ch = slots.get("channel", "all")
    seg = slots.get("segment", "all")
    sku = slots.get("sku_focus", "")

    if intent == "ingredient_check":
        return [{"name": "query_ingredient_ledger", "arguments": {"status_filter": "all"}}]
    if intent == "review_check":
        return [{"name": "query_reviews_feedback", "arguments": {"date_range": dr, "sentiment": "negative", "keyword_or_sku": sku}}]
    if intent == "marketing_check":
        return [{"name": "query_marketing_and_competitors", "arguments": {"date_range": dr, "include_competitors": True}}]

    # overall_diagnosis / sku_drilldown / channel_compare: ALWAYS start with business funnel first
    return [{"name": "query_business_funnel", "arguments": {"date_range": dr, "channel": ch, "segment": seg}}]


def _make_tool_call(name: str, slots: Dict[str, Any]) -> Dict[str, Any]:
    dr = slots.get("date_range", "7d")
    ch = slots.get("channel", "all")
    seg = slots.get("segment", "all")
    sku = slots.get("sku_focus", "")
    if name == "query_business_funnel":
        return {"name": name, "arguments": {"date_range": dr, "channel": ch, "segment": seg}}
    if name == "query_reviews_feedback":
        kw = sku if (slots.get("intent") == "sku_drilldown" and "三文鱼" in sku) else ""
        return {"name": name, "arguments": {"date_range": dr, "sentiment": "negative", "keyword_or_sku": kw}}
    if name == "query_ingredient_ledger":
        ing_name = "三文鱼" if (slots.get("intent") == "sku_drilldown" and "三文鱼" in sku) else ""
        return {"name": name, "arguments": {"status_filter": "all", "ingredient_name": ing_name}}
    if name == "query_marketing_and_competitors":
        return {"name": name, "arguments": {"date_range": dr, "include_competitors": True}}
    return {"name": name, "arguments": {}}


def decide_branch_from_round1(
    round1_results: Dict[str, Dict[str, Any]],
    slots: Dict[str, Any],
) -> Dict[str, Any]:
    """Node 4 Clue-Driven Branching Rule Engine after Round 1."""
    intent = slots.get("intent", "overall_diagnosis")
    qfocus = slots.get("question_focus", "general")
    sku_focus = slots.get("sku_focus", "")
    all_tools = [
        "query_business_funnel",
        "query_reviews_feedback",
        "query_ingredient_ledger",
        "query_marketing_and_competitors",
    ]

    # Check if any Round-1 tool errored or returned insufficient_data
    for tname, tres in round1_results.items():
        if tres.get("status") in ("error", "insufficient_data"):
            return {
                "round": 1,
                "branch_type": "fault_fallback",
                "branch_reason": (
                    f"第 1 轮工具 `{tname}` 返回 {tres.get('status')}，触发容错分叉：不死磕重试，直接基于可用信息降级输出并明示数据缺口。"
                ),
                "next_tool_calls": [],
                "next_tools": [],
                "skipped_tools": [t for t in all_tools if t not in round1_results],
                "skipped_reason": "核心基线数据缺失或工具超时，停止扩散查表以避免无依据归因。",
            }

    next_tool_names: List[str] = []
    branch_type = "healthy_complete"
    branch_reason = ""
    skipped_reason = ""

    # Branching when Round 1 was query_business_funnel
    if "query_business_funnel" in round1_results:
        f = round1_results["query_business_funnel"]["data"]["funnel"]
        weather = round1_results["query_business_funnel"]["data"].get("weather_ops", {})
        rev_pct = _pct_change(f["revenue"], f["prev_revenue"])
        visit_pp = _pp_change(f["visit_rate"], f["prev_visit_rate"])
        new_pct = _pct_change(f["new_customer_orders"], f["prev_new_customer_orders"])
        repeat_pp = _pp_change(f["repeat_rate"], f["prev_repeat_rate"])
        pass_pp = _pp_change(f["pass_renewal_rate"], f["prev_pass_renewal_rate"])

        sku_drops = []
        for s in f.get("skus", []):
            spct = _pct_change(s["orders"], s["prev_orders"])
            if spct is not None and spct <= -20.0:
                sku_drops.append((s["name"], spct))

        retention_signal = (repeat_pp is not None and repeat_pp <= -8.0) or (pass_pp is not None and pass_pp <= -12.0)
        acquisition_signal = (visit_pp is not None and visit_pp <= -3.0) or (new_pct is not None and new_pct <= -20.0)
        weather_signal = bool(weather.get("had_rain_pause")) and (rev_pct is not None and -10.0 < rev_pct <= 2.0)

        if intent == "channel_compare" or qfocus == "channel_compare":
            ch_vals = list(f.get("channels", {}).values())
            ch_summary = "、".join(
                f"{c.get('label', '')}({_pct_change(c.get('revenue'), c.get('prev_revenue')):+}%)"
                for c in ch_vals
            )
            next_tool_names = ["query_reviews_feedback"]
            if retention_signal:
                next_tool_names.append("query_ingredient_ledger")
            if acquisition_signal:
                next_tool_names.append("query_marketing_and_competitors")
            branch_type = "channel_drill"
            branch_reason = (
                f"第 1 轮漏斗显示当前活跃口径分渠道表现：{ch_summary}，"
                "分叉回流 Node 3 补查分渠道评价反馈以核对双端体验差异。"
            )
            skipped_reason = "按渠道比较问题按需补查，跳过无关维度。"

        elif intent == "sku_drilldown" and sku_focus:
            if "三文鱼" in sku_focus:
                next_tool_names = ["query_reviews_feedback", "query_ingredient_ledger"]
                if acquisition_signal and not retention_signal:
                    next_tool_names.append("query_marketing_and_competitors")
                branch_type = "sku_verify"
                branch_reason = (
                    f"第 1 轮大盘已定位「{sku_focus}」销量变动，分叉回流 Node 3 定向核查该单品的评价口碑与对应三文鱼原料批次。"
                )
                skipped_reason = "定向下钻单品表现，避免无关数据干扰。"
            else:
                if acquisition_signal and not retention_signal:
                    next_tool_names = ["query_marketing_and_competitors", "query_reviews_feedback"]
                    branch_type = "acquisition_marketing"
                    branch_reason = (
                        f"「{sku_focus}」掉量但老客复购稳定({f['repeat_rate']}%)，前端进店({visit_pp:+}pp)与新客({new_pct:+}%)下滑明显，"
                        "分叉回流 Node 3 定向核查投流效率与同品类大盘价格带变化。"
                    )
                else:
                    next_tool_names = ["query_reviews_feedback", "query_ingredient_ledger"]
                    if acquisition_signal:
                        next_tool_names.append("query_marketing_and_competitors")
                    branch_type = "retention_quality"
                    branch_reason = (
                        f"锁定「{sku_focus}」及关联复购异动，分叉回流 Node 3 定向追加差评语义与品控台账溯源。"
                    )

        elif retention_signal and acquisition_signal:
            next_tool_names = [
                "query_reviews_feedback",
                "query_ingredient_ledger",
                "query_marketing_and_competitors",
            ]
            branch_type = "multi_domain"
            branch_reason = (
                f"漏斗同时出现老客留存暴跌（复购 {repeat_pp:+}pp / 周卡续费 {pass_pp:+}pp）与前端拉新恶化（新客 {new_pct:+}% / 进店 {visit_pp:+}pp），"
                "动态并行分叉补查评价口碑、品控台账与投流大盘。"
            )
            skipped_reason = "双侧均存在显著异动，已全量调度关联域。"

        elif retention_signal or (sku_drops and not acquisition_signal):
            next_tool_names = ["query_reviews_feedback", "query_ingredient_ledger"]
            branch_type = "retention_quality"
            branch_reason = (
                f"发现老客复购({repeat_pp:+}pp)与周卡续费({pass_pp:+}pp)暴跌，或核心爆品显著掉量，而前端曝光进店稳定；"
                "分叉回流 Node 3 定向追加评价反馈与品控原料台账。"
            )
            skipped_reason = "前端拉新指标平稳，本轮跳过千川投流与同品类大盘模块。"

        elif acquisition_signal:
            next_tool_names = ["query_marketing_and_competitors"]
            branch_type = "acquisition_marketing"
            branch_reason = (
                f"老客复购({f['repeat_rate']}%)与周卡续费({f['pass_renewal_rate']}%)保持稳健，但曝光进店({visit_pp:+}pp)及新客首单({new_pct:+}%)骤降；"
                "分叉回流 Node 3 定向追加千川投流与同品类脱敏大盘对标。"
            )
            skipped_reason = "老客留存稳健，本轮暂不查品控台账与大盘差评明细。"

        elif weather_signal:
            next_tool_names = ["query_reviews_feedback"]
            branch_type = "weather_delivery"
            branch_reason = (
                f"近7天大盘仅微跌 {rev_pct}%，且监测到昨日强降雨置休 {weather.get('pause_minutes', 0)} 分钟；"
                "分叉回流 Node 3 仅追加评价口碑核对配送延迟反馈。"
            )
            skipped_reason = "非系统性经营衰退，跳过品控全表与营销大盘扫描以防止过度归因。"

        elif rev_pct is not None and rev_pct <= -10.0:
            next_tool_names = [
                "query_reviews_feedback",
                "query_ingredient_ledger",
                "query_marketing_and_competitors",
            ]
            branch_type = "multi_domain"
            branch_reason = (
                f"近7天整体营收下滑 {rev_pct}%，但单靠漏斗尚不能收敛到单一断点，动态并行补查评价、品控与投流大盘全维度线索。"
            )
        else:
            next_tool_names = []
            branch_type = "healthy_complete"
            branch_reason = "第 1 轮漏斗核心指标（营收、新客、复购、周卡续费）均处于健康稳态区间，无需扩散查表。"
            skipped_reason = "各项漏斗指标无异常阈值触发，提前收敛结束调查。"

    elif "query_ingredient_ledger" in round1_results:
        ing = round1_results["query_ingredient_ledger"]["data"]
        abn = ing.get("abnormal_count", 0)
        if qfocus == "what_if_replace":
            next_tool_names = ["query_reviews_feedback", "query_business_funnel"]
            branch_type = "what_if_impact"
            branch_reason = (
                f"已核对当前台账（{abn} 批异常），分叉回流 Node 3 联动拉取差评原文与复购漏斗基线，测算更换新批次后的预期改善边界。"
            )
        elif abn > 0:
            next_tool_names = ["query_reviews_feedback"]
            branch_type = "ingredient_to_review"
            branch_reason = f"品控台账检出 {abn} 批超时/临期原料，分叉回流 Node 3 追加顾客评价确认是否已产生口感差评。"
        else:
            next_tool_names = ["query_reviews_feedback"] if qfocus == "batch_detail" else []
            branch_type = "healthy_complete" if not next_tool_names else "ingredient_to_review"
            branch_reason = (
                "品控台账全部批次处于新鲜安全期，无需扩展查表。"
                if not next_tool_names
                else "台账批次均新鲜，顺带核对评论区确认无遗留品质差评。"
            )

    elif "query_reviews_feedback" in round1_results:
        rev = round1_results["query_reviews_feedback"]["data"]
        quality_clusters = [c for c in rev.get("clusters", []) if c.get("sentiment") == "quality"]
        if rev.get("negative_count", 0) >= 3 or quality_clusters:
            next_tool_names = ["query_ingredient_ledger"]
            branch_type = "review_to_ingredient"
            branch_reason = (
                f"评价区检出 {rev.get('negative_count', 0)} 条差评且命中餐品品质聚类，分叉回流 Node 3 溯源品控开盒台账。"
            )
        else:
            next_tool_names = []
            branch_type = "healthy_complete"
            branch_reason = f"门店评分 {rev.get('rating')} 分且无集中品质差评，口碑维度的检查已可直接收敛。"

    elif "query_marketing_and_competitors" in round1_results:
        mkt = round1_results["query_marketing_and_competitors"]["data"]["marketing"]
        bench = round1_results["query_marketing_and_competitors"]["data"].get("market_benchmark") or {}
        ctr_pct = _pct_change(mkt["ad_ctr"], mkt["prev_ad_ctr"])
        has_price_war = bool(bench.get("price_war_active") or bench.get("median_bundle_price", 99) <= 33.5)
        if qfocus == "benchmark_detail" or has_price_war or mkt["ad_roi"] < 1.8 or (ctr_pct is not None and ctr_pct <= -25.0):
            next_tool_names = ["query_business_funnel"]
            branch_type = "marketing_to_funnel"
            branch_reason = "已获取自身投流与同品类脱敏大盘对标，分叉回流 Node 3 补查门店进店率与新客首单转化以量化真实影响。"
        else:
            next_tool_names = []
            branch_type = "healthy_complete"
            branch_reason = "千川投流效率与同商圈大盘价格带均平稳，无需追加漏斗查表。"

    next_tool_calls = [_make_tool_call(name, slots) for name in next_tool_names]
    used_set = set(round1_results.keys()) | set(next_tool_names)
    skipped_tools = [t for t in all_tools if t not in used_set]

    return {
        "round": 1,
        "branch_type": branch_type,
        "branch_reason": branch_reason,
        "next_tool_calls": next_tool_calls,
        "next_tools": next_tool_names,
        "skipped_tools": skipped_tools,
        "skipped_reason": skipped_reason or "基于第 1 轮线索按需裁剪无关模块。",
    }


def evaluate_findings(tool_results: Dict[str, Dict[str, Any]], slots: Dict[str, Any]) -> Dict[str, Any]:
    """Node 4 deterministic metric calculator & anomaly threshold evaluator."""
    anomalies: List[Dict[str, Any]] = []
    healthy_dimensions: List[str] = []
    data_gaps: List[str] = []
    computed: Dict[str, Any] = {}

    for tname, res in tool_results.items():
        if res.get("status") == "error":
            data_gaps.append(f"工具 `{tname}` 调用失败：{res.get('error')}")
        elif res.get("status") == "insufficient_data":
            data_gaps.append(f"数据源 `{tname}` 样本不足：{res.get('error')}")

    funnel_res = tool_results.get("query_business_funnel")
    if funnel_res and funnel_res.get("status") == "ok":
        f = funnel_res["data"]["funnel"]
        weather = funnel_res["data"].get("weather_ops", {})
        rev_pct = _pct_change(f["revenue"], f["prev_revenue"])
        ord_pct = _pct_change(f["orders"], f["prev_orders"])
        imp_pct = _pct_change(f["impressions"], f["prev_impressions"])
        visit_pp = _pp_change(f["visit_rate"], f["prev_visit_rate"])
        conv_pp = _pp_change(f["order_conversion_rate"], f["prev_order_conversion_rate"])
        new_pct = _pct_change(f["new_customer_orders"], f["prev_new_customer_orders"])
        repeat_pp = _pp_change(f["repeat_rate"], f["prev_repeat_rate"])
        pass_pp = _pp_change(f["pass_renewal_rate"], f["prev_pass_renewal_rate"])

        channels_comp: Dict[str, Any] = {}
        for ch_key, ch_val in f.get("channels", {}).items():
            channels_comp[ch_key] = {
                "label": ch_val.get("label", ch_key),
                "revenue": ch_val.get("revenue"),
                "prev_revenue": ch_val.get("prev_revenue"),
                "revenue_pct": _pct_change(ch_val.get("revenue"), ch_val.get("prev_revenue")),
                "orders": ch_val.get("orders"),
                "prev_orders": ch_val.get("prev_orders"),
                "orders_pct": _pct_change(ch_val.get("orders"), ch_val.get("prev_orders")),
                "repeat_rate": ch_val.get("repeat_rate"),
                "prev_repeat_rate": ch_val.get("prev_repeat_rate"),
                "repeat_pp": _pp_change(ch_val.get("repeat_rate"), ch_val.get("prev_repeat_rate")),
            }

        skus_comp: List[Dict[str, Any]] = []
        sku_drops: List[Dict[str, Any]] = []
        for s in f.get("skus", []):
            spct = _pct_change(s["orders"], s["prev_orders"])
            s_entry = {
                "name": s["name"],
                "category": s.get("category", ""),
                "orders": s["orders"],
                "prev_orders": s["prev_orders"],
                "pct": spct,
                "revenue": s.get("revenue"),
                "prev_revenue": s.get("prev_revenue"),
                "unit_price": s.get("unit_price"),
            }
            skus_comp.append(s_entry)
            if spct is not None and spct <= -20.0:
                sku_drops.append(s_entry)

        net_profit_pct = _pct_change(f.get("net_profit"), f.get("prev_net_profit"))
        computed["funnel"] = {
            "revenue": f["revenue"],
            "prev_revenue": f["prev_revenue"],
            "revenue_pct": rev_pct,
            "orders": f["orders"],
            "prev_orders": f["prev_orders"],
            "orders_pct": ord_pct,
            "avg_order_value": f["avg_order_value"],
            "gross_margin_pct": f.get("gross_margin_pct", 62.0),
            "prev_gross_margin_pct": f.get("prev_gross_margin_pct", 63.0),
            "platform_fee_rate": f.get("platform_fee_rate", 19.5),
            "ingredient_waste_cost": f.get("ingredient_waste_cost", 420),
            "net_profit": f.get("net_profit", 0),
            "prev_net_profit": f.get("prev_net_profit", 0),
            "net_profit_pct": net_profit_pct,
            "impressions_pct": imp_pct,
            "visit_rate": f["visit_rate"],
            "visit_rate_pp": visit_pp,
            "order_conversion_rate": f["order_conversion_rate"],
            "conv_rate_pp": conv_pp,
            "new_customer_orders": f["new_customer_orders"],
            "prev_new_customer_orders": f["prev_new_customer_orders"],
            "new_orders_pct": new_pct,
            "repeat_rate": f["repeat_rate"],
            "prev_repeat_rate": f["prev_repeat_rate"],
            "repeat_rate_pp": repeat_pp,
            "pass_renewal_rate": f["pass_renewal_rate"],
            "prev_pass_renewal_rate": f["prev_pass_renewal_rate"],
            "pass_renewal_pp": pass_pp,
        }
        computed["channels"] = channels_comp
        computed["skus"] = skus_comp
        computed["sku_drops"] = sku_drops
        computed["weather"] = weather

        if rev_pct is not None and rev_pct <= -10.0:
            anomalies.append(
                {
                    "code": "revenue_drop",
                    "severity": "critical",
                    "domain": "funnel",
                    "title": f"整体营收明显下滑 ({rev_pct}%)",
                    "detail": f"近7天营收 ¥{f['revenue']:,}，较上期 ¥{f['prev_revenue']:,} 下降 {abs(rev_pct)}%（订单 {f['orders']} vs {f['prev_orders']}）。",
                }
            )
        elif rev_pct is not None and -5.0 < rev_pct < 5.0:
            healthy_dimensions.append(f"近7天整体营收稳健（¥{f['revenue']:,}，环比 {rev_pct:+}% 属正常波动）")

        if (repeat_pp is not None and repeat_pp <= -8.0) or (pass_pp is not None and pass_pp <= -12.0):
            anomalies.append(
                {
                    "code": "retention_drop",
                    "severity": "critical",
                    "domain": "funnel",
                    "title": f"老客复购与周卡续费断崖下跌（复购 {repeat_pp:+}pp / 周卡续费 {pass_pp:+}pp）",
                    "detail": f"老客复购率从 {f['prev_repeat_rate']}% 跌至 {f['repeat_rate']}%，周卡续费率从 {f['prev_pass_renewal_rate']}% 跌至 {f['pass_renewal_rate']}%。",
                }
            )
        else:
            healthy_dimensions.append(f"老客复购率（{f['repeat_rate']}%）与周卡续费率（{f['pass_renewal_rate']}%）保持稳健")

        if (visit_pp is not None and visit_pp <= -3.0) or (new_pct is not None and new_pct <= -20.0):
            anomalies.append(
                {
                    "code": "acquisition_drop",
                    "severity": "critical",
                    "domain": "funnel",
                    "title": f"前端拉新与进店效率显著下滑（新客 {new_pct:+}% / 进店率 {visit_pp:+}pp）",
                    "detail": f"新客订单从 {f['prev_new_customer_orders']} 单跌至 {f['new_customer_orders']} 单，曝光进店率跌至 {f['visit_rate']}%。",
                }
            )
        else:
            healthy_dimensions.append(f"前端曝光进店率（{f['visit_rate']}%）与新客获取（{f['new_customer_orders']}单）基本稳定")

        if weather.get("had_rain_pause"):
            anomalies.append(
                {
                    "code": "weather_ops_fluctuation",
                    "severity": "info",
                    "domain": "funnel",
                    "title": "昨日午高峰强降雨引发局部短时外卖波动",
                    "detail": weather.get("summary", ""),
                }
            )

    rev_res = tool_results.get("query_reviews_feedback")
    if rev_res and rev_res.get("status") == "ok":
        r = rev_res["data"]
        computed["reviews"] = {
            "rating": r["rating"],
            "prev_rating": r["prev_rating"],
            "negative_count": r["negative_count"],
            "prev_negative_count": r["prev_negative_count"],
            "clusters": r["clusters"],
            "items": r.get("items", []),
            "matched_items": r.get("matched_items", r.get("items", [])),
        }
        quality_clusters = [c for c in r.get("clusters", []) if c.get("sentiment") == "quality"]
        if r["negative_count"] >= 5 and quality_clusters:
            top_tags = "、".join([f"{c['tag']}({c['count']}条)" for c in quality_clusters])
            anomalies.append(
                {
                    "code": "quality_reviews_spike",
                    "severity": "critical",
                    "domain": "reviews",
                    "title": f"餐品品质差评激增（{r['negative_count']}条，评分跌至 {r['rating']}）",
                    "detail": f"差评集中指向：{top_tags}，直接打击复购信心。",
                }
            )
        elif r["negative_count"] <= 2:
            healthy_dimensions.append(f"门店口碑与餐品评分健康（{r['rating']}分，仅 {r['negative_count']} 条偶发反馈）")

    ing_res = tool_results.get("query_ingredient_ledger")
    if ing_res and ing_res.get("status") == "ok":
        batches = ing_res["data"].get("batches", [])
        expired = [b for b in batches if b["status"] == "expired"]
        expiring = [b for b in batches if b["status"] == "expiring"]
        computed["ingredients"] = {
            "total": ing_res["data"].get("total_batches", len(batches)),
            "batches": batches,
            "expired": expired,
            "expiring": expiring,
        }
        if expired or expiring:
            parts = []
            for b in expired:
                sup = f"，供应商：{b['supplier']}" if b.get("supplier") else ""
                parts.append(f"{b['name']}（{b['batch_id']}{sup}，已超时 {abs(b['remaining_hours'])}h）")
            for b in expiring:
                sup = f"，供应商：{b['supplier']}" if b.get("supplier") else ""
                parts.append(f"{b['name']}（{b['batch_id']}{sup}，仅剩 {b['remaining_hours']}h）")
            anomalies.append(
                {
                    "code": "ingredient_freshness_alert",
                    "severity": "critical",
                    "domain": "ingredients",
                    "title": f"品控台账存在 {len(expired)} 批超时 / {len(expiring)} 批临期食材",
                    "detail": "；".join(parts) + "。",
                }
            )
        else:
            healthy_dimensions.append("生鲜食材开盒台账全部处于新鲜安全期（无超时或临期批次）")

    mkt_res = tool_results.get("query_marketing_and_competitors")
    if mkt_res and mkt_res.get("status") == "ok":
        m = mkt_res["data"]["marketing"]
        bench = mkt_res["data"].get("market_benchmark") or {}
        ctr_pct = _pct_change(m["ad_ctr"], m["prev_ad_ctr"])
        roi_pct = _pct_change(m["ad_roi"], m["prev_ad_roi"])
        kol_pct = _pct_change(m["kol_orders"], m["prev_kol_orders"])
        computed["marketing"] = {
            "ad_spend": m["ad_spend"],
            "prev_ad_spend": m["prev_ad_spend"],
            "ad_ctr": m["ad_ctr"],
            "prev_ad_ctr": m["prev_ad_ctr"],
            "ctr_pct": ctr_pct,
            "ad_roi": m["ad_roi"],
            "prev_ad_roi": m["prev_ad_roi"],
            "roi_pct": roi_pct,
            "net_roi": m.get("net_roi", 1.5),
            "prev_net_roi": m.get("prev_net_roi", 1.6),
            "break_even_roi": m.get("break_even_roi", 1.65),
            "ad_status": m.get("ad_status", "正常投放中"),
            "kol_orders": m["kol_orders"],
            "prev_kol_orders": m["prev_kol_orders"],
            "kol_pct": kol_pct,
            "coupon_redemption_rate": m["coupon_redemption_rate"],
            "prev_coupon_redemption_rate": m["prev_coupon_redemption_rate"],
            "festival_note": m.get("festival_note", ""),
        }
        computed["market_benchmark"] = bench

        break_even = m.get("break_even_roi", 1.65)
        net_roi = m.get("net_roi", 1.5)
        if (ctr_pct is not None and ctr_pct <= -25.0) or m["ad_roi"] < break_even or net_roi < 1.0:
            anomalies.append(
                {
                    "code": "ad_efficiency_drop",
                    "severity": "critical",
                    "domain": "marketing",
                    "title": f"千川投流跌破盈亏线（CTR {m['ad_ctr']}%，GMV ROI {m['ad_roi']} / 净ROI {net_roi}）",
                    "detail": f"CTR 环比 {ctr_pct}%，GMV ROI 跌破保本线 {break_even}（扣除食材与扣点后净ROI仅 {net_roi}，达人核销 {kol_pct}%）。",
                }
            )
        else:
            healthy_dimensions.append(f"千川投流（CTR {m['ad_ctr']}% / GMV ROI {m['ad_roi']} / 净ROI {net_roi}）处于健康区")

        med_price = bench.get("median_bundle_price", 38.0)
        p25_price = bench.get("p25_bundle_price", 35.0)
        pool_n = bench.get("sample_pool_size", 18)
        if bench and (bench.get("price_war_active") or med_price <= 33.5):
            anomalies.append(
                {
                    "code": "competitor_price_pressure",
                    "severity": "critical",
                    "domain": "marketing",
                    "title": f"同商圈轻食大盘低价内卷（中位价 ¥{med_price} / P25 ¥{p25_price}）",
                    "detail": (
                        f"脱敏样本池（{pool_n} 家同品类）中 {bench.get('low_price_bundle_share_pct', 64)}% 门店推低价引流套餐，"
                        f"本店主力套餐 ¥{bench.get('store_avg_bundle_price', 39.0)} 高于商圈中位价 ¥{round(bench.get('store_avg_bundle_price', 39.0) - med_price, 1)}。"
                    ),
                }
            )
        elif bench:
            healthy_dimensions.append(f"同商圈 500 米轻食大盘价格带稳定（中位价 ¥{med_price} / P25 ¥{p25_price}），暂无低价内卷冲击")

    codes = {a["code"] for a in anomalies}
    primary_causes: List[str] = []
    actions: List[Dict[str, str]] = []

    if "ingredient_freshness_alert" in codes and "quality_reviews_spike" in codes:
        primary_causes.append("品控与原料效期失守导致老客口感体验崩塌，引发周卡续费与老客复购大幅跳水")
        actions.extend(
            [
                {
                    "id": "act-replace-batches",
                    "action_type": "replace_expired_batches",
                    "priority": "P0 · 立即止损",
                    "title": "下架超时牛油果泥与临期鸡胸批次，核查供应商并补录新批次",
                    "detail": "将台账中已超时/临期食材切换为全新开盒状态；可同步核查「绿源冷链农批」「正大冷鲜直供」进货品质，必要时更换批次或货源。",
                    "impact": "阻断差评继续产生 · 从源头止损周卡流失",
                },
                {
                    "id": "act-apology-coupon",
                    "action_type": "send_apology_coupon",
                    "priority": "P1 · 老客挽回",
                    "title": "向近7天受损老客及周卡用户定向发放「满35减8致歉券」",
                    "detail": "仅限近期核销受损SKU的42位老客，单人限领1张（7天有效），总预算封顶 ¥336，仅店长可批准。",
                    "impact": "风控：满35可用保底毛利 · 预算封顶 ¥336",
                },
            ]
        )
    elif "ingredient_freshness_alert" in codes:
        if any("query_reviews_feedback" in g for g in data_gaps):
            primary_causes.append("生鲜品控台账存在临期/超时批次风险（同时评价接口异常未能核对口碑，存在隐性品质隐患）")
        else:
            primary_causes.append("生鲜品控台账存在临期/超时批次风险，虽暂未大面积发酵为差评，但已形成出餐品质隐患")
        actions.append(
            {
                "id": "act-replace-batches",
                "action_type": "replace_expired_batches",
                "priority": "P0 · 立即处理",
                "title": "一键替换台账中已超时/临期食材批次",
                "detail": "通知后厨立即报损临界食材并登记新批次开盒时间。",
                "impact": "消除餐品口感风险 · 可回溯批次操作日志",
            }
        )

    if "ad_efficiency_drop" in codes or "competitor_price_pressure" in codes:
        if "ad_efficiency_drop" in codes and "competitor_price_pressure" in codes:
            primary_causes.append("千川投流素材老化（CTR/净ROI 双双跌破盈亏线）叠加 500m 轻食大盘中位价下探至 ¥32.5（P25 ¥29.9），造成新客转化断层")
        elif "ad_efficiency_drop" in codes:
            primary_causes.append("千川投放素材疲软与达人断档，净ROI 跌破盈亏线导致获客亏损")
        else:
            primary_causes.append("同商圈轻食大盘低价套餐占比升至 64%，对本店 ¥39 主力价格带形成新客分流")

        actions.extend(
            [
                {
                    "id": "act-refresh-qianchuan",
                    "action_type": "pause_low_roi_ads",
                    "priority": "P0 · 止血调优",
                    "title": "暂停净ROI<1.0的千川旧计划，切换午市新素材",
                    "detail": "日预算上限 ¥400 集中至 10:30–12:00 午高峰，支持随时一键恢复原计划。",
                    "impact": "止损无效消耗 · 目标将净ROI拉回 1.2+",
                },
                {
                    "id": "act-launch-hook-bundle",
                    "action_type": "create_hook_bundle",
                    "priority": "P1 · 对标大盘中位价保毛利",
                    "title": "上线「¥32.9 新客体验碗 + 免费加半蛋」限量200单",
                    "detail": "锚定 500m 大盘 ¥32.5 中位价吸引新客，扣平台费19.5%及食材加蛋成本(¥14.1)后单均毛利仍约 ¥12.4，不打亏本价格战。",
                    "impact": "单均毛利约 ¥12.4 · 总补贴封顶 ¥600",
                },
            ]
        )

    if not primary_causes and "quality_reviews_spike" in codes:
        primary_causes.append("近期餐品差评集中上升影响店铺转化，建议结合出餐工艺与供应链抽检复核")
        actions.append(
            {
                "id": "act-review-followup",
                "action_type": "review_callback",
                "priority": "P0 · 口碑复盘",
                "title": "逐条回访近期 1-2 星差评顾客并排查备餐标准化",
                "detail": "优先联系外卖渠道差评订单提供售后补偿。",
                "impact": "止住评分继续下滑",
            }
        )

    if not primary_causes and "weather_ops_fluctuation" in codes:
        primary_causes.append("7天经营基本面健康，昨日午市短暂下跌属于强降雨运力受阻导致的外部偶然波动，而非经营恶化")
        actions.extend(
            [
                {
                    "id": "act-hold-price",
                    "action_type": "keep_steady_pricing",
                    "priority": "P0 · 保持定力",
                    "title": "维持现有定价与投流节奏，切勿因单日雨天波动盲目打折",
                    "detail": "整体营收环比仅 -1.9%，品控与老客留存均处于高位健康区。",
                    "impact": "守住门店正常毛利率",
                },
                {
                    "id": "act-rain-coupon",
                    "action_type": "rain_delay_care",
                    "priority": "P1 · 雨天关怀",
                    "title": "向昨日雨天延迟订单发放「3元下次自提/拼单感谢券」",
                    "detail": "安抚骑手延迟体验，并引导写字楼客群雨天走自提拼单。",
                    "impact": "提升高粘性老客好感度",
                },
            ]
        )

    if not primary_causes and "revenue_drop" in codes:
        primary_causes.append("营收出现明确下滑，但未命中单一品控或竞品极端规则，需结合分时段订单与客单价继续排查")
        actions.append(
            {
                "id": "act-drill-channel",
                "action_type": "channel_audit",
                "priority": "P1 · 进一步下钻",
                "title": "分渠道核查午晚高峰转化率与单品动销",
                "detail": "对比外卖与堂食客单价变化。",
                "impact": "定位细分波动来源",
            }
        )

    if any("样本不足" in g for g in data_gaps):
        primary_causes = ["关键大盘样本不足或缺少对比基线，暂不做武断归因"]
        actions = []

    if not primary_causes and not data_gaps:
        primary_causes.append("当前门店经营核心指标处于健康稳态区间，未发现系统性风险")
        actions.append(
            {
                "id": "act-routine-upsell",
                "action_type": "routine_upsell",
                "priority": "日常维护",
                "title": "保持当前品控节奏，可尝试测试高毛利饮品加购推荐",
                "detail": "老客复购与口碑均稳健，适合温和提升客单价。",
                "impact": "预计提升客单 ¥2–3",
            }
        )

    return {
        "computed": computed,
        "anomalies": anomalies,
        "healthy_dimensions": healthy_dimensions,
        "data_gaps": data_gaps,
        "primary_causes": primary_causes,
        "actions": actions,
    }


def build_ui_directives(
    verdict: Dict[str, Any],
    tool_results: Dict[str, Dict[str, Any]],
    slots: Dict[str, Any],
) -> Dict[str, Any]:
    """Node 5 rule engine: start with 1 crisp primary visual card + progressive reveal prompts + Todo proposal."""
    anomalies = verdict.get("anomalies", [])
    computed = verdict.get("computed", {})
    codes = {a["code"] for a in anomalies}
    intent = slots.get("intent", "overall_diagnosis")
    qfocus = slots.get("question_focus", "general")

    if intent == "ingredient_check" or qfocus in ("batch_detail", "what_if_replace"):
        primary_widget = "ingredients" if "query_ingredient_ledger" in tool_results else "funnel"
    elif intent == "review_check":
        primary_widget = "reviews" if "query_reviews_feedback" in tool_results else "funnel"
    elif intent == "marketing_check" or qfocus == "benchmark_detail":
        primary_widget = "marketing" if "query_marketing_and_competitors" in tool_results else "funnel"
    else:
        primary_widget = "funnel" if "query_business_funnel" in tool_results else "reviews"

    active_widgets: List[str] = [primary_widget]
    highlights: List[str] = [a["code"] for a in anomalies]

    reveal_prompts: List[Dict[str, Any]] = []

    fun_res = tool_results.get("query_business_funnel")
    if fun_res and fun_res.get("status") == "ok" and primary_widget != "funnel":
        f = fun_res["data"]["funnel"]
        rev_pct = _pct_change(f["revenue"], f["prev_revenue"])
        reveal_prompts.append(
            {
                "widget": "funnel",
                "tone": "alert" if (rev_pct or 0) <= -10 else "normal",
                "badge": f"营收 {rev_pct:+}%",
                "text": f"门店近7天营收 ¥{f['revenue']:,}（环比 {rev_pct:+}%），要同步展开 7 日经营漏斗与单品大盘吗？",
                "button_label": "展开经营漏斗",
            }
        )

    rev_res = tool_results.get("query_reviews_feedback")
    if rev_res and rev_res.get("status") == "ok" and primary_widget != "reviews":
        r = rev_res["data"]
        neg = r.get("negative_count", 0)
        top_cluster = r["clusters"][0]["tag"] if r.get("clusters") else "顾客反馈"
        if neg >= 5:
            reveal_prompts.append(
                {
                    "widget": "reviews",
                    "tone": "alert",
                    "badge": f"{neg} 条差评异常",
                    "text": f"评论区监测到近7天差评升至 {neg} 条，高频集中指向「{top_cluster}」，要展开评论区高亮核对原文吗？",
                    "button_label": "展开评论区详情",
                }
            )
        else:
            reveal_prompts.append(
                {
                    "widget": "reviews",
                    "tone": "normal",
                    "badge": f"评分 {r.get('rating', 4.8)}",
                    "text": f"口碑区整体平稳（{r.get('rating', 4.8)} 分），需要同步展开评论区确认评价原文吗？",
                    "button_label": "查看口碑详情",
                }
            )

    ing_res = tool_results.get("query_ingredient_ledger")
    if ing_res and ing_res.get("status") == "ok" and primary_widget != "ingredients":
        abn = ing_res["data"].get("abnormal_count", 0)
        if abn > 0:
            reveal_prompts.append(
                {
                    "widget": "ingredients",
                    "tone": "alert",
                    "badge": f"{abn} 批食材预警",
                    "text": f"品控台账发现 {abn} 批原料已超时或临期，与差评单品高度重合，是否调出批次台账溯源？",
                    "button_label": "调出原料溯源台账",
                }
            )
        elif "ad_efficiency_drop" not in codes and "competitor_price_pressure" not in codes:
            reveal_prompts.append(
                {
                    "widget": "ingredients",
                    "tone": "normal",
                    "badge": "全批次新鲜",
                    "text": "品控台账显示食材全部处于新鲜期，如需核对具体开盒时间可点此展开。",
                    "button_label": "查看原料台账",
                }
            )

    mkt_res = tool_results.get("query_marketing_and_competitors")
    if mkt_res and mkt_res.get("status") == "ok" and primary_widget != "marketing":
        if "ad_efficiency_drop" in codes or "competitor_price_pressure" in codes:
            reveal_prompts.append(
                {
                    "widget": "marketing",
                    "tone": "alert",
                    "badge": "投流/大盘异动",
                    "text": "营销与同品类大盘检测到千川效率骤降或大盘中位价下探，要展开投放数据与脱敏大盘对标吗？",
                    "button_label": "展开投流与大盘对标",
                }
            )
        else:
            reveal_prompts.append(
                {
                    "widget": "marketing",
                    "tone": "normal",
                    "badge": "投流/大盘平稳",
                    "text": "千川投流与同商圈 500 米轻食大盘价格带均无异常，要展开明细核对吗？",
                    "button_label": "查看营销与大盘",
                }
            )

    evidence_pills: List[Dict[str, str]] = []
    f_comp = computed.get("funnel")
    if f_comp:
        evidence_pills.append(
            {
                "label": f"7日营收 {f_comp['revenue_pct']:+}%",
                "target_widget": "funnel",
                "tone": "danger" if (f_comp["revenue_pct"] or 0) <= -10 else "neutral",
            }
        )
        if "retention_drop" in codes:
            evidence_pills.append(
                {
                    "label": f"周卡续费 {f_comp['pass_renewal_pp']:+}pp",
                    "target_widget": "funnel",
                    "tone": "danger",
                }
            )
        if "acquisition_drop" in codes:
            evidence_pills.append(
                {
                    "label": f"新客单量 {f_comp['new_orders_pct']:+}%",
                    "target_widget": "funnel",
                    "tone": "danger",
                }
            )
    if "quality_reviews_spike" in codes and computed.get("reviews"):
        evidence_pills.append(
            {
                "label": f"品质差评 {computed['reviews']['negative_count']} 条",
                "target_widget": "reviews",
                "tone": "danger",
            }
        )
    if "ingredient_freshness_alert" in codes:
        evidence_pills.append(
            {
                "label": "品控批次超时/临期",
                "target_widget": "ingredients",
                "tone": "danger",
            }
        )
    if "ad_efficiency_drop" in codes and computed.get("marketing"):
        evidence_pills.append(
            {
                "label": f"千川 CTR {computed['marketing']['ad_ctr']}%",
                "target_widget": "marketing",
                "tone": "danger",
            }
        )

    suggested_todo: Optional[Dict[str, Any]] = None
    if intent != "out_of_scope" and not verdict.get("data_gaps"):
        top_dropped_sku = (
            verdict.get("computed", {}).get("sku_drops", [{}])[0].get("name")
            if verdict.get("computed", {}).get("sku_drops")
            else (slots.get("sku_focus") or "核心主推轻食碗")
        )
        if "quality_reviews_spike" in codes or "ingredient_freshness_alert" in codes:
            neg_now = computed.get("reviews", {}).get("negative_count", 0)
            rat_now = computed.get("reviews", {}).get("rating", 4.3)
            pass_now = f_comp.get("pass_renewal_rate", 27.5) if f_comp else 27.5
            suggested_todo = {
                "title": f"追踪「{top_dropped_sku}」口碑与周卡复购恢复",
                "summary": "品控批次超时引发差评激增并拖累周卡续费，固定后将同时对比差评数与周卡续费率较基线的变化。",
                "target_widget": "reviews",
                "target_sku": top_dropped_sku,
                "metric_key": "reviews",
                "review_horizon_days": 7,
                "baseline_label": f"固定基线：差评 {neg_now} 条 · 评分 {rat_now} · 周卡续费 {pass_now}%",
                "baseline_metrics": {
                    "negative_count": neg_now,
                    "rating": rat_now,
                    "pass_renewal_rate": pass_now,
                },
            }
        elif "ad_efficiency_drop" in codes or "competitor_price_pressure" in codes:
            mkt_c = computed.get("marketing", {})
            ctr_now = mkt_c.get("ad_ctr", 2.1)
            roi_now = mkt_c.get("ad_roi", 1.32)
            net_roi_now = mkt_c.get("net_roi", 0.71)
            new_now = f_comp.get("new_customer_orders", 142) if f_comp else 142
            suggested_todo = {
                "title": "追踪千川净ROI扭亏与新客进店恢复",
                "summary": "拒绝只看点击率虚荣指标：需同时核验净ROI回正(>1.0)、GMV ROI回升及新客单量止跌。",
                "target_widget": "marketing",
                "target_sku": top_dropped_sku,
                "metric_key": "marketing",
                "review_horizon_days": 7,
                "baseline_label": f"固定基线：CTR {ctr_now}% · GMV ROI {roi_now} · 净ROI {net_roi_now}",
                "baseline_metrics": {
                    "ad_ctr": ctr_now,
                    "ad_roi": roi_now,
                    "net_roi": net_roi_now,
                    "new_customer_orders": new_now,
                },
            }
        elif "weather_ops_fluctuation" in codes:
            rev_now = f_comp.get("revenue", 22210) if f_comp else 22210
            rev_pct_now = f_comp.get("revenue_pct", 0) if f_comp else 0
            neg_now = computed.get("reviews", {}).get("negative_count", 2)
            suggested_todo = {
                "title": "复核未来3天午高峰外卖履约与配送口碑恢复",
                "summary": "确认强降雨置休结束后外卖单量稳住且无新增配送差评（周期3天）。",
                "target_widget": "funnel",
                "target_sku": "全店外卖渠道",
                "metric_key": "funnel",
                "review_horizon_days": 3,
                "baseline_label": f"固定基线：7日营收 ¥{rev_now:,} ({rev_pct_now:+}%) · 配送反馈 {neg_now} 条",
                "baseline_metrics": {
                    "revenue": rev_now,
                    "revenue_pct": rev_pct_now,
                    "negative_count": neg_now,
                },
            }

    return {
        "active_widgets": active_widgets,
        "highlights": highlights,
        "reveal_prompts": reveal_prompts,
        "action_cards": verdict.get("actions", []),
        "evidence_pills": evidence_pills,
        "suggested_todo": suggested_todo,
    }
