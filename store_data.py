"""Mutable in-memory store database and 3 preset scenarios for 商家经营助手 (Demo Store: 春信轻食 FreshBowl)."""

from copy import deepcopy
from datetime import datetime
from typing import Any, Dict, List, Optional


STORE_META: Dict[str, Any] = {
    "platform_name": "商家经营助手",
    "store_id": "FB-SH-001",
    "store_name": "春信轻食 FreshBowl",
    "branch_name": "上海杨浦店",
    "account_email": "store@chunxin-fresh.cn",
    "plan_tier": "标准版入驻商户",
    "category": "现制轻食沙拉 / 健康餐",
    "business_hours": "09:30 - 21:00",
    "main_channels": [
        "抖音本地生活（原生直连）",
        "外部外卖平台（商家自主上传近30天报表扩展）",
    ],
}


def _recompute_ingredient_status(item: Dict[str, Any]) -> Dict[str, Any]:
    hours = float(item.get("remaining_hours", 0))
    if hours <= 0:
        item["status"] = "expired"
    elif hours <= 4:
        item["status"] = "expiring"
    else:
        item["status"] = "normal"
    return item


def _build_base_healthy_ingredients() -> List[Dict[str, Any]]:
    return [
        {
            "batch_id": "BATCH-AVO-1129",
            "name": "哈斯牛油果泥",
            "supplier": "绿源冷链农批",
            "storage_zone": "冷藏 2-4℃",
            "opened_by": "早班 · 李师傅",
            "opened_at": "11-29 08:30",
            "shelf_life_hours": 24,
            "remaining_hours": 18,
            "estimated_waste_cost": 0,
            "status": "normal",
            "linked_skus": ["招牌牛油果鸡胸轻食碗"],
        },
        {
            "batch_id": "BATCH-CHK-1129",
            "name": "低温慢煮鸡胸肉",
            "supplier": "正大冷鲜直供",
            "storage_zone": "冷藏 0-4℃",
            "opened_by": "早班 · 李师傅",
            "opened_at": "11-29 08:00",
            "shelf_life_hours": 36,
            "remaining_hours": 28,
            "estimated_waste_cost": 0,
            "status": "normal",
            "linked_skus": ["招牌牛油果鸡胸轻食碗", "轻盈低脂双拼周卡（5次）"],
        },
        {
            "batch_id": "BATCH-KAL-1129",
            "name": "有机羽衣甘蓝",
            "supplier": "绿谷有机农场",
            "storage_zone": "保鲜风幕柜",
            "opened_by": "早班 · 王姐",
            "opened_at": "11-29 07:00",
            "shelf_life_hours": 48,
            "remaining_hours": 38,
            "estimated_waste_cost": 0,
            "status": "normal",
            "linked_skus": ["全线沙拉碗"],
        },
        {
            "batch_id": "BATCH-SAL-1129",
            "name": "挪威三文鱼丁",
            "supplier": "挪威极地水产",
            "storage_zone": "冰鲜 0-2℃",
            "opened_by": "早班 · 李师傅",
            "opened_at": "11-29 07:15",
            "shelf_life_hours": 24,
            "remaining_hours": 16,
            "estimated_waste_cost": 0,
            "status": "normal",
            "linked_skus": ["炙烤三文鱼藜麦碗"],
        },
        {
            "batch_id": "BATCH-ORG-1129",
            "name": "赣南鲜切橙肉",
            "supplier": "鲜丰果蔬基地",
            "storage_zone": "果切冷藏盒",
            "opened_by": "早班 · 王姐",
            "opened_at": "11-29 09:10",
            "shelf_life_hours": 24,
            "remaining_hours": 19,
            "estimated_waste_cost": 0,
            "status": "normal",
            "linked_skus": ["鲜橙烟熏鸭胸谷物碗", "羽衣甘蓝鲜橙果昔"],
        },
        {
            "batch_id": "BATCH-EGG-1129",
            "name": "温泉水波蛋液",
            "supplier": "圣迪乐蛋品直供",
            "storage_zone": "冷藏 2-4℃",
            "opened_by": "早班 · 陈厨",
            "opened_at": "11-29 08:20",
            "shelf_life_hours": 18,
            "remaining_hours": 14,
            "estimated_waste_cost": 0,
            "status": "normal",
            "linked_skus": ["黑椒嫩牛能量热碗", "招牌牛油果鸡胸轻食碗"],
        },
        {
            "batch_id": "BATCH-DRS-1129",
            "name": "低脂油醋汁基料",
            "supplier": "味好美商用冷链",
            "storage_zone": "备餐台冷藏抽屉",
            "opened_by": "早班 · 王姐",
            "opened_at": "11-28 09:00",
            "shelf_life_hours": 72,
            "remaining_hours": 52,
            "estimated_waste_cost": 0,
            "status": "normal",
            "linked_skus": ["全线沙拉碗"],
        },
    ]


def _build_market_benchmark(mode: str) -> Dict[str, Any]:
    """Build anonymized category benchmark data (zero named competitor stores)."""
    privacy_note = "脱敏聚合大盘 · 仅展示同品类排名分位、平均值与中位数，严守平台数据隐私边界（不披露单店明细）"
    default_slice = {
        "category": "salad",
        "radius": "500m",
        "price_band": "30_45",
        "period": "7d_all",
        "slice_label": "轻食沙拉 · 500米核心圈 · ¥30-45 同价位 · 近7天全天",
        "sample_pool_size": 18,
    }
    if mode == "scenario_b":
        return {
            "privacy_note": privacy_note,
            "price_war_active": True,
            "store_avg_bundle_price": 39.0,
            "avg_bundle_price": 33.4,
            "median_bundle_price": 32.5,
            "p25_bundle_price": 29.9,
            "low_price_bundle_share_pct": 64,
            "overall_rank": 14,
            "sample_pool_size": 18,
            "overall_percentile_label": "第 14 / 18 位（后 22%）",
            "headline_summary": (
                "杨浦 500m 轻食大盘主力套餐中位价已下探至 ¥32.5（P25 下探 ¥29.9），64% 同类样本推出低价引流套餐；"
                "本店新客环比分位跌至第 17/18 位（后 6%），而老客复购仍稳居前 33%。"
            ),
            "default_slice": default_slice,
            "metrics": [
                {"key": "exposure_visit_rate", "label": "曝光 → 进店率", "unit": "%", "higher_better": True, "store_val": 9.2, "avg": 13.8, "median": 14.1, "top20": 17.6, "rank": 15, "pool_size": 18, "percentile_text": "后 17% 偏弱", "status": "lagging"},
                {"key": "ad_ctr", "label": "投流综合点击率 CTR", "unit": "%", "higher_better": True, "store_val": 2.1, "avg": 3.6, "median": 3.7, "top20": 4.8, "rank": 16, "pool_size": 18, "percentile_text": "后 11% 预警", "status": "lagging"},
                {"key": "bundle_price", "label": "主力套餐成交价", "unit": "¥", "higher_better": False, "store_val": 39.0, "avg": 33.4, "median": 32.5, "top20": 29.9, "rank": 15, "pool_size": 18, "percentile_text": "高于中位 ¥6.5", "status": "alert"},
                {"key": "new_orders_wow", "label": "新客首单周环比", "unit": "%", "higher_better": True, "store_val": -39.4, "avg": -2.5, "median": -1.8, "top20": 11.2, "rank": 17, "pool_size": 18, "percentile_text": "后 6% 断层", "status": "lagging"},
                {"key": "repeat_rate_30d", "label": "老客复购率", "unit": "%", "higher_better": True, "store_val": 40.6, "avg": 38.2, "median": 39.0, "top20": 44.5, "rank": 6, "pool_size": 18, "percentile_text": "Top 33% 稳健", "status": "healthy"},
            ],
        }
    if mode == "scenario_c":
        return {
            "privacy_note": privacy_note,
            "price_war_active": False,
            "store_avg_bundle_price": 39.0,
            "avg_bundle_price": 38.6,
            "median_bundle_price": 38.0,
            "p25_bundle_price": 35.0,
            "low_price_bundle_share_pct": 18,
            "overall_rank": 3,
            "sample_pool_size": 18,
            "overall_percentile_label": "第 3 / 18 位（Top 17%）",
            "headline_summary": "杨浦 500m 轻食大盘价格与投放效率平稳（中位价 ¥38.0 / P25 ¥35.0），本店综合分位稳居第 3/18 位（Top 17%）。",
            "default_slice": default_slice,
            "metrics": [
                {"key": "exposure_visit_rate", "label": "曝光 → 进店率", "unit": "%", "higher_better": True, "store_val": 14.5, "avg": 14.0, "median": 14.1, "top20": 17.5, "rank": 4, "pool_size": 18, "percentile_text": "Top 22% 领先", "status": "healthy"},
                {"key": "ad_ctr", "label": "投流综合点击率 CTR", "unit": "%", "higher_better": True, "store_val": 4.0, "avg": 3.6, "median": 3.7, "top20": 4.8, "rank": 4, "pool_size": 18, "percentile_text": "Top 22% 领先", "status": "healthy"},
                {"key": "bundle_price", "label": "主力套餐成交价", "unit": "¥", "higher_better": False, "store_val": 39.0, "avg": 38.6, "median": 38.0, "top20": 35.0, "rank": 9, "pool_size": 18, "percentile_text": "贴近中位线", "status": "healthy"},
                {"key": "new_orders_wow", "label": "新客首单周环比", "unit": "%", "higher_better": True, "store_val": -1.4, "avg": -2.1, "median": -1.8, "top20": 9.8, "rank": 7, "pool_size": 18, "percentile_text": "前 39% 稳健", "status": "healthy"},
                {"key": "repeat_rate_30d", "label": "老客复购率", "unit": "%", "higher_better": True, "store_val": 41.2, "avg": 38.5, "median": 39.2, "top20": 44.8, "rank": 3, "pool_size": 18, "percentile_text": "Top 17% 标杆", "status": "healthy"},
            ],
        }
    return {
        "privacy_note": privacy_note,
        "price_war_active": False,
        "store_avg_bundle_price": 39.0,
        "avg_bundle_price": 38.6,
        "median_bundle_price": 38.0,
        "p25_bundle_price": 35.0,
        "low_price_bundle_share_pct": 18,
        "overall_rank": 12,
        "sample_pool_size": 18,
        "overall_percentile_label": "第 12 / 18 位（中游偏下）",
        "headline_summary": (
            "杨浦 500m 轻食大盘价格平稳（中位价 ¥38.0 / P25 ¥35.0），本店曝光进店（14.2%）与投流 CTR（3.8%）处于前 40%，"
            "仅老客复购滑落至第 15/18 位（后 17%），说明瓶颈在内部品控与口碑留存。"
        ),
        "default_slice": default_slice,
        "metrics": [
            {"key": "exposure_visit_rate", "label": "曝光 → 进店率", "unit": "%", "higher_better": True, "store_val": 14.2, "avg": 14.0, "median": 14.1, "top20": 17.5, "rank": 8, "pool_size": 18, "percentile_text": "前 44% 稳健", "status": "healthy"},
            {"key": "ad_ctr", "label": "投流综合点击率 CTR", "unit": "%", "higher_better": True, "store_val": 3.8, "avg": 3.6, "median": 3.7, "top20": 4.8, "rank": 7, "pool_size": 18, "percentile_text": "前 39% 健康", "status": "healthy"},
            {"key": "bundle_price", "label": "主力套餐成交价", "unit": "¥", "higher_better": False, "store_val": 39.0, "avg": 38.6, "median": 38.0, "top20": 35.0, "rank": 9, "pool_size": 18, "percentile_text": "贴近中位线", "status": "healthy"},
            {"key": "new_orders_wow", "label": "新客首单周环比", "unit": "%", "higher_better": True, "store_val": -2.8, "avg": -2.1, "median": -1.8, "top20": 9.8, "rank": 10, "pool_size": 18, "percentile_text": "中游平稳", "status": "healthy"},
            {"key": "repeat_rate_30d", "label": "老客复购率", "unit": "%", "higher_better": True, "store_val": 28.4, "avg": 38.5, "median": 39.2, "top20": 44.8, "rank": 15, "pool_size": 18, "percentile_text": "后 17% 预警", "status": "lagging"},
        ],
    }


