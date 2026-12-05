"""Mutable in-memory store database and 3 preset scenarios for 青禾轻食 FreshBowl."""

from copy import deepcopy
from datetime import datetime
from typing import Any, Dict, List, Optional


STORE_META: Dict[str, Any] = {
    "store_id": "FB-BJ-001",
    "store_name": "青禾轻食 FreshBowl",
    "branch_name": "国贸写字楼店",
    "category": "现制轻食沙拉 / 健康餐",
    "business_hours": "09:30 - 21:00",
    "main_channels": ["外卖（美团/饿了么）", "写字楼堂食/自提"],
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


def _build_scenarios() -> Dict[str, Dict[str, Any]]:
    base_ingredients_healthy: List[Dict[str, Any]] = [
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

    scenario_a: Dict[str, Any] = {
        "id": "scenario_a",
        "name": "剧本 A · 品控拖累老客复购",
        "tag": "品控溯源",
        "summary": "7日营收跌18.6%，投流平稳但老客复购与周卡续费暴跌，差评集中指向牛油果发黑与鸡胸发柴，品控台账存在超时与临期批次。",
        "funnel": {
            "date_range_label": "近7天 vs 上7天",
            "revenue": 18420,
            "prev_revenue": 22630,
            "orders": 485,
            "prev_orders": 580,
            "avg_order_value": 38.0,
            "prev_avg_order_value": 39.0,
            "gross_margin_pct": 58.2,
            "prev_gross_margin_pct": 63.0,
            "platform_fee_rate": 19.5,
            "ingredient_waste_cost": 1180,
            "prev_ingredient_waste_cost": 420,
            "net_profit": 1960,
            "prev_net_profit": 4120,
            "impressions": 18200,
            "prev_impressions": 18500,
            "visit_rate": 14.2,
            "prev_visit_rate": 14.6,
            "order_conversion_rate": 18.8,
            "prev_order_conversion_rate": 21.5,
            "new_customer_orders": 228,
            "prev_new_customer_orders": 235,
            "repeat_rate": 26.8,
            "prev_repeat_rate": 41.2,
            "pass_renewal_rate": 27.5,
            "prev_pass_renewal_rate": 52.0,
            "bundle_redemption_rate": 64.0,
            "prev_bundle_redemption_rate": 78.5,
            "daily_trend": [
                {"day": "11-23", "revenue": 3180, "prev": 3210},
                {"day": "11-24", "revenue": 3050, "prev": 3190},
                {"day": "11-25", "revenue": 2890, "prev": 3240},
                {"day": "11-26", "revenue": 2640, "prev": 3280},
                {"day": "11-27", "revenue": 2380, "prev": 3250},
                {"day": "11-28", "revenue": 2190, "prev": 3240},
                {"day": "11-29", "revenue": 2090, "prev": 3220},
            ],
            "channels": {
                "delivery": {
                    "label": "外卖（美团/饿了么）",
                    "revenue": 12460,
                    "prev_revenue": 15710,
                    "orders": 328,
                    "prev_orders": 405,
                    "repeat_rate": 24.5,
                    "prev_repeat_rate": 40.8,
                },
                "dine_in": {
                    "label": "堂食 / 自提",
                    "revenue": 5960,
                    "prev_revenue": 6920,
                    "orders": 157,
                    "prev_orders": 175,
                    "repeat_rate": 31.6,
                    "prev_repeat_rate": 42.1,
                },
            },
            "skus": [
                {
                    "name": "招牌牛油果鸡胸轻食碗",
                    "category": "核心爆品",
                    "orders": 165,
                    "prev_orders": 240,
                    "revenue": 6435,
                    "prev_revenue": 9360,
                    "unit_price": 39.0,
                    "margin_pct": 58.4,
                    "avg_rating": 4.1,
                },
                {
                    "name": "轻盈低脂双拼周卡（5次）",
                    "category": "周卡/月卡",
                    "orders": 42,
                    "prev_orders": 78,
                    "revenue": 6258,
                    "prev_revenue": 11622,
                    "unit_price": 149.0,
                    "margin_pct": 61.5,
                    "avg_rating": 4.2,
                },
                {
                    "name": "炙烤三文鱼藜麦碗",
                    "category": "高客单主食",
                    "orders": 138,
                    "prev_orders": 143,
                    "revenue": 6348,
                    "prev_revenue": 6578,
                    "unit_price": 46.0,
                    "margin_pct": 64.2,
                    "avg_rating": 4.9,
                },
                {
                    "name": "鲜橙烟熏鸭胸谷物碗",
                    "category": "招牌冷食",
                    "orders": 76,
                    "prev_orders": 81,
                    "revenue": 2736,
                    "prev_revenue": 2916,
                    "unit_price": 36.0,
                    "margin_pct": 63.0,
                    "avg_rating": 4.8,
                },
                {
                    "name": "黑椒嫩牛能量热碗",
                    "category": "热食主推",
                    "orders": 64,
                    "prev_orders": 66,
                    "revenue": 2688,
                    "prev_revenue": 2772,
                    "unit_price": 42.0,
                    "margin_pct": 59.8,
                    "avg_rating": 4.85,
                },
                {
                    "name": "羽衣甘蓝鲜橙果昔",
                    "category": "加购饮品",
                    "orders": 92,
                    "prev_orders": 98,
                    "revenue": 1656,
                    "prev_revenue": 1764,
                    "unit_price": 18.0,
                    "margin_pct": 72.5,
                    "avg_rating": 4.9,
                },
                {
                    "name": "写字楼工作日月卡（20次）",
                    "category": "周卡/月卡",
                    "orders": 14,
                    "prev_orders": 16,
                    "revenue": 7812,
                    "prev_revenue": 8928,
                    "unit_price": 558.0,
                    "margin_pct": 60.2,
                    "avg_rating": 4.7,
                },
            ],
        },
        "reviews": {
            "rating": 4.3,
            "prev_rating": 4.8,
            "negative_count": 9,
            "prev_negative_count": 2,
            "clusters": [
                {"tag": "牛油果发黑发苦", "count": 5, "sentiment": "quality"},
                {"tag": "鸡胸肉干柴有异味", "count": 3, "sentiment": "quality"},
                {"tag": "酱料分量略少", "count": 1, "sentiment": "portion"},
            ],
            "items": [
                {
                    "id": "REV-901",
                    "date": "11-29 12:40",
                    "channel": "外卖",
                    "sku": "招牌牛油果鸡胸轻食碗",
                    "rating": 1,
                    "sentiment": "negative",
                    "linked_batch_id": "BATCH-AVO-1127",
                    "text": "连续点了两周周卡，今天中午这碗牛油果泥明显发黑发苦，鸡胸肉也干巴巴的，失望不续卡了。",
                    "keywords": ["牛油果发黑", "鸡胸肉干", "不续卡"],
                },
                {
                    "id": "REV-902",
                    "date": "11-28 19:15",
                    "channel": "外卖",
                    "sku": "招牌牛油果鸡胸轻食碗",
                    "rating": 2,
                    "sentiment": "negative",
                    "linked_batch_id": "BATCH-CHK-1128",
                    "text": "鸡胸肉边缘发硬还有点酸味，怀疑不是今天新开的批次，以前味道挺稳的啊。",
                    "keywords": ["鸡胸肉", "酸味", "批次"],
                },
                {
                    "id": "REV-903",
                    "date": "11-28 13:05",
                    "channel": "堂食",
                    "sku": "轻盈低脂双拼周卡（5次）",
                    "rating": 2,
                    "sentiment": "negative",
                    "linked_batch_id": "BATCH-AVO-1127",
                    "text": "周卡第三次核销，牛油果吃起来有氧化味，体验比上周差很多。",
                    "keywords": ["周卡", "牛油果", "氧化味"],
                },
                {
                    "id": "REV-904",
                    "date": "11-27 18:22",
                    "channel": "外卖",
                    "sku": "招牌牛油果鸡胸轻食碗",
                    "rating": 1,
                    "sentiment": "negative",
                    "linked_batch_id": "BATCH-AVO-1127",
                    "text": "牛油果泥颜色暗沉，吃了一半扔了，客服也没主动联系处理。",
                    "keywords": ["牛油果", "颜色暗沉"],
                },
                {
                    "id": "REV-905",
                    "date": "11-27 12:18",
                    "channel": "外卖",
                    "sku": "招牌牛油果鸡胸轻食碗",
                    "rating": 2,
                    "sentiment": "negative",
                    "linked_batch_id": "BATCH-CHK-1128",
                    "text": "鸡胸肉柴得咬不动，油醋汁也比之前少了一半。",
                    "keywords": ["鸡胸肉柴", "酱料少"],
                },
                {
                    "id": "REV-906",
                    "date": "11-29 12:10",
                    "channel": "外卖",
                    "sku": "炙烤三文鱼藜麦碗",
                    "rating": 5,
                    "sentiment": "positive",
                    "text": "三文鱼煎得外焦里嫩，藜麦饱腹感强，午休必点。",
                    "keywords": ["三文鱼", "新鲜"],
                },
                {
                    "id": "REV-907",
                    "date": "11-28 18:45",
                    "channel": "堂食",
                    "sku": "鲜橙烟熏鸭胸谷物碗",
                    "rating": 5,
                    "sentiment": "positive",
                    "text": "鲜橙切片很甜水份足，搭配烟熏鸭胸一点都不腻。",
                    "keywords": ["鲜橙", "甜度好"],
                },
                {
                    "id": "REV-908",
                    "date": "11-28 12:05",
                    "channel": "堂食",
                    "sku": "黑椒嫩牛能量热碗",
                    "rating": 5,
                    "sentiment": "positive",
                    "text": "冬天点热碗很舒服，水波蛋火候刚好。",
                    "keywords": ["热碗", "水波蛋"],
                },
            ],
        },
        "ingredients": [
            {
                "batch_id": "BATCH-AVO-1127",
                "name": "哈斯牛油果泥",
                "supplier": "绿源冷链农批",
                "storage_zone": "冷藏 2-4℃",
                "opened_by": "前日早班 · 李师傅",
                "opened_at": "11-27 07:30",
                "shelf_life_hours": 24,
                "remaining_hours": -4,
                "estimated_waste_cost": 740,
                "status": "expired",
                "linked_skus": ["招牌牛油果鸡胸轻食碗"],
            },
            {
                "batch_id": "BATCH-CHK-1128",
                "name": "低温慢煮鸡胸肉",
                "supplier": "正大冷鲜直供",
                "storage_zone": "冷藏 0-4℃",
                "opened_by": "昨日早班 · 李师傅",
                "opened_at": "11-28 08:00",
                "shelf_life_hours": 36,
                "remaining_hours": 2,
                "estimated_waste_cost": 440,
                "status": "expiring",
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
        ],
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
                {"name": "国贸午市白领·三文鱼轻食碗拉新", "channel": "巨量本地推", "daily_budget": 200, "spend_7d": 1360, "ctr": 4.1, "gmv_roi": 2.85, "net_roi": 1.68, "creative_age_days": 8, "status": "投放健康"},
                {"name": "写字楼周卡·老客唤醒复购计划", "channel": "千川短视频", "daily_budget": 120, "spend_7d": 840, "ctr": 3.5, "gmv_roi": 2.48, "net_roi": 1.42, "creative_age_days": 11, "status": "正常投放"},
                {"name": "CBD 晚市减脂热碗定向计划", "channel": "美团推广通", "daily_budget": 90, "spend_7d": 600, "ctr": 3.6, "gmv_roi": 2.42, "net_roi": 1.38, "creative_age_days": 6, "status": "正常投放"},
            ],
            "coupons": [
                {"name": "写字楼新人满35减5", "issued": 210, "redeemed": 68, "redemption_rate": 32.4, "threshold": "满35可用"},
                {"name": "周卡老客加购果昔立减4元", "issued": 120, "redeemed": 37, "redemption_rate": 30.8, "threshold": "仅限搭配主食碗"},
                {"name": "午市双人拼单满70减10", "issued": 95, "redeemed": 28, "redemption_rate": 29.5, "threshold": "11:00-13:30可用"},
            ],
            "kols": [
                {"name": "@CBD干饭搭子", "tier": "腰部探店(12万粉)", "fee": 400, "orders": 28, "gmv": 1148, "status": "ROI稳健"},
                {"name": "@国贸减脂日记", "tier": "本地KOC(3.8万粉)", "fee": 0, "orders": 21, "gmv": 819, "status": "置换合作"},
                {"name": "@朝阳打工人食堂", "tier": "本地KOC(4.5万粉)", "fee": 200, "orders": 13, "gmv": 520, "status": "平稳"},
            ],
        },
        "competitors": [
            {
                "name": "轻氧沙拉（国贸店）",
                "distance_m": 280,
                "hero_bundle": "经典鸡胸轻食碗",
                "price": 39.0,
                "rating": 4.7,
                "monthly_sales": 1420,
                "promo_active": False,
                "promo_detail": "常规满35减3，无新上线低价套餐",
                "kol_activity": "近7天无明显新增探店投放",
            },
            {
                "name": "绿洲轻食坊",
                "distance_m": 450,
                "hero_bundle": "能量谷物沙拉碗",
                "price": 42.0,
                "rating": 4.8,
                "monthly_sales": 980,
                "promo_active": False,
                "promo_detail": "正常日常价销售",
                "kol_activity": "无新增达人合作",
            },
            {
                "name": "元气碗 PokeBowl",
                "distance_m": 520,
                "hero_bundle": "低脂波奇饭",
                "price": 36.0,
                "rating": 4.6,
                "monthly_sales": 1150,
                "promo_active": False,
                "promo_detail": "常规午市立减2元",
                "kol_activity": "平稳",
            },
            {
                "name": "植愈实验室轻食",
                "distance_m": 610,
                "hero_bundle": "低温烤鸡荞麦碗",
                "price": 41.0,
                "rating": 4.7,
                "monthly_sales": 860,
                "promo_active": False,
                "promo_detail": "正常日常价销售",
                "kol_activity": "偶发小红书图文种草",
            },
        ],
        "weather_ops": {
            "summary": "近7天晴到多云，午晚高峰运力稳定，无临时置休记录。",
            "had_rain_pause": False,
            "pause_minutes": 0,
            "affected_window": "",
        },
    }

    scenario_b: Dict[str, Any] = {
        "id": "scenario_b",
        "name": "剧本 B · 投流素材老化 + 竞品低价分流",
        "tag": "流量竞品",
        "summary": "食材新鲜、老客复购稳健（40.5%），但千川CTR腰斩至2.1%、净ROI跌至0.71（已亏本），叠加280米内竞品上线¥29.9减脂双拼套餐，导致新客单量骤降39.6%。",
        "funnel": {
            "date_range_label": "近7天 vs 上7天",
            "revenue": 19150,
            "prev_revenue": 22630,
            "orders": 498,
            "prev_orders": 580,
            "avg_order_value": 38.5,
            "prev_avg_order_value": 39.0,
            "gross_margin_pct": 62.5,
            "prev_gross_margin_pct": 63.0,
            "platform_fee_rate": 19.5,
            "ingredient_waste_cost": 410,
            "prev_ingredient_waste_cost": 420,
            "net_profit": 1840,
            "prev_net_profit": 4120,
            "impressions": 14100,
            "prev_impressions": 18500,
            "visit_rate": 9.2,
            "prev_visit_rate": 14.5,
            "order_conversion_rate": 20.8,
            "prev_order_conversion_rate": 21.5,
            "new_customer_orders": 142,
            "prev_new_customer_orders": 235,
            "repeat_rate": 40.5,
            "prev_repeat_rate": 41.2,
            "pass_renewal_rate": 50.8,
            "prev_pass_renewal_rate": 52.0,
            "bundle_redemption_rate": 76.2,
            "prev_bundle_redemption_rate": 78.5,
            "daily_trend": [
                {"day": "11-23", "revenue": 3150, "prev": 3210},
                {"day": "11-24", "revenue": 2980, "prev": 3190},
                {"day": "11-25", "revenue": 2840, "prev": 3240},
                {"day": "11-26", "revenue": 2690, "prev": 3280},
                {"day": "11-27", "revenue": 2580, "prev": 3250},
                {"day": "11-28", "revenue": 2480, "prev": 3240},
                {"day": "11-29", "revenue": 2430, "prev": 3220},
            ],
            "channels": {
                "delivery": {
                    "label": "外卖（美团/饿了么）",
                    "revenue": 12720,
                    "prev_revenue": 15710,
                    "orders": 330,
                    "prev_orders": 405,
                    "repeat_rate": 39.8,
                    "prev_repeat_rate": 40.8,
                },
                "dine_in": {
                    "label": "堂食 / 自提",
                    "revenue": 6430,
                    "prev_revenue": 6920,
                    "orders": 168,
                    "prev_orders": 175,
                    "repeat_rate": 41.8,
                    "prev_repeat_rate": 42.1,
                },
            },
            "skus": [
                {
                    "name": "招牌牛油果鸡胸轻食碗",
                    "category": "核心爆品",
                    "orders": 188,
                    "prev_orders": 240,
                    "revenue": 7332,
                    "prev_revenue": 9360,
                    "unit_price": 39.0,
                    "margin_pct": 62.5,
                    "avg_rating": 4.85,
                },
                {
                    "name": "轻盈低脂双拼周卡（5次）",
                    "category": "周卡/月卡",
                    "orders": 74,
                    "prev_orders": 78,
                    "revenue": 11026,
                    "prev_revenue": 11622,
                    "unit_price": 149.0,
                    "margin_pct": 62.0,
                    "avg_rating": 4.9,
                },
                {
                    "name": "炙烤三文鱼藜麦碗",
                    "category": "高客单主食",
                    "orders": 120,
                    "prev_orders": 143,
                    "revenue": 5520,
                    "prev_revenue": 6578,
                    "unit_price": 46.0,
                    "margin_pct": 64.2,
                    "avg_rating": 4.85,
                },
                {
                    "name": "鲜橙烟熏鸭胸谷物碗",
                    "category": "招牌冷食",
                    "orders": 72,
                    "prev_orders": 80,
                    "revenue": 2592,
                    "prev_revenue": 2880,
                    "unit_price": 36.0,
                    "margin_pct": 63.0,
                    "avg_rating": 4.85,
                },
                {
                    "name": "黑椒嫩牛能量热碗",
                    "category": "热食主推",
                    "orders": 61,
                    "prev_orders": 65,
                    "revenue": 2562,
                    "prev_revenue": 2730,
                    "unit_price": 42.0,
                    "margin_pct": 60.0,
                    "avg_rating": 4.9,
                },
                {
                    "name": "羽衣甘蓝鲜橙果昔",
                    "category": "加购饮品",
                    "orders": 84,
                    "prev_orders": 94,
                    "revenue": 1512,
                    "prev_revenue": 1692,
                    "unit_price": 18.0,
                    "margin_pct": 72.5,
                    "avg_rating": 4.9,
                },
                {
                    "name": "写字楼工作日月卡（20次）",
                    "category": "周卡/月卡",
                    "orders": 15,
                    "prev_orders": 16,
                    "revenue": 8370,
                    "prev_revenue": 8928,
                    "unit_price": 558.0,
                    "margin_pct": 60.5,
                    "avg_rating": 4.9,
                },
            ],
        },
        "reviews": {
            "rating": 4.85,
            "prev_rating": 4.82,
            "negative_count": 1,
            "prev_negative_count": 2,
            "clusters": [
                {"tag": "配送包装轻微洒漏", "count": 1, "sentiment": "delivery"},
            ],
            "items": [
                {
                    "id": "REV-801",
                    "date": "11-28 12:50",
                    "channel": "外卖",
                    "sku": "炙烤三文鱼藜麦碗",
                    "rating": 3,
                    "sentiment": "negative",
                    "text": "食材依然很新鲜，就是袋子拎的时候汁水稍微撒了一点，其他都很满意。",
                    "keywords": ["新鲜", "洒漏"],
                },
                {
                    "id": "REV-802",
                    "date": "11-29 12:25",
                    "channel": "堂食",
                    "sku": "招牌牛油果鸡胸轻食碗",
                    "rating": 5,
                    "sentiment": "positive",
                    "text": "牛油果很细腻，鸡胸也嫩，写字楼午饭一直在他家复购。",
                    "keywords": ["细腻", "复购"],
                },
                {
                    "id": "REV-803",
                    "date": "11-29 18:10",
                    "channel": "外卖",
                    "sku": "鲜橙烟熏鸭胸谷物碗",
                    "rating": 5,
                    "sentiment": "positive",
                    "text": "橙肉新鲜水润，就是最近刷到隔壁新套餐便宜好多，希望老板多出点加料组合。",
                    "keywords": ["新鲜", "组合建议"],
                },
                {
                    "id": "REV-804",
                    "date": "11-27 13:15",
                    "channel": "堂食",
                    "sku": "轻盈低脂双拼周卡（5次）",
                    "rating": 5,
                    "sentiment": "positive",
                    "text": "周卡每周稳稳续，出品一直在线。",
                    "keywords": ["周卡", "稳定"],
                },
            ],
        },
        "ingredients": deepcopy(base_ingredients_healthy),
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
                {"name": "外卖高毛利三文鱼复购计划", "channel": "美团推广通", "daily_budget": 70, "spend_7d": 450, "ctr": 3.4, "gmv_roi": 2.35, "net_roi": 1.41, "creative_age_days": 7, "status": "正常投放"},
            ],
            "coupons": [
                {"name": "新客首单满38减5", "issued": 240, "redeemed": 38, "redemption_rate": 15.8, "threshold": "被竞品¥29.9分流"},
                {"name": "周卡老客加购果昔立减4元", "issued": 110, "redeemed": 32, "redemption_rate": 29.1, "threshold": "仅限老客"},
                {"name": "午市双人拼单满70减10", "issued": 80, "redeemed": 10, "redemption_rate": 12.5, "threshold": "11:00-13:30可用"},
            ],
            "kols": [
                {"name": "@CBD干饭搭子", "tier": "腰部探店(12万粉)", "fee": 400, "orders": 11, "gmv": 429, "status": "本周未续投新视频"},
                {"name": "@国贸减脂日记", "tier": "本地KOC(3.8万粉)", "fee": 0, "orders": 8, "gmv": 312, "status": "自然长尾"},
            ],
        },
        "competitors": [
            {
                "name": "轻氧沙拉（国贸店）",
                "distance_m": 280,
                "hero_bundle": "减脂双拼特惠套餐（含饮品）",
                "price": 29.9,
                "rating": 4.7,
                "monthly_sales": 1890,
                "promo_active": True,
                "promo_detail": "本周新上线 ¥29.9 减脂双拼套餐+免配送费，比本店主力碗低 ¥9.1",
                "kol_activity": "本周密集投放4位国贸写字楼探店达人",
            },
            {
                "name": "绿洲轻食坊",
                "distance_m": 450,
                "hero_bundle": "能量谷物沙拉碗",
                "price": 42.0,
                "rating": 4.8,
                "monthly_sales": 960,
                "promo_active": False,
                "promo_detail": "正常日常价销售",
                "kol_activity": "无明显变化",
            },
            {
                "name": "元气碗 PokeBowl",
                "distance_m": 520,
                "hero_bundle": "低脂波奇饭",
                "price": 36.0,
                "rating": 4.6,
                "monthly_sales": 1120,
                "promo_active": False,
                "promo_detail": "常规午市立减2元",
                "kol_activity": "平稳",
            },
            {
                "name": "植愈实验室轻食",
                "distance_m": 610,
                "hero_bundle": "低温烤鸡荞麦碗",
                "price": 41.0,
                "rating": 4.7,
                "monthly_sales": 840,
                "promo_active": False,
                "promo_detail": "正常日常价销售",
                "kol_activity": "平稳",
            },
        ],
        "weather_ops": {
            "summary": "近7天晴朗，配送运力充沛，无临时置休。",
            "had_rain_pause": False,
            "pause_minutes": 0,
            "affected_window": "",
        },
    }

    scenario_c: Dict[str, Any] = {
        "id": "scenario_c",
        "name": "剧本 C · 整体稳健 · 11-28大雨局部伪下跌",
        "tag": "抗误判测试",
        "summary": "7日整体营收仅微降1.9%属正常波动，品控与投流均健康；仅11-28午市因强降雨运力紧张+置休35分钟造成午市外卖单量短时跌24%（当日大盘-15.4%），无需盲目打折。",
        "funnel": {
            "date_range_label": "近7天 vs 上7天",
            "revenue": 22210,
            "prev_revenue": 22630,
            "orders": 570,
            "prev_orders": 580,
            "avg_order_value": 39.0,
            "prev_avg_order_value": 39.0,
            "gross_margin_pct": 62.8,
            "prev_gross_margin_pct": 63.0,
            "platform_fee_rate": 19.5,
            "ingredient_waste_cost": 415,
            "prev_ingredient_waste_cost": 420,
            "net_profit": 3990,
            "prev_net_profit": 4120,
            "impressions": 18400,
            "prev_impressions": 18500,
            "visit_rate": 14.5,
            "prev_visit_rate": 14.6,
            "order_conversion_rate": 21.3,
            "prev_order_conversion_rate": 21.5,
            "new_customer_orders": 231,
            "prev_new_customer_orders": 235,
            "repeat_rate": 41.0,
            "prev_repeat_rate": 41.2,
            "pass_renewal_rate": 51.5,
            "prev_pass_renewal_rate": 52.0,
            "bundle_redemption_rate": 77.8,
            "prev_bundle_redemption_rate": 78.5,
            "daily_trend": [
                {"day": "11-23", "revenue": 3230, "prev": 3210},
                {"day": "11-24", "revenue": 3210, "prev": 3190},
                {"day": "11-25", "revenue": 3260, "prev": 3240},
                {"day": "11-26", "revenue": 3270, "prev": 3280},
                {"day": "11-27", "revenue": 3290, "prev": 3250},
                {"day": "11-28", "revenue": 2740, "prev": 3240},
                {"day": "11-29", "revenue": 3210, "prev": 3220},
            ],
            "channels": {
                "delivery": {
                    "label": "外卖（美团/饿了么）",
                    "revenue": 15280,
                    "prev_revenue": 15710,
                    "orders": 393,
                    "prev_orders": 405,
                    "repeat_rate": 40.6,
                    "prev_repeat_rate": 40.8,
                },
                "dine_in": {
                    "label": "堂食 / 自提",
                    "revenue": 6930,
                    "prev_revenue": 6920,
                    "orders": 177,
                    "prev_orders": 175,
                    "repeat_rate": 42.0,
                    "prev_repeat_rate": 42.1,
                },
            },
            "skus": [
                {
                    "name": "招牌牛油果鸡胸轻食碗",
                    "category": "核心爆品",
                    "orders": 235,
                    "prev_orders": 240,
                    "revenue": 9165,
                    "prev_revenue": 9360,
                    "unit_price": 39.0,
                    "margin_pct": 63.0,
                    "avg_rating": 4.82,
                },
                {
                    "name": "轻盈低脂双拼周卡（5次）",
                    "category": "周卡/月卡",
                    "orders": 77,
                    "prev_orders": 78,
                    "revenue": 11473,
                    "prev_revenue": 11622,
                    "unit_price": 149.0,
                    "margin_pct": 62.0,
                    "avg_rating": 4.88,
                },
                {
                    "name": "炙烤三文鱼藜麦碗",
                    "category": "高客单主食",
                    "orders": 141,
                    "prev_orders": 143,
                    "revenue": 6486,
                    "prev_revenue": 6578,
                    "unit_price": 46.0,
                    "margin_pct": 64.2,
                    "avg_rating": 4.85,
                },
                {
                    "name": "鲜橙烟熏鸭胸谷物碗",
                    "category": "招牌冷食",
                    "orders": 80,
                    "prev_orders": 81,
                    "revenue": 2880,
                    "prev_revenue": 2916,
                    "unit_price": 36.0,
                    "margin_pct": 63.0,
                    "avg_rating": 4.8,
                },
                {
                    "name": "黑椒嫩牛能量热碗",
                    "category": "热食主推",
                    "orders": 66,
                    "prev_orders": 65,
                    "revenue": 2772,
                    "prev_revenue": 2730,
                    "unit_price": 42.0,
                    "margin_pct": 60.0,
                    "avg_rating": 4.9,
                },
                {
                    "name": "羽衣甘蓝鲜橙果昔",
                    "category": "加购饮品",
                    "orders": 96,
                    "prev_orders": 98,
                    "revenue": 1728,
                    "prev_revenue": 1764,
                    "unit_price": 18.0,
                    "margin_pct": 72.5,
                    "avg_rating": 4.9,
                },
                {
                    "name": "写字楼工作日月卡（20次）",
                    "category": "周卡/月卡",
                    "orders": 16,
                    "prev_orders": 16,
                    "revenue": 8928,
                    "prev_revenue": 8928,
                    "unit_price": 558.0,
                    "margin_pct": 60.5,
                    "avg_rating": 4.9,
                },
            ],
        },
        "reviews": {
            "rating": 4.78,
            "prev_rating": 4.80,
            "negative_count": 2,
            "prev_negative_count": 2,
            "clusters": [
                {"tag": "雨天骑手送餐延迟", "count": 2, "sentiment": "delivery"},
            ],
            "items": [
                {
                    "id": "REV-701",
                    "date": "11-28 13:20",
                    "channel": "外卖",
                    "sku": "招牌牛油果鸡胸轻食碗",
                    "rating": 2,
                    "sentiment": "negative",
                    "text": "11-28中午下大雨骑手晚到了25分钟，理解不易，菜品本身挺新鲜的。",
                    "keywords": ["下大雨", "骑手晚到", "新鲜"],
                },
                {
                    "id": "REV-702",
                    "date": "11-28 12:55",
                    "channel": "外卖",
                    "sku": "炙烤三文鱼藜麦碗",
                    "rating": 2,
                    "sentiment": "negative",
                    "text": "暴雨天配送慢了点，沙拉和三文鱼口感都还不错。",
                    "keywords": ["暴雨天", "配送慢"],
                },
                {
                    "id": "REV-703",
                    "date": "11-29 12:30",
                    "channel": "堂食",
                    "sku": "招牌牛油果鸡胸轻食碗",
                    "rating": 5,
                    "sentiment": "positive",
                    "text": "雨停了来堂食依然很稳，牛油果泥现切很新鲜。",
                    "keywords": ["很稳", "新鲜"],
                },
                {
                    "id": "REV-704",
                    "date": "11-29 18:40",
                    "channel": "外卖",
                    "sku": "黑椒嫩牛能量热碗",
                    "rating": 5,
                    "sentiment": "positive",
                    "text": "雨后降温点热碗太合适了，分量足。",
                    "keywords": ["热碗", "分量足"],
                },
            ],
        },
        "ingredients": deepcopy(base_ingredients_healthy),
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
                {"name": "国贸午市白领·三文鱼轻食碗拉新", "channel": "巨量本地推", "daily_budget": 200, "spend_7d": 1350, "ctr": 4.3, "gmv_roi": 2.95, "net_roi": 1.82, "creative_age_days": 6, "status": "投放健康"},
                {"name": "写字楼周卡·老客唤醒复购计划", "channel": "千川短视频", "daily_budget": 120, "spend_7d": 820, "ctr": 3.8, "gmv_roi": 2.65, "net_roi": 1.62, "creative_age_days": 9, "status": "投放健康"},
                {"name": "CBD 晚市减脂热碗定向计划", "channel": "美团推广通", "daily_budget": 90, "spend_7d": 590, "ctr": 3.7, "gmv_roi": 2.60, "net_roi": 1.58, "creative_age_days": 5, "status": "投放健康"},
            ],
            "coupons": [
                {"name": "写字楼新人满35减5", "issued": 215, "redeemed": 70, "redemption_rate": 32.6, "threshold": "满35可用"},
                {"name": "周卡老客加购果昔立减4元", "issued": 125, "redeemed": 39, "redemption_rate": 31.2, "threshold": "仅限搭配主食碗"},
            ],
            "kols": [
                {"name": "@CBD干饭搭子", "tier": "腰部探店(12万粉)", "fee": 400, "orders": 29, "gmv": 1189, "status": "ROI稳健"},
                {"name": "@国贸减脂日记", "tier": "本地KOC(3.8万粉)", "fee": 0, "orders": 22, "gmv": 858, "status": "置换合作"},
            ],
        },
        "competitors": [
            {
                "name": "轻氧沙拉（国贸店）",
                "distance_m": 280,
                "hero_bundle": "经典鸡胸轻食碗",
                "price": 39.0,
                "rating": 4.7,
                "monthly_sales": 1410,
                "promo_active": False,
                "promo_detail": "常规满35减3，无异常降价",
                "kol_activity": "平稳",
            },
            {
                "name": "绿洲轻食坊",
                "distance_m": 450,
                "hero_bundle": "能量谷物沙拉碗",
                "price": 42.0,
                "rating": 4.8,
                "monthly_sales": 970,
                "promo_active": False,
                "promo_detail": "正常日常价销售",
                "kol_activity": "平稳",
            },
            {
                "name": "元气碗 PokeBowl",
                "distance_m": 520,
                "hero_bundle": "低脂波奇饭",
                "price": 36.0,
                "rating": 4.6,
                "monthly_sales": 1140,
                "promo_active": False,
                "promo_detail": "常规午市立减2元",
                "kol_activity": "平稳",
            },
            {
                "name": "植愈实验室轻食",
                "distance_m": 610,
                "hero_bundle": "低温烤鸡荞麦碗",
                "price": 41.0,
                "rating": 4.7,
                "monthly_sales": 850,
                "promo_active": False,
                "promo_detail": "正常日常价销售",
                "kol_activity": "平稳",
            },
        ],
        "weather_ops": {
            "summary": "11-28 午市 11:30-13:30 局部强降雨，外卖平台运力紧张，店铺为防超单自动开启置休35分钟，导致该时段外卖单量短时下降24%（当日大盘 -15.4%，次日 11-29 已迅速回稳至 ¥3,210）。",
            "had_rain_pause": True,
            "pause_minutes": 35,
            "affected_window": "11-28 11:30-13:30 午高峰",
        },
    }

    return {
        "scenario_a": scenario_a,
        "scenario_b": scenario_b,
        "scenario_c": scenario_c,
    }