def _enrich_review_order_details(item: Dict[str, Any], idx: int) -> None:
    """Attach realistic customer profile and order details to each review item if missing."""
    if item.get("order_id") and item.get("customer_name"):
        return
    names = ["林女士", "陈先生", "周小姐", "吴先生", "许女士", "沈先生", "顾小姐", "陆先生", "韩女士", "方先生", "郑小姐", "唐先生"]
    sku = str(item.get("sku") or "招牌牛油果鸡胸轻食碗")
    channel = str(item.get("channel") or "抖音随心团")
    is_pass = "周卡" in sku or "周卡" in str(item.get("text", ""))
    is_neg = int(item.get("rating", 5)) <= 3
    date_part = str(item.get("date") or "11-29 12:00").split(" ")[0].replace("-", "")

    item.setdefault("customer_name", names[idx % len(names)])
    item.setdefault(
        "customer_tier",
        "周卡老客 · 累计下单 9 次" if is_pass else ("午市常客 · 累计下单 6 次" if idx % 2 == 0 else "复购熟客 · 累计下单 3 次"),
    )
    item.setdefault("order_id", f"ORD-2026{date_part}-{840 + idx * 17:04d}")
    if "三文鱼" in sku:
        items_list = [f"{sku} ×1", "无糖冷萃乌龙 ×1"]
        amount = 58.0
    elif "周卡" in sku:
        items_list = ["轻盈低脂双拼周卡（第3次核销）", "招牌牛油果鸡胸轻食碗 ×1", "低脂油醋汁（标准）"]
        amount = 29.8
    elif "鸭胸" in sku:
        items_list = [f"{sku} ×1", "羽衣甘蓝鲜橙果昔 ×1"]
        amount = 54.0
    elif "嫩牛" in sku:
        items_list = [f"{sku} ×1", "温泉水波蛋（加料） ×1"]
        amount = 47.0
    else:
        items_list = [f"{sku} ×1", "羽衣甘蓝鲜橙果昔 ×1" if idx % 2 == 0 else "低脂油醋汁（分装） ×1"]
        amount = 57.0 if idx % 2 == 0 else 39.0
    item.setdefault("order_items", items_list)
    item.setdefault("order_amount", amount)
    item.setdefault("fulfill_mode", "到店堂食核销" if "堂食" in channel else ("外卖配送 · 31 分钟送达" if is_neg else "外卖配送 · 24 分钟送达"))
    item.setdefault("merchant_reply", None)
    item.setdefault("replied_at", "")
    item.setdefault("reply_source", "")


def _recompute_active_channels(data: Dict[str, Any]) -> None:
    """Recompute funnel and review aggregates from active platform sources (Douyin default + enabled imports)."""
    sources = data.get("channel_sources")
    if not isinstance(sources, dict) or "douyin" not in sources:
        return

    active_keys: List[str] = ["douyin"]
    for ext_key in ("meituan", "eleme", "jd"):
        src = sources.get(ext_key)
        if src and src.get("imported") and src.get("enabled"):
            active_keys.append(ext_key)

    funnel = data["funnel"]
    rev_sum = sum(sources[k]["revenue"] for k in active_keys)
    prev_rev_sum = sum(sources[k]["prev_revenue"] for k in active_keys)
    ord_sum = sum(sources[k]["orders"] for k in active_keys)
    prev_ord_sum = sum(sources[k]["prev_orders"] for k in active_keys)
    net_sum = sum(sources[k]["net_profit"] for k in active_keys)
    prev_net_sum = sum(sources[k]["prev_net_profit"] for k in active_keys)
    waste_sum = sum(sources[k]["waste_cost"] for k in active_keys)
    prev_waste_sum = sum(sources[k]["prev_waste_cost"] for k in active_keys)
    new_ord_sum = sum(sources[k]["new_customer_orders"] for k in active_keys)
    prev_new_ord_sum = sum(sources[k]["prev_new_customer_orders"] for k in active_keys)

    rep_weighted = sum(sources[k]["repeat_rate"] * sources[k]["orders"] for k in active_keys) / max(1, ord_sum)
    prev_rep_weighted = sum(sources[k]["prev_repeat_rate"] * sources[k]["prev_orders"] for k in active_keys) / max(1, prev_ord_sum)

    funnel["revenue"] = rev_sum
    funnel["prev_revenue"] = prev_rev_sum
    funnel["orders"] = ord_sum
    funnel["prev_orders"] = prev_ord_sum
    funnel["avg_order_value"] = round(rev_sum / max(1, ord_sum), 1)
    funnel["net_profit"] = net_sum
    funnel["prev_net_profit"] = prev_net_sum
    funnel["ingredient_waste_cost"] = waste_sum
    funnel["prev_ingredient_waste_cost"] = prev_waste_sum
    funnel["new_customer_orders"] = new_ord_sum
    funnel["prev_new_customer_orders"] = prev_new_ord_sum
    funnel["repeat_rate"] = round(rep_weighted, 1)
    funnel["prev_repeat_rate"] = round(prev_rep_weighted, 1)

    days = [pt["day"] for pt in sources["douyin"]["daily_trend"]]
    merged_trend: List[Dict[str, Any]] = []
    for idx, day_lbl in enumerate(days):
        merged_trend.append(
            {
                "day": day_lbl,
                "revenue": sum(sources[k]["daily_trend"][idx]["revenue"] for k in active_keys),
                "prev": sum(sources[k]["daily_trend"][idx]["prev"] for k in active_keys),
            }
        )
    funnel["daily_trend"] = merged_trend

    ch_map: Dict[str, Any] = {}
    for sub_k, sub_v in (sources["douyin"].get("sub_channels") or {}).items():
        ch_map[sub_k] = deepcopy(sub_v)
    for ext_key in ("meituan", "eleme", "jd"):
        if ext_key in active_keys:
            ext = sources[ext_key]
            ch_map[ext_key] = {
                "label": f"{ext['short_name']}外卖（已导入）",
                "revenue": ext["revenue"],
                "prev_revenue": ext["prev_revenue"],
                "orders": ext["orders"],
                "prev_orders": ext["prev_orders"],
                "repeat_rate": ext["repeat_rate"],
                "prev_repeat_rate": ext["prev_repeat_rate"],
            }
    funnel["channels"] = ch_map
    funnel["active_platforms"] = active_keys
    if active_keys == ["douyin"]:
        funnel["active_scope_label"] = "纯抖音原生数据（团购 + 随心团）"
    else:
        ext_names = [sources[k]["short_name"] for k in active_keys if k != "douyin"]
        funnel["active_scope_label"] = f"抖音原生 + {' & '.join(ext_names)}（商家导入合并）"

    reviews = data["reviews"]
    all_items = reviews.get("all_items") or reviews.get("items") or []
    for idx, raw_item in enumerate(all_items):
        _enrich_review_order_details(raw_item, idx)
    filtered_items = [deepcopy(item) for item in all_items if item.get("platform", "douyin") in active_keys]
    reviews["items"] = filtered_items
    neg_items = [item for item in filtered_items if int(item.get("rating", 5)) <= 3]
    reviews["negative_count"] = len(neg_items)

    weighted_rating = sum(sources[k]["rating"] * sources[k]["orders"] for k in active_keys) / max(1, ord_sum)
    reviews["rating"] = round(weighted_rating, 2)

    cluster_counts: Dict[str, Dict[str, Any]] = {}
    for item in neg_items:
        tag = item.get("cluster_tag")
        sent = item.get("cluster_sentiment", "delivery")
        if not tag:
            continue
        if tag not in cluster_counts:
            cluster_counts[tag] = {"tag": tag, "count": 0, "sentiment": sent}
        cluster_counts[tag]["count"] += 1
    reviews["clusters"] = sorted(cluster_counts.values(), key=lambda c: -c["count"])

    # Sync repeat_rate_30d in market_benchmark to match active funnel repeat_rate
    bench = data.get("market_benchmark")
    if isinstance(bench, dict):
        for row in bench.get("metrics", []):
            if row.get("key") == "repeat_rate_30d":
                row["store_val"] = funnel["repeat_rate"]
            elif row.get("key") == "new_orders_wow" and prev_new_ord_sum:
                row["store_val"] = round((new_ord_sum - prev_new_ord_sum) / prev_new_ord_sum * 100.0, 1)


def _build_scenarios() -> Dict[str, Dict[str, Any]]:
    days = ["11-23", "11-24", "11-25", "11-26", "11-27", "11-28", "11-29"]

    def make_trend(curr_vals: List[int], prev_vals: List[int]) -> List[Dict[str, Any]]:
        return [{"day": d, "revenue": c, "prev": p} for d, c, p in zip(days, curr_vals, prev_vals)]

    scenario_a: Dict[str, Any] = {
        "id": "scenario_a",
        "name": "剧本 A · 品控拖累老客复购",
        "tag": "品控溯源",
        "summary": "纯抖音默认视角下7日营收跌16.7%（导入美团/饿了么后总跌18.6%），投流平稳但老客复购与周卡续费暴跌，差评集中指向牛油果发黑与鸡胸发柴，品控台账存在超时与临期批次。",
        "channel_sources": {
            "douyin": {
                "short_name": "抖音",
                "label": "抖音本地生活（原生实时）",
                "native": True,
                "imported": True,
                "enabled": True,
                "revenue": 11260,
                "prev_revenue": 13520,
                "orders": 296,
                "prev_orders": 346,
                "net_profit": 1320,
                "prev_net_profit": 2680,
                "waste_cost": 760,
                "prev_waste_cost": 260,
                "new_customer_orders": 138,
                "prev_new_customer_orders": 142,
                "repeat_rate": 28.4,
                "prev_repeat_rate": 41.5,
                "rating": 4.35,
                "daily_trend": make_trend([1910, 1840, 1750, 1620, 1460, 1360, 1320], [1920, 1910, 1930, 1950, 1940, 1940, 1930]),
                "sub_channels": {
                    "douyin_groupbuy": {"label": "抖音团购 · 堂食/自提", "revenue": 5960, "prev_revenue": 6920, "orders": 157, "prev_orders": 175, "repeat_rate": 31.6, "prev_repeat_rate": 42.1},
                    "douyin_delivery": {"label": "抖音随心团 · 外卖", "revenue": 5300, "prev_revenue": 6600, "orders": 139, "prev_orders": 171, "repeat_rate": 24.8, "prev_repeat_rate": 40.9},
                },
            },
            "meituan": {
                "short_name": "美团",
                "label": "美团外卖（商家自主上传近30天）",
                "native": False,
                "imported": True,
                "enabled": False,
                "default_file_name": "美团商家版_近30天经营明细_1203.csv",
                "imported_file": "美团商家版_近30天经营明细_1203.csv",
                "last_uploaded_at": "12-03 14:20",
                "days_since_upload": 3,
                "revenue": 4820,
                "prev_revenue": 6150,
                "orders": 127,
                "prev_orders": 158,
                "net_profit": 430,
                "prev_net_profit": 980,
                "waste_cost": 290,
                "prev_waste_cost": 110,
                "new_customer_orders": 60,
                "prev_new_customer_orders": 62,
                "repeat_rate": 23.8,
                "prev_repeat_rate": 40.2,
                "rating": 4.21,
                "daily_trend": make_trend([850, 810, 770, 680, 610, 560, 540], [870, 860, 880, 890, 880, 890, 880]),
            },
            "eleme": {
                "short_name": "饿了么",
                "label": "饿了么（商家自主上传近30天）",
                "native": False,
                "imported": True,
                "enabled": False,
                "default_file_name": "饿了么商家后台_近30天账单_1118.csv",
                "imported_file": "饿了么商家后台_近30天账单_1118.csv",
                "last_uploaded_at": "11-18 10:15",
                "days_since_upload": 18,
                "revenue": 2340,
                "prev_revenue": 2960,
                "orders": 62,
                "prev_orders": 76,
                "net_profit": 210,
                "prev_net_profit": 460,
                "waste_cost": 130,
                "prev_waste_cost": 50,
                "new_customer_orders": 30,
                "prev_new_customer_orders": 31,
                "repeat_rate": 25.4,
                "prev_repeat_rate": 41.2,
                "rating": 4.28,
                "daily_trend": make_trend([420, 400, 370, 340, 310, 270, 230], [420, 420, 430, 440, 430, 410, 410]),
            },
            "jd": {
                "short_name": "京东",
                "label": "京东外卖（商家自主上传近30天）",
                "native": False,
                "imported": True,
                "enabled": False,
                "default_file_name": "京东外卖商家版_近30天经营明细_1102.csv",
                "imported_file": "京东外卖商家版_近30天经营明细_1102.csv",
                "last_uploaded_at": "11-02 16:40",
                "days_since_upload": 34,
                "revenue": 1960,
                "prev_revenue": 2450,
                "orders": 52,
                "prev_orders": 63,
                "net_profit": 180,
                "prev_net_profit": 390,
                "waste_cost": 110,
                "prev_waste_cost": 40,
                "new_customer_orders": 25,
                "prev_new_customer_orders": 26,
                "repeat_rate": 24.6,
                "prev_repeat_rate": 40.5,
                "rating": 4.24,
                "daily_trend": make_trend([350, 330, 310, 280, 260, 230, 200], [350, 350, 360, 360, 350, 340, 340]),
            },
        },
        "funnel": {
            "date_range_label": "近7天 vs 上7天",
            "revenue": 11260,
            "prev_revenue": 13520,
            "orders": 296,
            "prev_orders": 346,
            "avg_order_value": 38.0,
            "prev_avg_order_value": 39.0,
            "gross_margin_pct": 58.2,
            "prev_gross_margin_pct": 63.0,
            "platform_fee_rate": 19.5,
            "ingredient_waste_cost": 760,
            "prev_ingredient_waste_cost": 260,
            "net_profit": 1320,
            "prev_net_profit": 2680,
            "impressions": 18200,
            "prev_impressions": 18500,
            "visit_rate": 14.2,
            "prev_visit_rate": 14.6,
            "order_conversion_rate": 18.8,
            "prev_order_conversion_rate": 21.5,
            "new_customer_orders": 138,
            "prev_new_customer_orders": 142,
            "repeat_rate": 28.4,
            "prev_repeat_rate": 41.5,
            "pass_renewal_rate": 27.5,
            "prev_pass_renewal_rate": 52.0,
            "bundle_redemption_rate": 64.0,
            "prev_bundle_redemption_rate": 78.5,
            "daily_trend": [],
            "channels": {},
            "skus": [
                {"name": "招牌牛油果鸡胸轻食碗", "category": "核心爆品", "orders": 165, "prev_orders": 240, "revenue": 6435, "prev_revenue": 9360, "unit_price": 39.0, "margin_pct": 58.4, "avg_rating": 4.1},
                {"name": "轻盈低脂双拼周卡（5次）", "category": "周卡/月卡", "orders": 42, "prev_orders": 78, "revenue": 6258, "prev_revenue": 11622, "unit_price": 149.0, "margin_pct": 61.5, "avg_rating": 4.2},
                {"name": "炙烤三文鱼藜麦碗", "category": "高客单主食", "orders": 138, "prev_orders": 143, "revenue": 6348, "prev_revenue": 6578, "unit_price": 46.0, "margin_pct": 64.2, "avg_rating": 4.9},
                {"name": "鲜橙烟熏鸭胸谷物碗", "category": "招牌冷食", "orders": 76, "prev_orders": 81, "revenue": 2736, "prev_revenue": 2916, "unit_price": 36.0, "margin_pct": 63.0, "avg_rating": 4.8},
                {"name": "黑椒嫩牛能量热碗", "category": "热食主推", "orders": 64, "prev_orders": 66, "revenue": 2688, "prev_revenue": 2772, "unit_price": 42.0, "margin_pct": 59.8, "avg_rating": 4.85},
                {"name": "羽衣甘蓝鲜橙果昔", "category": "加购饮品", "orders": 92, "prev_orders": 98, "revenue": 1656, "prev_revenue": 1764, "unit_price": 18.0, "margin_pct": 72.5, "avg_rating": 4.9},
                {"name": "写字楼工作日月卡（20次）", "category": "周卡/月卡", "orders": 14, "prev_orders": 16, "revenue": 7812, "prev_revenue": 8928, "unit_price": 558.0, "margin_pct": 60.2, "avg_rating": 4.7},
            ],
        },
        "reviews": {
            "rating": 4.35,
            "prev_rating": 4.80,
            "negative_count": 5,
            "prev_negative_count": 2,
            "clusters": [],
            "items": [],
            "all_items": [
                {"id": "REV-901", "platform": "douyin", "date": "11-29 12:40", "channel": "抖音随心团", "sku": "招牌牛油果鸡胸轻食碗", "rating": 1, "sentiment": "negative", "linked_batch_id": "BATCH-AVO-1127", "cluster_tag": "牛油果发黑发苦", "cluster_sentiment": "quality", "text": "连续点了两周周卡，今天中午这碗牛油果泥明显发黑发苦，鸡胸肉也干巴巴的，失望不续卡了。", "keywords": ["牛油果发黑", "鸡胸肉干", "不续卡"]},
                {"id": "REV-902", "platform": "douyin", "date": "11-28 19:15", "channel": "抖音随心团", "sku": "招牌牛油果鸡胸轻食碗", "rating": 2, "sentiment": "negative", "linked_batch_id": "BATCH-CHK-1128", "cluster_tag": "鸡胸肉干柴有异味", "cluster_sentiment": "quality", "text": "鸡胸肉边缘发硬还有点酸味，怀疑不是今天新开的批次，以前味道挺稳的啊。", "keywords": ["鸡胸肉", "酸味", "批次"]},
                {"id": "REV-903", "platform": "douyin", "date": "11-28 13:05", "channel": "抖音团购/堂食", "sku": "轻盈低脂双拼周卡（5次）", "rating": 2, "sentiment": "negative", "linked_batch_id": "BATCH-AVO-1127", "cluster_tag": "牛油果发黑发苦", "cluster_sentiment": "quality", "text": "周卡第三次核销，牛油果吃起来有氧化味，体验比上周差很多。", "keywords": ["周卡", "牛油果", "氧化味"]},
                {"id": "REV-904", "platform": "douyin", "date": "11-27 18:22", "channel": "抖音随心团", "sku": "招牌牛油果鸡胸轻食碗", "rating": 1, "sentiment": "negative", "linked_batch_id": "BATCH-AVO-1127", "cluster_tag": "牛油果发黑发苦", "cluster_sentiment": "quality", "text": "牛油果泥颜色暗沉发苦，吃了一半扔了，售后也没主动联系处理。", "keywords": ["牛油果", "颜色暗沉"]},
                {"id": "REV-905", "platform": "douyin", "date": "11-27 12:18", "channel": "抖音团购/堂食", "sku": "招牌牛油果鸡胸轻食碗", "rating": 2, "sentiment": "negative", "linked_batch_id": "BATCH-CHK-1128", "cluster_tag": "鸡胸肉干柴有异味", "cluster_sentiment": "quality", "text": "鸡胸肉柴得咬不动，口感不如前两周新鲜。", "keywords": ["鸡胸肉柴"]},
                {"id": "REV-906", "platform": "douyin", "date": "11-29 12:10", "channel": "抖音随心团", "sku": "炙烤三文鱼藜麦碗", "rating": 5, "sentiment": "positive", "text": "三文鱼煎得外焦里嫩，藜麦饱腹感强，午休必点。", "keywords": ["三文鱼", "新鲜"]},
                {"id": "REV-907", "platform": "douyin", "date": "11-28 18:45", "channel": "抖音团购/堂食", "sku": "鲜橙烟熏鸭胸谷物碗", "rating": 5, "sentiment": "positive", "text": "鲜橙切片很甜水份足，搭配烟熏鸭胸一点都不腻。", "keywords": ["鲜橙", "甜度好"]},
                {"id": "REV-908", "platform": "douyin", "date": "11-28 12:05", "channel": "抖音团购/堂食", "sku": "黑椒嫩牛能量热碗", "rating": 5, "sentiment": "positive", "text": "冬天点热碗很舒服，水波蛋火候刚好。", "keywords": ["热碗", "水波蛋"]},
                {"id": "REV-909", "platform": "meituan", "date": "11-28 12:50", "channel": "美团外卖 · 导入", "sku": "招牌牛油果鸡胸轻食碗", "rating": 1, "sentiment": "negative", "linked_batch_id": "BATCH-AVO-1127", "cluster_tag": "牛油果发黑发苦", "cluster_sentiment": "quality", "text": "[美团报表导入] 牛油果泥发黑，混在菜里有一股苦味，老客不会再点了。", "keywords": ["牛油果", "发黑"]},
                {"id": "REV-910", "platform": "meituan", "date": "11-27 18:55", "channel": "美团外卖 · 导入", "sku": "轻盈低脂双拼周卡（5次）", "rating": 2, "sentiment": "negative", "linked_batch_id": "BATCH-AVO-1127", "cluster_tag": "牛油果发黑发苦", "cluster_sentiment": "quality", "text": "[美团报表导入] 这周点到两次不新鲜的牛油果泥，品控掉太快了。", "keywords": ["牛油果", "品控"]},
                {"id": "REV-911", "platform": "meituan", "date": "11-27 12:30", "channel": "美团外卖 · 导入", "sku": "招牌牛油果鸡胸轻食碗", "rating": 2, "sentiment": "negative", "linked_batch_id": "BATCH-CHK-1128", "cluster_tag": "鸡胸肉干柴有异味", "cluster_sentiment": "quality", "text": "[美团报表导入] 鸡胸肉发干微酸，希望后厨注意保质时间。", "keywords": ["鸡胸肉", "微酸"]},
                {"id": "REV-912", "platform": "eleme", "date": "11-28 13:12", "channel": "饿了么 · 导入", "sku": "招牌牛油果鸡胸轻食碗", "rating": 2, "sentiment": "negative", "cluster_tag": "酱料分量略少", "cluster_sentiment": "portion", "text": "[饿了么账单导入] 油醋汁给少了一半，牛油果颜色也有点发暗。", "keywords": ["油醋汁少", "发暗"]},
                {"id": "REV-913", "platform": "jd", "date": "11-01 12:35", "channel": "京东外卖 · 导入", "sku": "招牌牛油果鸡胸轻食碗", "rating": 2, "sentiment": "negative", "linked_batch_id": "BATCH-AVO-1127", "cluster_tag": "牛油果发黑发苦", "cluster_sentiment": "quality", "text": "[京东外卖导入] 牛油果泥氧化发暗，鸡胸口感也偏干（历史导入数据）。", "keywords": ["牛油果", "氧化"]},
            ],
        },
        "ingredients": [
            {"batch_id": "BATCH-AVO-1127", "name": "哈斯牛油果泥", "supplier": "绿源冷链农批", "storage_zone": "冷藏 2-4℃", "opened_by": "前日早班 · 李师傅", "opened_at": "11-27 07:30", "shelf_life_hours": 24, "remaining_hours": -4, "estimated_waste_cost": 740, "status": "expired", "linked_skus": ["招牌牛油果鸡胸轻食碗"]},
            {"batch_id": "BATCH-CHK-1128", "name": "低温慢煮鸡胸肉", "supplier": "正大冷鲜直供", "storage_zone": "冷藏 0-4℃", "opened_by": "昨日早班 · 李师傅", "opened_at": "11-28 08:00", "shelf_life_hours": 36, "remaining_hours": 2, "estimated_waste_cost": 440, "status": "expiring", "linked_skus": ["招牌牛油果鸡胸轻食碗", "轻盈低脂双拼周卡（5次）"]},
        ] + _build_base_healthy_ingredients()[2:],
        "marketing": {
            "ad_spend": 2800,
            "prev_ad_spend": 2750,
            "ad_ctr": 3.8,
            "prev_ad_ctr": 3.9,
            "ad_roi": 2.65,
            "prev_ad_roi": 2.72,
            "net_roi": 1.54,
            "prev_net_roi": 1.62,
            "break_even_roi": 1.65,
            "ad_status": "正常投放中",
            "coupon_redemption_rate": 31.2,
            "prev_coupon_redemption_rate": 32.0,
            "kol_orders": 62,
            "prev_kol_orders": 65,
            "festival_note": "本周无重大节假日或特殊大促节点",
            "campaigns": [
                {"name": "杨浦午市白领·三文鱼轻食碗拉新", "channel": "巨量本地推", "daily_budget": 200, "spend_7d": 1360, "ctr": 4.1, "gmv_roi": 2.85, "net_roi": 1.68, "creative_age_days": 8, "status": "投放健康"},
                {"name": "写字楼周卡·老客唤醒复购计划", "channel": "千川短视频", "daily_budget": 120, "spend_7d": 840, "ctr": 3.5, "gmv_roi": 2.48, "net_roi": 1.42, "creative_age_days": 11, "status": "正常投放"},
                {"name": "五角场晚市减脂热碗随心团计划", "channel": "抖音随心团", "daily_budget": 90, "spend_7d": 600, "ctr": 3.6, "gmv_roi": 2.42, "net_roi": 1.38, "creative_age_days": 6, "status": "正常投放"},
            ],
            "coupons": [
                {"name": "写字楼新人满35减5", "issued": 210, "redeemed": 68, "redemption_rate": 32.4, "threshold": "满35可用"},
                {"name": "周卡老客加购果昔立减4元", "issued": 120, "redeemed": 37, "redemption_rate": 30.8, "threshold": "仅限搭配主食碗"},
                {"name": "午市双人拼单满70减10", "issued": 95, "redeemed": 28, "redemption_rate": 29.5, "threshold": "11:00-13:30可用"},
            ],
            "kols": [
                {"name": "@创智干饭搭子", "tier": "腰部探店(12万粉)", "fee": 400, "orders": 28, "gmv": 1148, "status": "ROI稳健"},
                {"name": "@杨浦减脂日记", "tier": "本地KOC(3.8万粉)", "fee": 0, "orders": 21, "gmv": 819, "status": "置换合作"},
                {"name": "@五角场打工人食堂", "tier": "本地KOC(4.5万粉)", "fee": 200, "orders": 13, "gmv": 520, "status": "平稳"},
            ],
        },
        "market_benchmark": _build_market_benchmark("scenario_a"),
        "weather_ops": {
            "city": "上海市杨浦区",
            "temp_c": 18,
            "condition": "多云",
            "is_rainy": False,
            "delivery_note": "配送运力正常",
            "summary": "近7天上海市杨浦区晴到多云，午晚高峰运力稳定，无临时置休记录。",
            "had_rain_pause": False,
            "pause_minutes": 0,
            "affected_window": "",
        },
    }

    scenario_b: Dict[str, Any] = {
        "id": "scenario_b",
        "name": "剧本 B · 投流素材老化 + 大盘低价内卷",
        "tag": "流量大盘",
        "summary": "食材新鲜、老客复购稳健（40.6%），但千川 CTR 腰斩至 2.1%、净 ROI 跌至 0.71（已亏本），叠加 500 米同品类大盘中位价下探至 ¥32.5（P25 ¥29.9），导致新客单量骤降 39.4%。",
        "channel_sources": {
            "douyin": {
                "short_name": "抖音",
                "label": "抖音本地生活（原生实时）",
                "native": True,
                "imported": True,
                "enabled": True,
                "revenue": 11720,
                "prev_revenue": 13520,
                "orders": 304,
                "prev_orders": 346,
                "net_profit": 1210,
                "prev_net_profit": 2680,
                "waste_cost": 260,
                "prev_waste_cost": 260,
                "new_customer_orders": 86,
                "prev_new_customer_orders": 142,
                "repeat_rate": 40.8,
                "prev_repeat_rate": 41.5,
                "rating": 4.85,
                "daily_trend": make_trend([1900, 1810, 1730, 1640, 1590, 1540, 1510], [1920, 1910, 1930, 1950, 1940, 1940, 1930]),
                "sub_channels": {
                    "douyin_groupbuy": {"label": "抖音团购 · 堂食/自提", "revenue": 6430, "prev_revenue": 6920, "orders": 168, "prev_orders": 175, "repeat_rate": 41.8, "prev_repeat_rate": 42.1},
                    "douyin_delivery": {"label": "抖音随心团 · 外卖", "revenue": 5290, "prev_revenue": 6600, "orders": 136, "prev_orders": 171, "repeat_rate": 39.6, "prev_repeat_rate": 40.9},
                },
            },
            "meituan": {
                "short_name": "美团",
                "label": "美团外卖（商家自主上传近30天）",
                "native": False,
                "imported": True,
                "enabled": False,
                "default_file_name": "美团商家版_近30天经营明细_1203.csv",
                "imported_file": "美团商家版_近30天经营明细_1203.csv",
                "last_uploaded_at": "12-03 14:20",
                "days_since_upload": 3,
                "revenue": 5010,
                "prev_revenue": 6150,
                "orders": 130,
                "prev_orders": 158,
                "net_profit": 420,
                "prev_net_profit": 980,
                "waste_cost": 100,
                "prev_waste_cost": 110,
                "new_customer_orders": 38,
                "prev_new_customer_orders": 62,
                "repeat_rate": 40.1,
                "prev_repeat_rate": 40.5,
                "rating": 4.84,
                "daily_trend": make_trend([840, 790, 750, 700, 670, 640, 620], [870, 860, 880, 890, 880, 890, 880]),
            },
            "eleme": {
                "short_name": "饿了么",
                "label": "饿了么（商家自主上传近30天）",
                "native": False,
                "imported": True,
                "enabled": False,
                "default_file_name": "饿了么商家后台_近30天账单_1118.csv",
                "imported_file": "饿了么商家后台_近30天账单_1118.csv",
                "last_uploaded_at": "11-18 10:15",
                "days_since_upload": 18,
                "revenue": 2420,
                "prev_revenue": 2960,
                "orders": 64,
                "prev_orders": 76,
                "net_profit": 210,
                "prev_net_profit": 460,
                "waste_cost": 50,
                "prev_waste_cost": 50,
                "new_customer_orders": 18,
                "prev_new_customer_orders": 31,
                "repeat_rate": 40.2,
                "prev_repeat_rate": 41.0,
                "rating": 4.86,
                "daily_trend": make_trend([410, 380, 360, 350, 320, 300, 300], [420, 420, 430, 440, 430, 410, 410]),
            },
            "jd": {
                "short_name": "京东",
                "label": "京东外卖（商家自主上传近30天）",
                "native": False,
                "imported": True,
                "enabled": False,
                "default_file_name": "京东外卖商家版_近30天经营明细_1102.csv",
                "imported_file": "京东外卖商家版_近30天经营明细_1102.csv",
                "last_uploaded_at": "11-02 16:40",
                "days_since_upload": 34,
                "revenue": 2040,
                "prev_revenue": 2450,
                "orders": 54,
                "prev_orders": 63,
                "net_profit": 180,
                "prev_net_profit": 390,
                "waste_cost": 40,
                "prev_waste_cost": 40,
                "new_customer_orders": 15,
                "prev_new_customer_orders": 26,
                "repeat_rate": 40.3,
                "prev_repeat_rate": 40.8,
                "rating": 4.85,
                "daily_trend": make_trend([340, 320, 300, 290, 270, 260, 260], [350, 350, 360, 360, 350, 340, 340]),
            },
        },
        "funnel": {
            "date_range_label": "近7天 vs 上7天",
            "revenue": 11720,
            "prev_revenue": 13520,
            "orders": 304,
            "prev_orders": 346,
            "avg_order_value": 38.5,
            "prev_avg_order_value": 39.0,
            "gross_margin_pct": 62.5,
            "prev_gross_margin_pct": 63.0,
            "platform_fee_rate": 19.5,
            "ingredient_waste_cost": 260,
            "prev_ingredient_waste_cost": 260,
            "net_profit": 1210,
            "prev_net_profit": 2680,
            "impressions": 14100,
            "prev_impressions": 18500,
            "visit_rate": 9.2,
            "prev_visit_rate": 14.5,
            "order_conversion_rate": 20.8,
            "prev_order_conversion_rate": 21.5,
            "new_customer_orders": 86,
            "prev_new_customer_orders": 142,
            "repeat_rate": 40.8,
            "prev_repeat_rate": 41.5,
            "pass_renewal_rate": 50.8,
            "prev_pass_renewal_rate": 52.0,
            "bundle_redemption_rate": 76.2,
            "prev_bundle_redemption_rate": 78.5,
            "daily_trend": [],
            "channels": {},
            "skus": [
                {"name": "招牌牛油果鸡胸轻食碗", "category": "核心爆品", "orders": 188, "prev_orders": 240, "revenue": 7332, "prev_revenue": 9360, "unit_price": 39.0, "margin_pct": 62.5, "avg_rating": 4.85},
                {"name": "轻盈低脂双拼周卡（5次）", "category": "周卡/月卡", "orders": 74, "prev_orders": 78, "revenue": 11026, "prev_revenue": 11622, "unit_price": 149.0, "margin_pct": 62.0, "avg_rating": 4.9},
                {"name": "炙烤三文鱼藜麦碗", "category": "高客单主食", "orders": 120, "prev_orders": 143, "revenue": 5520, "prev_revenue": 6578, "unit_price": 46.0, "margin_pct": 64.2, "avg_rating": 4.85},
                {"name": "鲜橙烟熏鸭胸谷物碗", "category": "招牌冷食", "orders": 72, "prev_orders": 80, "revenue": 2592, "prev_revenue": 2880, "unit_price": 36.0, "margin_pct": 63.0, "avg_rating": 4.85},
                {"name": "黑椒嫩牛能量热碗", "category": "热食主推", "orders": 61, "prev_orders": 65, "revenue": 2562, "prev_revenue": 2730, "unit_price": 42.0, "margin_pct": 60.0, "avg_rating": 4.9},
                {"name": "羽衣甘蓝鲜橙果昔", "category": "加购饮品", "orders": 84, "prev_orders": 94, "revenue": 1512, "prev_revenue": 1692, "unit_price": 18.0, "margin_pct": 72.5, "avg_rating": 4.9},
                {"name": "写字楼工作日月卡（20次）", "category": "周卡/月卡", "orders": 15, "prev_orders": 16, "revenue": 8370, "prev_revenue": 8928, "unit_price": 558.0, "margin_pct": 60.5, "avg_rating": 4.9},
            ],
        },
        "reviews": {
            "rating": 4.85,
            "prev_rating": 4.82,
            "negative_count": 1,
            "prev_negative_count": 2,
            "clusters": [],
            "items": [],
            "all_items": [
                {"id": "REV-801", "platform": "douyin", "date": "11-28 12:50", "channel": "抖音随心团", "sku": "炙烤三文鱼藜麦碗", "rating": 3, "sentiment": "negative", "cluster_tag": "配送包装轻微洒漏", "cluster_sentiment": "delivery", "text": "食材依然很新鲜，就是袋子拎的时候汁水稍微撒了一点，其他都很满意。", "keywords": ["新鲜", "洒漏"]},
                {"id": "REV-802", "platform": "douyin", "date": "11-29 12:25", "channel": "抖音团购/堂食", "sku": "招牌牛油果鸡胸轻食碗", "rating": 5, "sentiment": "positive", "text": "牛油果很细腻，鸡胸也嫩，写字楼午饭一直在他家复购。", "keywords": ["细腻", "复购"]},
                {"id": "REV-803", "platform": "douyin", "date": "11-29 18:10", "channel": "抖音随心团", "sku": "鲜橙烟熏鸭胸谷物碗", "rating": 5, "sentiment": "positive", "text": "橙肉新鲜水润，就是最近看同商圈30元档引流套餐挺多，希望老板多出点高性价比组合。", "keywords": ["新鲜", "性价比组合"]},
                {"id": "REV-804", "platform": "douyin", "date": "11-27 13:15", "channel": "抖音团购/堂食", "sku": "轻盈低脂双拼周卡（5次）", "rating": 5, "sentiment": "positive", "text": "周卡每周稳稳续，出品一直在线。", "keywords": ["周卡", "稳定"]},
                {"id": "REV-805", "platform": "meituan", "date": "11-29 12:40", "channel": "美团外卖 · 导入", "sku": "招牌牛油果鸡胸轻食碗", "rating": 5, "sentiment": "positive", "text": "[美团报表导入] 品质很稳，配送包装完好。", "keywords": ["品质稳"]},
                {"id": "REV-806", "platform": "eleme", "date": "11-28 18:15", "channel": "饿了么 · 导入", "sku": "炙烤三文鱼藜麦碗", "rating": 5, "sentiment": "positive", "text": "[饿了么账单导入] 三文鱼挺新鲜，就是新客满减力度比周边小一点。", "keywords": ["新鲜", "满减"]},
                {"id": "REV-807", "platform": "jd", "date": "11-01 18:20", "channel": "京东外卖 · 导入", "sku": "招牌牛油果鸡胸轻食碗", "rating": 5, "sentiment": "positive", "text": "[京东外卖导入] 出餐很快品质稳，期待多点百亿补贴引流组合。", "keywords": ["出餐快", "品质稳"]},
            ],
        },
        "ingredients": _build_base_healthy_ingredients(),
        "marketing": {
            "ad_spend": 2950,
            "prev_ad_spend": 2750,
            "ad_ctr": 2.1,
            "prev_ad_ctr": 4.1,
            "ad_roi": 1.32,
            "prev_ad_roi": 2.72,
            "net_roi": 0.71,
            "prev_net_roi": 1.62,
            "break_even_roi": 1.65,
            "ad_status": "旧素材连续投放21天（ROI低于盈亏线）",
            "coupon_redemption_rate": 18.5,
            "prev_coupon_redemption_rate": 32.0,
            "kol_orders": 19,
            "prev_kol_orders": 65,
            "festival_note": "本周同批千川素材已连续投放21天未迭代，且达人探店未续约",
            "campaigns": [
                {"name": "通投泛流量·鸡胸轻食碗旧图计划", "channel": "千川短视频", "daily_budget": 240, "spend_7d": 1680, "ctr": 1.6, "gmv_roi": 1.08, "net_roi": 0.52, "creative_age_days": 21, "status": "已亏损·待暂停"},
                {"name": "商圈3km新客引流计划", "channel": "巨量本地推", "daily_budget": 120, "spend_7d": 820, "ctr": 2.4, "gmv_roi": 1.52, "net_roi": 0.88, "creative_age_days": 18, "status": "效率下滑"},
                {"name": "随心团·高毛利三文鱼复购计划", "channel": "抖音随心团", "daily_budget": 70, "spend_7d": 450, "ctr": 3.4, "gmv_roi": 2.35, "net_roi": 1.41, "creative_age_days": 7, "status": "正常投放"},
            ],
            "coupons": [
                {"name": "新客首单满38减5", "issued": 240, "redeemed": 38, "redemption_rate": 15.8, "threshold": "受商圈中位价下探影响"},
                {"name": "周卡老客加购果昔立减4元", "issued": 110, "redeemed": 32, "redemption_rate": 29.1, "threshold": "仅限老客"},
                {"name": "午市双人拼单满70减10", "issued": 80, "redeemed": 10, "redemption_rate": 12.5, "threshold": "11:00-13:30可用"},
            ],
            "kols": [
                {"name": "@创智干饭搭子", "tier": "腰部探店(12万粉)", "fee": 400, "orders": 11, "gmv": 429, "status": "本周未续投新视频"},
                {"name": "@杨浦减脂日记", "tier": "本地KOC(3.8万粉)", "fee": 0, "orders": 8, "gmv": 312, "status": "自然长尾"},
            ],
        },
        "market_benchmark": _build_market_benchmark("scenario_b"),
        "weather_ops": {
            "city": "上海市杨浦区",
            "temp_c": 19,
            "condition": "晴朗",
            "is_rainy": False,
            "delivery_note": "配送运力充沛",
            "summary": "近7天上海市杨浦区晴朗，配送运力充沛，无临时置休。",
            "had_rain_pause": False,
            "pause_minutes": 0,
            "affected_window": "",
        },
    }

    scenario_c: Dict[str, Any] = {
        "id": "scenario_c",
        "name": "剧本 C · 整体稳健 · 11-28大雨局部伪下跌",
        "tag": "抗误判测试",
        "summary": "7日整体营收仅微降1.9%属正常波动，品控与投流均健康；仅11-28午市因强降雨运力紧张+置休35分钟造成午市外卖单量短时跌24%（当日大盘-15.4%），切勿盲目打折。",
        "channel_sources": {
            "douyin": {
                "short_name": "抖音",
                "label": "抖音本地生活（原生实时）",
                "native": True,
                "imported": True,
                "enabled": True,
                "revenue": 13260,
                "prev_revenue": 13520,
                "orders": 340,
                "prev_orders": 346,
                "net_profit": 2590,
                "prev_net_profit": 2680,
                "waste_cost": 260,
                "prev_waste_cost": 260,
                "new_customer_orders": 140,
                "prev_new_customer_orders": 142,
                "repeat_rate": 41.2,
                "prev_repeat_rate": 41.5,
                "rating": 4.78,
                "daily_trend": make_trend([1930, 1920, 1950, 1960, 1970, 1610, 1920], [1920, 1910, 1930, 1950, 1940, 1940, 1930]),
                "sub_channels": {
                    "douyin_groupbuy": {"label": "抖音团购 · 堂食/自提", "revenue": 6930, "prev_revenue": 6920, "orders": 177, "prev_orders": 175, "repeat_rate": 42.0, "prev_repeat_rate": 42.1},
                    "douyin_delivery": {"label": "抖音随心团 · 外卖", "revenue": 6330, "prev_revenue": 6600, "orders": 163, "prev_orders": 171, "repeat_rate": 40.4, "prev_repeat_rate": 40.9},
                },
            },
            "meituan": {
                "short_name": "美团",
                "label": "美团外卖（商家自主上传近30天）",
                "native": False,
                "imported": True,
                "enabled": False,
                "default_file_name": "美团商家版_近30天经营明细_1203.csv",
                "imported_file": "美团商家版_近30天经营明细_1203.csv",
                "last_uploaded_at": "12-03 14:20",
                "days_since_upload": 3,
                "revenue": 6040,
                "prev_revenue": 6150,
                "orders": 155,
                "prev_orders": 158,
                "net_profit": 950,
                "prev_net_profit": 980,
                "waste_cost": 105,
                "prev_waste_cost": 110,
                "new_customer_orders": 61,
                "prev_new_customer_orders": 62,
                "repeat_rate": 40.6,
                "prev_repeat_rate": 40.8,
                "rating": 4.79,
                "daily_trend": make_trend([875, 865, 880, 885, 890, 765, 880], [870, 860, 880, 890, 880, 890, 880]),
            },
            "eleme": {
                "short_name": "饿了么",
                "label": "饿了么（商家自主上传近30天）",
                "native": False,
                "imported": True,
                "enabled": False,
                "default_file_name": "饿了么商家后台_近30天账单_1118.csv",
                "imported_file": "饿了么商家后台_近30天账单_1118.csv",
                "last_uploaded_at": "11-18 10:15",
                "days_since_upload": 18,
                "revenue": 2910,
                "prev_revenue": 2960,
                "orders": 75,
                "prev_orders": 76,
                "net_profit": 450,
                "prev_net_profit": 460,
                "waste_cost": 50,
                "prev_waste_cost": 50,
                "new_customer_orders": 30,
                "prev_new_customer_orders": 31,
                "repeat_rate": 40.9,
                "prev_repeat_rate": 41.0,
                "rating": 4.80,
                "daily_trend": make_trend([425, 425, 430, 425, 430, 365, 410], [420, 420, 430, 440, 430, 410, 410]),
            },
            "jd": {
                "short_name": "京东",
                "label": "京东外卖（商家自主上传近30天）",
                "native": False,
                "imported": True,
                "enabled": False,
                "default_file_name": "京东外卖商家版_近30天经营明细_1102.csv",
                "imported_file": "京东外卖商家版_近30天经营明细_1102.csv",
                "last_uploaded_at": "11-02 16:40",
                "days_since_upload": 34,
                "revenue": 2410,
                "prev_revenue": 2450,
                "orders": 62,
                "prev_orders": 63,
                "net_profit": 380,
                "prev_net_profit": 390,
                "waste_cost": 40,
                "prev_waste_cost": 40,
                "new_customer_orders": 25,
                "prev_new_customer_orders": 26,
                "repeat_rate": 40.8,
                "prev_repeat_rate": 41.0,
                "rating": 4.81,
                "daily_trend": make_trend([355, 355, 360, 355, 355, 290, 340], [350, 350, 360, 360, 350, 340, 340]),
            },
        },
        "funnel": {
            "date_range_label": "近7天 vs 上7天",
            "revenue": 13260,
            "prev_revenue": 13520,
            "orders": 340,
            "prev_orders": 346,
            "avg_order_value": 39.0,
            "prev_avg_order_value": 39.0,
            "gross_margin_pct": 62.8,
            "prev_gross_margin_pct": 63.0,
            "platform_fee_rate": 19.5,
            "ingredient_waste_cost": 260,
            "prev_ingredient_waste_cost": 260,
            "net_profit": 2590,
            "prev_net_profit": 2680,
            "impressions": 18400,
            "prev_impressions": 18500,
            "visit_rate": 14.5,
            "prev_visit_rate": 14.6,
            "order_conversion_rate": 21.3,
            "prev_order_conversion_rate": 21.5,
            "new_customer_orders": 140,
            "prev_new_customer_orders": 142,
            "repeat_rate": 41.2,
            "prev_repeat_rate": 41.5,
            "pass_renewal_rate": 51.5,
            "prev_pass_renewal_rate": 52.0,
            "bundle_redemption_rate": 77.8,
            "prev_bundle_redemption_rate": 78.5,
            "daily_trend": [],
            "channels": {},
            "skus": [
                {"name": "招牌牛油果鸡胸轻食碗", "category": "核心爆品", "orders": 235, "prev_orders": 240, "revenue": 9165, "prev_revenue": 9360, "unit_price": 39.0, "margin_pct": 63.0, "avg_rating": 4.82},
                {"name": "轻盈低脂双拼周卡（5次）", "category": "周卡/月卡", "orders": 77, "prev_orders": 78, "revenue": 11473, "prev_revenue": 11622, "unit_price": 149.0, "margin_pct": 62.0, "avg_rating": 4.88},
                {"name": "炙烤三文鱼藜麦碗", "category": "高客单主食", "orders": 141, "prev_orders": 143, "revenue": 6486, "prev_revenue": 6578, "unit_price": 46.0, "margin_pct": 64.2, "avg_rating": 4.85},
                {"name": "鲜橙烟熏鸭胸谷物碗", "category": "招牌冷食", "orders": 80, "prev_orders": 81, "revenue": 2880, "prev_revenue": 2916, "unit_price": 36.0, "margin_pct": 63.0, "avg_rating": 4.8},
                {"name": "黑椒嫩牛能量热碗", "category": "热食主推", "orders": 66, "prev_orders": 65, "revenue": 2772, "prev_revenue": 2730, "unit_price": 42.0, "margin_pct": 60.0, "avg_rating": 4.9},
                {"name": "羽衣甘蓝鲜橙果昔", "category": "加购饮品", "orders": 96, "prev_orders": 98, "revenue": 1728, "prev_revenue": 1764, "unit_price": 18.0, "margin_pct": 72.5, "avg_rating": 4.9},
                {"name": "写字楼工作日月卡（20次）", "category": "周卡/月卡", "orders": 16, "prev_orders": 16, "revenue": 8928, "prev_revenue": 8928, "unit_price": 558.0, "margin_pct": 60.5, "avg_rating": 4.9},
            ],
        },
        "reviews": {
            "rating": 4.78,
            "prev_rating": 4.80,
            "negative_count": 2,
            "prev_negative_count": 2,
            "clusters": [],
            "items": [],
            "all_items": [
                {"id": "REV-701", "platform": "douyin", "date": "11-28 13:20", "channel": "抖音随心团", "sku": "招牌牛油果鸡胸轻食碗", "rating": 2, "sentiment": "negative", "cluster_tag": "雨天骑手送餐延迟", "cluster_sentiment": "delivery", "text": "11-28中午下大雨骑手晚到了25分钟，理解不易，菜品本身挺新鲜的。", "keywords": ["下大雨", "骑手晚到", "新鲜"]},
                {"id": "REV-702", "platform": "douyin", "date": "11-28 12:55", "channel": "抖音随心团", "sku": "炙烤三文鱼藜麦碗", "rating": 2, "sentiment": "negative", "cluster_tag": "雨天骑手送餐延迟", "cluster_sentiment": "delivery", "text": "暴雨天配送慢了点，沙拉和三文鱼口感都还不错。", "keywords": ["暴雨天", "配送慢"]},
                {"id": "REV-703", "platform": "douyin", "date": "11-29 12:30", "channel": "抖音团购/堂食", "sku": "招牌牛油果鸡胸轻食碗", "rating": 5, "sentiment": "positive", "text": "雨停了来堂食依然很稳，牛油果泥现切很新鲜。", "keywords": ["很稳", "新鲜"]},
                {"id": "REV-704", "platform": "douyin", "date": "11-29 18:40", "channel": "抖音随心团", "sku": "黑椒嫩牛能量热碗", "rating": 5, "sentiment": "positive", "text": "雨后降温点热碗太合适了，分量足。", "keywords": ["热碗", "分量足"]},
                {"id": "REV-705", "platform": "meituan", "date": "11-29 12:15", "channel": "美团外卖 · 导入", "sku": "招牌牛油果鸡胸轻食碗", "rating": 5, "sentiment": "positive", "text": "[美团报表导入] 今天配送很快，沙拉脆爽。", "keywords": ["配送快"]},
                {"id": "REV-706", "platform": "eleme", "date": "11-29 13:05", "channel": "饿了么 · 导入", "sku": "炙烤三文鱼藜麦碗", "rating": 5, "sentiment": "positive", "text": "[饿了么账单导入] 品质保持很好。", "keywords": ["品质好"]},
                {"id": "REV-707", "platform": "jd", "date": "11-01 12:50", "channel": "京东外卖 · 导入", "sku": "招牌牛油果鸡胸轻食碗", "rating": 5, "sentiment": "positive", "text": "[京东外卖导入] 写字楼送达准时，菜品新鲜。", "keywords": ["准时", "新鲜"]},
            ],
        },
        "ingredients": _build_base_healthy_ingredients(),
        "marketing": {
            "ad_spend": 2760,
            "prev_ad_spend": 2750,
            "ad_ctr": 4.0,
            "prev_ad_ctr": 3.9,
            "ad_roi": 2.80,
            "prev_ad_roi": 2.72,
            "net_roi": 1.72,
            "prev_net_roi": 1.62,
            "break_even_roi": 1.65,
            "ad_status": "正常投放中",
            "coupon_redemption_rate": 31.8,
            "prev_coupon_redemption_rate": 32.0,
            "kol_orders": 64,
            "prev_kol_orders": 65,
            "festival_note": "投流健康稳定",
            "campaigns": [
                {"name": "杨浦午市白领·三文鱼轻食碗拉新", "channel": "巨量本地推", "daily_budget": 200, "spend_7d": 1350, "ctr": 4.3, "gmv_roi": 2.95, "net_roi": 1.82, "creative_age_days": 6, "status": "投放健康"},
                {"name": "写字楼周卡·老客唤醒复购计划", "channel": "千川短视频", "daily_budget": 120, "spend_7d": 820, "ctr": 3.8, "gmv_roi": 2.65, "net_roi": 1.62, "creative_age_days": 9, "status": "投放健康"},
                {"name": "随心团·五角场晚市减脂热碗计划", "channel": "抖音随心团", "daily_budget": 90, "spend_7d": 590, "ctr": 3.7, "gmv_roi": 2.60, "net_roi": 1.58, "creative_age_days": 5, "status": "投放健康"},
            ],
            "coupons": [
                {"name": "写字楼新人满35减5", "issued": 215, "redeemed": 70, "redemption_rate": 32.6, "threshold": "满35可用"},
                {"name": "周卡老客加购果昔立减4元", "issued": 125, "redeemed": 39, "redemption_rate": 31.2, "threshold": "仅限搭配主食碗"},
            ],
            "kols": [
                {"name": "@创智干饭搭子", "tier": "腰部探店(12万粉)", "fee": 400, "orders": 29, "gmv": 1189, "status": "ROI稳健"},
                {"name": "@杨浦减脂日记", "tier": "本地KOC(3.8万粉)", "fee": 0, "orders": 22, "gmv": 858, "status": "置换合作"},
            ],
        },
        "market_benchmark": _build_market_benchmark("scenario_c"),
        "weather_ops": {
            "city": "上海市杨浦区",
            "temp_c": 14,
            "condition": "强降雨",
            "is_rainy": True,
            "delivery_note": "雨天路滑 · 取餐时效偏慢",
            "summary": "11-28 上海市杨浦区午市 11:30-13:30 局部强降雨，外卖平台运力紧张，店铺为防超单自动开启置休35分钟，导致该时段外卖单量短时下降24%（当日大盘 -15.4%，次日 11-29 已迅速回稳）。",
            "had_rain_pause": True,
            "pause_minutes": 35,
            "affected_window": "11-28 11:30-13:30 午高峰",
        },
    }

    for sc in (scenario_a, scenario_b, scenario_c):
        _recompute_active_channels(sc)

    return {
        "scenario_a": scenario_a,
        "scenario_b": scenario_b,
        "scenario_c": scenario_c,
    }