class StoreDatabase:
    """Thread-friendly mutable store state container with Todos, Actions, Scenarios, and Faults."""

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
        """Reset scenario, faults, executed actions, and pinned Todos back to initial baseline."""
        if scenario_id not in self._presets:
            scenario_id = "scenario_a"
        self.current_scenario_id = scenario_id
        self.data = deepcopy(self._presets[scenario_id])
        self.faults = {"insufficient_data": False, "failed_tools": []}
        self.todos = []
        self.executed_actions = []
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
                rev["items"] = [
                    {
                        "id": "REV-CLEAN-01",
                        "date": "11-29 12:10",
                        "channel": "外卖",
                        "sku": "招牌牛油果鸡胸轻食碗",
                        "rating": 5,
                        "text": "牛油果很绵密新鲜，鸡胸肉嫩滑不柴，品质稳下来了！",
                        "keywords": ["新鲜", "品质稳"],
                    }
                ]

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

        if "competitor_promo" in patch and isinstance(patch["competitor_promo"], dict):
            comp0 = self.data["competitors"][0]
            if "promo_active" in patch["competitor_promo"]:
                comp0["promo_active"] = bool(patch["competitor_promo"]["promo_active"])
            if "price" in patch["competitor_promo"]:
                comp0["price"] = float(patch["competitor_promo"]["price"])
            if "promo_detail" in patch["competitor_promo"]:
                comp0["promo_detail"] = str(patch["competitor_promo"]["promo_detail"])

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
                _recompute_ingredient_status(item)
                break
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
            self.data["marketing"]["festival_note"] = "已配置 ¥32.9 新客体验碗+半蛋（单均毛利约 ¥12.4，限量200单）"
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

    def export_state_dict(self) -> Dict[str, Any]:
        return {
            "scenario_id": self.current_scenario_id,
            "data_version": self.data_version,
            "faults": deepcopy(self.faults),
            "todos": deepcopy(self.todos),
            "executed_actions": deepcopy(self.executed_actions),
            "data": deepcopy(self.data),
        }

    @classmethod
    def from_state_dict(cls, state_dict: Optional[Dict[str, Any]]) -> "StoreDatabase":
        inst = cls()
        if not isinstance(state_dict, dict):
            return inst
        data = state_dict.get("data")
        if isinstance(data, dict) and isinstance(data.get("funnel"), dict) and isinstance(data.get("ingredients"), list):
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
            "data": deepcopy(self.data),
        }