def _build_default_memories() -> List[Dict[str, Any]]:
    return [
        {
            "id": "MEM-01",
            "category": "经营原则",
            "content": "主理人坚持不打全店低价价格战，面对商圈低价内卷优先采用单品轻量体验碗或定向老客券应对。",
            "source": "过往对话自动提炼",
            "enabled": True,
            "updated_at": "11-26 14:20",
        },
        {
            "id": "MEM-02",
            "category": "货源偏好",
            "content": "低温慢煮鸡胸肉首选「正大冷鲜直供」，哈斯牛油果泥对 24h 氧化发黑极度敏感，需重点监控冷链温控批次。",
            "source": "品控复盘沉淀",
            "enabled": True,
            "updated_at": "11-25 10:15",
        },
        {
            "id": "MEM-03",
            "category": "消耗周期",
            "content": "近 4 周开盒规律：哈斯牛油果泥约每 2.2 天耗尽 1 批，鸡胸肉约每 2.0 天耗尽 1 批，宜提前 12h 触发比价补货。",
            "source": "台账周期模型学习",
            "enabled": True,
            "updated_at": "11-27 09:05",
        },
        {
            "id": "MEM-04",
            "category": "运力经验",
            "content": "杨浦写字楼午高峰（11:30–13:30）遇强降雨极易触发骑手运力紧张与置休，属外部短期波动，切勿盲目打折。",
            "source": "11-18 复盘沉淀",
            "enabled": True,
            "updated_at": "11-19 16:40",
        },
        {
            "id": "MEM-05",
            "category": "口径习惯",
            "content": "日常巡检默认优先查看纯抖音本地生活原生数据，双周或月末复盘时再勾选合并美团、饿了么与京东外卖账单。",
            "source": "主理人设置偏好",
            "enabled": True,
            "updated_at": "11-20 11:30",
        },
    ]


def _build_default_memory_policy() -> Dict[str, bool]:
    return {
        "block_stale_metrics": True,
        "block_fault_write": True,
        "isolate_new_session": True,
    }


def _build_default_chat_history() -> List[Dict[str, Any]]:
    return [
        {
            "id": "HIST-01",
            "title": "招牌牛油果复购预警初查",
            "folder": "品控口碑",
            "pinned": True,
            "topic": "quality",
            "created_at": "11-26 14:15",
            "date_short": "11-26",
            "data_version_label": "11-26 历史快照",
            "metrics_brief": "差评 2 条 · 周卡核销 71.2% · 评分 4.58",
            "tools_used": ["query_business_funnel", "query_reviews_feedback"],
            "user_query": "帮我看下这周周卡核销是不是有点变慢了？",
            "reply_summary": "周卡核销率由 78.5% 小幅回落至 71.2%，评论区开始出现 2 条关于牛油果口感偏涩的苗头反馈，建议加强早班开盒效期巡检，并持续观察 3 天。",
            "is_preset": True,
        },
        {
            "id": "HIST-02",
            "title": "午市新客券与千川净 ROI 复盘",
            "folder": "投流大盘",
            "pinned": False,
            "topic": "marketing",
            "created_at": "11-22 18:40",
            "date_short": "11-22",
            "data_version_label": "11-22 历史快照",
            "metrics_brief": "千川净 ROI 1.68 · CTR 4.1% · 新客 142 单",
            "tools_used": ["query_business_funnel", "query_marketing_and_competitors"],
            "user_query": "这周巨量本地推和新人满35减5券投得划算吗？",
            "reply_summary": "扣除抽佣与原料成本后，本地推三文鱼拉新计划净 ROI 为 1.68（高于保本线 1.0），新人券核销率 32.4% 表现稳健；建议保持当前预算节奏，暂不扩投低客单计划。",
            "is_preset": True,
        },
        {
            "id": "HIST-03",
            "title": "雨天午高峰骑手延迟复核",
            "folder": "履约天气",
            "pinned": False,
            "topic": "weather",
            "created_at": "11-18 15:10",
            "date_short": "11-18",
            "data_version_label": "11-18 历史快照",
            "metrics_brief": "雨天午市大盘 -14% · 未盲目打折 · 次日自然回稳",
            "tools_used": ["query_business_funnel"],
            "user_query": "今天中午外卖少了不少单，要不要发个满减券冲一下？",
            "reply_summary": "监测到杨浦区午市降雨导致运力紧张，同商圈大盘午市普遍下滑 14%，本店评分与复购未受影响。坚持不打折，次日单量自然恢复。",
            "is_preset": True,
        },
    ]


class StoreDatabase:
    """Thread-friendly mutable store state container with Todos, Actions, Scenarios, Faults, Memory, History, and Channel Imports."""

    def __init__(self) -> None:
        self._presets = _build_scenarios()
        self.current_scenario_id: str = "scenario_a"
        self.data: Dict[str, Any] = deepcopy(self._presets[self.current_scenario_id])
        self.faults: Dict[str, Any] = {
            "insufficient_data": False,
            "failed_tools": [],
        }
        self.todos: List[Dict[str, Any]] = []
        self.executed_actions: List[Dict[str, Any]] = []
        self.feedback_logs: List[Dict[str, Any]] = []
        self.memories: List[Dict[str, Any]] = _build_default_memories()
        self.memory_policy: Dict[str, bool] = _build_default_memory_policy()
        self.chat_history: List[Dict[str, Any]] = _build_default_chat_history()
        self.data_version: int = 1

    def list_scenarios(self) -> List[Dict[str, str]]:
        return [
            {
                "id": s["id"],
                "name": s["name"],
                "tag": s["tag"],
                "summary": s["summary"],
            }
            for s in self._presets.values()
        ]

    def switch_scenario(self, scenario_id: str) -> Dict[str, Any]:
        if scenario_id not in self._presets:
            raise ValueError(f"Unknown scenario_id: {scenario_id}")
        self.current_scenario_id = scenario_id
        self.data = deepcopy(self._presets[scenario_id])
        self.faults = {"insufficient_data": False, "failed_tools": []}
        self.executed_actions = []
        self.data_version += 1
        return self.get_snapshot()

    def reset_all(self, scenario_id: str = "scenario_a") -> Dict[str, Any]:
        """Reset scenario, channel imports, faults, executed actions, and pinned Todos back to initial baseline."""
        if scenario_id not in self._presets:
            scenario_id = "scenario_a"
        self.current_scenario_id = scenario_id
        self.data = deepcopy(self._presets[scenario_id])
        self.faults = {"insufficient_data": False, "failed_tools": []}
        self.todos = []
        self.executed_actions = []
        self.feedback_logs = []
        self.memories = _build_default_memories()
        self.memory_policy = _build_default_memory_policy()
        self.chat_history = _build_default_chat_history()
        self.data_version += 1
        return self.get_snapshot()

    def import_external_channel(self, platform: str, file_name: Optional[str] = None) -> Dict[str, Any]:
        """Simulate AI-parsed merchant upload of 30d external platform report and enable merging."""
        sources = self.data.get("channel_sources", {})
        if platform not in ("meituan", "eleme", "jd") or platform not in sources:
            raise ValueError(f"Unsupported external platform: {platform}")
        src = sources[platform]
        src["imported"] = True
        src["enabled"] = True
        src["imported_file"] = str(file_name or "").strip() or src.get("default_file_name", f"{platform}_30d.csv")
        src["last_uploaded_at"] = datetime.now().strftime("%m-%d %H:%M")
        src["days_since_upload"] = 0
        _recompute_active_channels(self.data)
        self.data_version += 1
        return self.get_snapshot()

    def toggle_external_channel(self, platform: str, enabled: bool) -> Dict[str, Any]:
        """Toggle visibility/aggregation of an imported external platform in dashboard & tools."""
        sources = self.data.get("channel_sources", {})
        if platform not in ("meituan", "eleme", "jd") or platform not in sources:
            raise ValueError(f"Unsupported external platform: {platform}")
        src = sources[platform]
        if not src.get("imported"):
            raise ValueError(f"请先上传并解析 {src.get('short_name', platform)} 经营数据")
        src["enabled"] = bool(enabled)
        _recompute_active_channels(self.data)
        self.data_version += 1
        return self.get_snapshot()

    def update_data(self, patch: Dict[str, Any]) -> Dict[str, Any]:
        if "funnel" in patch and isinstance(patch["funnel"], dict):
            for k, v in patch["funnel"].items():
                if k in self.data["funnel"] and isinstance(v, (int, float)):
                    self.data["funnel"][k] = v

        if "reviews" in patch and isinstance(patch["reviews"], dict):
            rev = self.data["reviews"]
            if "rating" in patch["reviews"]:
                rev["rating"] = float(patch["reviews"]["rating"])
            if "negative_count" in patch["reviews"]:
                rev["negative_count"] = int(patch["reviews"]["negative_count"])
                if rev["negative_count"] <= 2:
                    rev["clusters"] = [{"tag": "零星配送反馈", "count": rev["negative_count"], "sentiment": "delivery"}] if rev["negative_count"] > 0 else []
            if "clear_quality_reviews" in patch["reviews"] and patch["reviews"]["clear_quality_reviews"]:
                rev["clusters"] = [{"tag": "偶发配送轻微超时", "count": rev["negative_count"], "sentiment": "delivery"}] if rev["negative_count"] > 0 else []
                clean_item = {
                    "id": "REV-CLEAN-01",
                    "platform": "douyin",
                    "date": "11-29 12:10",
                    "channel": "抖音随心团",
                    "sku": "招牌牛油果鸡胸轻食碗",
                    "rating": 5,
                    "sentiment": "positive",
                    "text": "牛油果很绵密新鲜，鸡胸肉嫩滑不柴，品质稳下来了！",
                    "keywords": ["新鲜", "品质稳"],
                }
                rev["items"] = [clean_item]
                rev["all_items"] = [clean_item]

        if "ingredients" in patch and isinstance(patch["ingredients"], list):
            updated_map = {item["batch_id"]: item for item in patch["ingredients"] if "batch_id" in item}
            for existing in self.data["ingredients"]:
                bid = existing["batch_id"]
                if bid in updated_map:
                    if "remaining_hours" in updated_map[bid]:
                        existing["remaining_hours"] = float(updated_map[bid]["remaining_hours"])
                    if "opened_at" in updated_map[bid]:
                        existing["opened_at"] = str(updated_map[bid]["opened_at"])
                    _recompute_ingredient_status(existing)

        if "marketing" in patch and isinstance(patch["marketing"], dict):
            for k, v in patch["marketing"].items():
                if k in self.data["marketing"]:
                    self.data["marketing"][k] = v

        war_patch = patch.get("market_price_war") or patch.get("competitor_promo")
        if isinstance(war_patch, dict):
            bench = self.data.setdefault("market_benchmark", _build_market_benchmark("scenario_a"))
            active = bool(war_patch.get("promo_active", war_patch.get("price_war_active", False)))
            bench["price_war_active"] = active
            bench["median_bundle_price"] = 32.5 if active else 38.0
            bench["avg_bundle_price"] = 33.4 if active else 38.6
            bench["p25_bundle_price"] = 29.9 if active else 35.0
            bench["low_price_bundle_share_pct"] = 64 if active else 18
            bench["headline_summary"] = (
                "杨浦 500m 轻食大盘主力套餐中位价下探至 ¥32.5（P25 ¥29.9），64% 同类样本推出低价引流套餐，新客价格带分流加剧。"
                if active
                else "杨浦 500m 轻食大盘价格平稳（中位价 ¥38.0 / P25 ¥35.0），暂无低价内卷压力。"
            )
            for row in bench.get("metrics", []):
                if row.get("key") == "bundle_price":
                    row["avg"] = bench["avg_bundle_price"]
                    row["median"] = bench["median_bundle_price"]
                    row["top20"] = bench["p25_bundle_price"]
                    row["status"] = "alert" if active else "healthy"

        if "weather_ops" in patch and isinstance(patch["weather_ops"], dict):
            self.data["weather_ops"].update(patch["weather_ops"])

        if "faults" in patch and isinstance(patch["faults"], dict):
            if "insufficient_data" in patch["faults"]:
                self.faults["insufficient_data"] = bool(patch["faults"]["insufficient_data"])
            if "failed_tools" in patch["faults"] and isinstance(patch["faults"]["failed_tools"], list):
                self.faults["failed_tools"] = list(patch["faults"]["failed_tools"])

        self.data_version += 1
        return self.get_snapshot()

    def add_ingredient_batch(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        batch_id = payload.get("batch_id") or f"BATCH-NEW-{len(self.data['ingredients']) + 1:02d}"
        shelf_life = int(payload.get("shelf_life_hours", 24))
        remaining = float(payload.get("remaining_hours", shelf_life))
        item = {
            "batch_id": batch_id,
            "name": str(payload.get("name", "新开盒食材")).strip() or "新开盒食材",
            "supplier": str(payload.get("supplier", "绿源冷链农批")).strip() or "未登记供应商",
            "storage_zone": str(payload.get("storage_zone", "冷藏 2-4℃")).strip() or "冷藏区",
            "opened_by": str(payload.get("opened_by", "店长手工登记")).strip() or "店长手工登记",
            "opened_at": str(payload.get("opened_at", "刚刚新开盒")),
            "shelf_life_hours": shelf_life,
            "remaining_hours": remaining,
            "estimated_waste_cost": 0,
            "status": "normal",
            "linked_skus": payload.get("linked_skus") or ["招牌轻食碗"],
        }
        _recompute_ingredient_status(item)
        self.data["ingredients"].insert(0, item)
        self.data_version += 1
        return self.get_snapshot()

    def replace_batch_fresh(self, batch_id: str) -> Dict[str, Any]:
        for item in self.data["ingredients"]:
            if item["batch_id"] == batch_id:
                item["opened_at"] = "刚刚 · 已更换新批次"
                item["remaining_hours"] = float(item["shelf_life_hours"])
                item["estimated_waste_cost"] = 0
                item.pop("restock_order", None)
                _recompute_ingredient_status(item)
                break
        self.data_version += 1
        return self.get_snapshot()

    def reorder_ingredient_batch(
        self,
        batch_id: str,
        supplier_name: str,
        boxes: int = 2,
        unit_price: float = 128.0,
        eta: str = "明早 06:30 冷链直达",
        is_sponsored: bool = False,
    ) -> Dict[str, Any]:
        """Mark ingredient batch depleted and record a smart-procurement restock order."""
        qty = max(1, min(20, int(boxes or 1)))
        price = round(float(unit_price or 128.0), 1)
        total = round(qty * price, 1)
        target_name = batch_id
        for item in self.data["ingredients"]:
            if item["batch_id"] == batch_id:
                target_name = item["name"]
                item["restock_order"] = {
                    "supplier": str(supplier_name or item.get("supplier") or "优选冷链直供"),
                    "boxes": qty,
                    "unit_price": price,
                    "total_cost": total,
                    "eta": str(eta or "明早 06:30 冷链直达"),
                    "is_sponsored": bool(is_sponsored),
                    "ordered_at": datetime.now().strftime("%H:%M:%S"),
                }
                break
        self.executed_actions.append(
            {
                "id": f"RESTOCK-{batch_id}-{int(datetime.now().timestamp()) % 10000}",
                "action_type": "smart_restock_order",
                "title": f"智能采买补货：{target_name} × {qty}箱（{supplier_name} · ¥{total}）",
                "executed_at": datetime.now().strftime("%H:%M:%S"),
            }
        )
        self.data_version += 1
        return self.get_snapshot()

    def add_todo(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        title = str(payload.get("title", "")).strip() or "门店经营异常追踪"
        for existing in self.todos:
            if existing["title"] == title:
                return self.get_snapshot()
        todo_id = f"TODO-{len(self.todos) + 1:02d}-{int(datetime.now().timestamp()) % 10000}"
        f = self.data["funnel"]
        r = self.data["reviews"]
        m = self.data["marketing"]
        baseline_metrics = payload.get("baseline_metrics") or {
            "negative_count": r["negative_count"],
            "rating": r["rating"],
            "pass_renewal_rate": f["pass_renewal_rate"],
            "ad_ctr": m["ad_ctr"],
            "ad_roi": m["ad_roi"],
            "net_roi": m.get("net_roi", 1.5),
            "new_customer_orders": f["new_customer_orders"],
            "revenue": f["revenue"],
            "net_profit": f.get("net_profit", 0),
        }
        todo = {
            "id": todo_id,
            "title": title,
            "summary": str(payload.get("summary", "")).strip(),
            "target_widget": str(payload.get("target_widget", "reviews")),
            "target_sku": str(payload.get("target_sku", "")),
            "baseline_label": str(payload.get("baseline_label", "")),
            "metric_key": str(payload.get("metric_key", "reviews")),
            "baseline_metrics": baseline_metrics,
            "review_horizon_days": int(payload.get("review_horizon_days", 3)),
            "created_at": datetime.now().strftime("%m-%d %H:%M"),
        }
        self.todos.insert(0, todo)
        self.data_version += 1
        return self.get_snapshot()

    def resolve_todo(self, todo_id: str) -> Dict[str, Any]:
        self.todos = [t for t in self.todos if t["id"] != todo_id]
        self.data_version += 1
        return self.get_snapshot()

    def execute_action(self, action_id: str, action_type: str, title: str) -> Dict[str, Any]:
        if action_type == "replace_expired_batches":
            for item in self.data["ingredients"]:
                if item["status"] in ("expired", "expiring"):
                    item["opened_at"] = "刚刚 · 已按 AI 建议更换新批次"
                    item["remaining_hours"] = float(item["shelf_life_hours"])
                    item["estimated_waste_cost"] = 0
                    _recompute_ingredient_status(item)
            self.data["funnel"]["ingredient_waste_cost"] = min(
                self.data["funnel"].get("ingredient_waste_cost", 420), 420
            )
        elif action_type == "pause_low_roi_ads":
            self.data["marketing"]["ad_status"] = "已暂停低效旧计划（新素材测试待起量）"
            self.data["marketing"]["festival_note"] = "已批准暂停连续投放21天的低效旧计划，等待新素材替换"
        elif action_type == "send_apology_coupon":
            self.data["marketing"]["festival_note"] = "已生成 8元老客致歉券草稿（满35可用·单人限1张·预算封顶¥336）"
        elif action_type == "create_hook_bundle":
            self.data["marketing"]["festival_note"] = "已配置 ¥32.9 新客体验碗+半蛋（对标商圈 ¥32.5 中位线·单均毛利约 ¥12.4）"
        if not any(a["id"] == action_id for a in self.executed_actions):
            self.executed_actions.append(
                {
                    "id": action_id,
                    "action_type": action_type,
                    "title": title,
                    "executed_at": datetime.now().strftime("%H:%M:%S"),
                }
            )
        self.data_version += 1
        return self.get_snapshot()

    def record_feedback(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Record either a per-response thumbs vote or a product UX survey submission."""
        entry = {
            "id": f"FB-{len(self.feedback_logs) + 1:03d}-{int(datetime.now().timestamp()) % 10000}",
            "kind": str(payload.get("kind", "survey")),
            "payload": deepcopy(payload),
            "created_at": datetime.now().strftime("%H:%M:%S"),
        }
        self.feedback_logs.insert(0, entry)
        self.feedback_logs = self.feedback_logs[:40]
        return {"ok": True, "entry": entry, "total_count": len(self.feedback_logs)}

    def add_memory(self, category: str, content: str, source: str = "主理人手动添加") -> Dict[str, Any]:
        clean_content = str(content or "").strip()
        if clean_content:
            mem = {
                "id": f"MEM-{len(self.memories) + 1:02d}-{int(datetime.now().timestamp()) % 1000}",
                "category": str(category or "经营原则").strip() or "经营原则",
                "content": clean_content,
                "source": str(source or "主理人手动添加"),
                "enabled": True,
                "updated_at": datetime.now().strftime("%m-%d %H:%M"),
            }
            self.memories.insert(0, mem)
        return self.get_snapshot()

    def toggle_memory(self, mem_id: str, enabled: bool) -> Dict[str, Any]:
        for m in self.memories:
            if m["id"] == mem_id:
                m["enabled"] = bool(enabled)
                break
        return self.get_snapshot()

    def delete_memory(self, mem_id: str) -> Dict[str, Any]:
        self.memories = [m for m in self.memories if m["id"] != mem_id]
        return self.get_snapshot()

    def update_memory_policy(self, key: str, value: bool) -> Dict[str, Any]:
        if key in self.memory_policy:
            self.memory_policy[key] = bool(value)
        return self.get_snapshot()

    def append_chat_history(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        user_q = str(payload.get("user_query", "") or "").strip()
        reply_s = str(payload.get("reply_summary", "") or "").strip()
        if user_q and reply_s:
            title = str(payload.get("title", "") or user_q[:18]).strip()
            folder = str(payload.get("folder", "") or "品控口碑").strip()
            topic = str(payload.get("topic", "") or "quality").strip()
            entry = {
                "id": f"HIST-LIVE-{int(datetime.now().timestamp()) % 100000}",
                "title": title,
                "folder": folder,
                "pinned": False,
                "topic": topic,
                "created_at": datetime.now().strftime("%m-%d %H:%M"),
                "date_short": "刚刚",
                "data_version_label": f"实时诊断快照 (v{self.data_version})",
                "metrics_brief": str(payload.get("metrics_brief", "") or "实时门店最新口径"),
                "tools_used": list(payload.get("tools_used") or []),
                "user_query": user_q,
                "reply_summary": reply_s[:360],
                "is_preset": False,
            }
            self.chat_history.insert(0, entry)
            self.chat_history = self.chat_history[:12]
        return self.get_snapshot()

    def toggle_history_pin(self, hist_id: str) -> Dict[str, Any]:
        for h in self.chat_history:
            if h["id"] == hist_id:
                h["pinned"] = not bool(h.get("pinned", False))
                break
        return self.get_snapshot()

    def move_history_folder(self, hist_id: str, folder: str) -> Dict[str, Any]:
        valid = ("品控口碑", "投流大盘", "履约天气")
        target = folder if folder in valid else "品控口碑"
        for h in self.chat_history:
            if h["id"] == hist_id:
                h["folder"] = target
                break
        return self.get_snapshot()

    def save_review_reply(self, review_id: str, reply_text: str, reply_source: str = "人工回复") -> Dict[str, Any]:
        """Persist a merchant's confirmed reply onto the target review across all_items and active items."""
        clean = str(reply_text or "").strip()
        if not clean:
            raise ValueError("回复内容不能为空")
        ts = datetime.now().strftime("%m-%d %H:%M")
        rev_data = self.data.get("reviews", {})
        matched_customer = review_id
        for bucket in ("all_items", "items"):
            for item in rev_data.get(bucket) or []:
                if item.get("id") == review_id:
                    item["merchant_reply"] = clean
                    item["replied_at"] = ts
                    item["reply_source"] = str(reply_source or "人工回复")
                    matched_customer = item.get("customer_name") or review_id
        self.executed_actions.append(
            {
                "id": f"REPLY-{review_id}-{int(datetime.now().timestamp()) % 10000}",
                "action_type": "merchant_review_reply",
                "title": f"回复顾客评价：{matched_customer}（{reply_source}）",
                "executed_at": datetime.now().strftime("%H:%M:%S"),
            }
        )
        self.data_version += 1
        return self.get_snapshot()

    def export_state_dict(self) -> Dict[str, Any]:
        return {
            "scenario_id": self.current_scenario_id,
            "data_version": self.data_version,
            "faults": deepcopy(self.faults),
            "todos": deepcopy(self.todos),
            "executed_actions": deepcopy(self.executed_actions),
            "feedback_logs": deepcopy(self.feedback_logs),
            "memories": deepcopy(self.memories),
            "memory_policy": deepcopy(self.memory_policy),
            "chat_history": deepcopy(self.chat_history),
            "data": deepcopy(self.data),
        }

    @classmethod
    def from_state_dict(cls, state_dict: Optional[Dict[str, Any]]) -> "StoreDatabase":
        inst = cls()
        if not isinstance(state_dict, dict):
            return inst
        data = state_dict.get("data")
        if (
            isinstance(data, dict)
            and isinstance(data.get("funnel"), dict)
            and isinstance(data.get("ingredients"), list)
            and isinstance(data.get("channel_sources"), dict)
            and isinstance(data.get("market_benchmark"), dict)
        ):
            sid = str(state_dict.get("scenario_id") or "scenario_a")
            inst.current_scenario_id = sid if sid in inst._presets else "scenario_a"
            inst.data_version = int(state_dict.get("data_version") or 1)
            faults = state_dict.get("faults")
            if isinstance(faults, dict):
                inst.faults = {
                    "insufficient_data": bool(faults.get("insufficient_data", False)),
                    "failed_tools": list(faults.get("failed_tools") or []),
                }
            todos = state_dict.get("todos")
            if isinstance(todos, list):
                inst.todos = deepcopy(todos)
            executed = state_dict.get("executed_actions")
            if isinstance(executed, list):
                inst.executed_actions = deepcopy(executed)
            fb_logs = state_dict.get("feedback_logs")
            if isinstance(fb_logs, list):
                inst.feedback_logs = deepcopy(fb_logs)
            mems = state_dict.get("memories")
            if isinstance(mems, list):
                inst.memories = deepcopy(mems)
            mpol = state_dict.get("memory_policy")
            if isinstance(mpol, dict):
                inst.memory_policy.update({k: bool(v) for k, v in mpol.items() if k in inst.memory_policy})
            chist = state_dict.get("chat_history")
            if isinstance(chist, list):
                inst.chat_history = deepcopy(chist)
            inst.data = deepcopy(data)
        return inst

    def get_snapshot(self) -> Dict[str, Any]:
        return {
            "store": STORE_META,
            "scenario_id": self.current_scenario_id,
            "scenarios": self.list_scenarios(),
            "data_version": self.data_version,
            "faults": deepcopy(self.faults),
            "todos": deepcopy(self.todos),
            "executed_actions": deepcopy(self.executed_actions),
            "memories": deepcopy(self.memories),
            "memory_policy": deepcopy(self.memory_policy),
            "chat_history": deepcopy(self.chat_history),
            "data": deepcopy(self.data),
        }
