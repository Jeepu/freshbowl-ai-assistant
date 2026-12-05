"""4-domain tool definitions (OpenAI Function Calling + MCP compatible) and execution layer."""

from copy import deepcopy
import time
from typing import Any, Dict, List

from store_data import StoreDatabase


TOOL_SCHEMAS: List[Dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "query_business_funnel",
            "description": "查询门店经营概览、转化漏斗、新老客拆分、渠道对比及核心单品/周卡月卡续费核销表现。",
            "parameters": {
                "type": "object",
                "properties": {
                    "date_range": {
                        "type": "string",
                        "enum": ["7d", "30d", "yesterday"],
                        "description": "查询周期：7d(近7天), 30d(近30天), yesterday(昨日)",
                    },
                    "channel": {
                        "type": "string",
                        "enum": ["all", "delivery", "dine_in"],
                        "description": "渠道过滤：all(全渠道), delivery(外卖), dine_in(堂食自提)",
                    },
                    "segment": {
                        "type": "string",
                        "enum": ["all", "new", "repeat", "pass_bundle"],
                        "description": "客群或品类聚焦：all(整体), new(新客), repeat(老客), pass_bundle(套餐与周卡月卡)",
                    },
                },
                "required": ["date_range"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "query_reviews_feedback",
            "description": "查询门店评价评分趋势、差评关键词聚类及具体差评原文列表。",
            "parameters": {
                "type": "object",
                "properties": {
                    "date_range": {
                        "type": "string",
                        "enum": ["7d", "30d", "yesterday"],
                        "description": "评价查询周期",
                    },
                    "sentiment": {
                        "type": "string",
                        "enum": ["all", "negative"],
                        "description": "评价倾向：negative(仅看中差评), all(全部)",
                    },
                    "keyword_or_sku": {
                        "type": "string",
                        "description": "可选：按菜品名或关键词筛选",
                    },
                },
                "required": ["date_range"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "query_ingredient_ledger",
            "description": "查询生意前品控原料台账，包含食材批次号、开盒时间、保质期、剩余可用小时数及关联菜品。",
            "parameters": {
                "type": "object",
                "properties": {
                    "status_filter": {
                        "type": "string",
                        "enum": ["all", "abnormal"],
                        "description": "all(全部批次) 或 abnormal(仅看临期与超时预警)",
                    },
                    "ingredient_name": {
                        "type": "string",
                        "description": "可选：筛选特定食材名称",
                    },
                },
                "required": ["status_filter"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "query_marketing_and_competitors",
            "description": "查询营销中心数据（优惠券核销、千川投流消耗/CTR/ROI、达人合作单量、节日备注）及周边同行热门套餐与促销对比。",
            "parameters": {
                "type": "object",
                "properties": {
                    "date_range": {
                        "type": "string",
                        "enum": ["7d", "30d", "yesterday"],
                        "description": "营销数据周期",
                    },
                    "include_competitors": {
                        "type": "boolean",
                        "description": "是否同时返回周边同行竞品监控数据",
                    },
                },
                "required": ["date_range"],
            },
        },
    },
]


def get_mcp_tool_definitions() -> List[Dict[str, Any]]:
    """Convert OpenAI function schemas into standard MCP tools/list definitions."""
    mcp_tools = []
    for item in TOOL_SCHEMAS:
        fn = item["function"]
        mcp_tools.append(
            {
                "name": fn["name"],
                "description": fn["description"],
                "inputSchema": fn["parameters"],
            }
        )
    return mcp_tools


def execute_tool(db: StoreDatabase, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    """Execute one of the 4 store tools against live mutable StoreDatabase with fault simulation."""
    start = time.time()
    args = deepcopy(arguments or {})

    # 1. Tool Failure Injection (for Eval & resilience verification)
    if tool_name in db.faults.get("failed_tools", []):
        return {
            "status": "error",
            "tool": tool_name,
            "arguments": args,
            "latency_ms": 182,
            "data": None,
            "error": f"工具 `{tool_name}` 上游服务暂不可用 (503 Gateway Timeout)，已触发容错降级标记。",
        }

    # 2. Insufficient Data Injection
    if db.faults.get("insufficient_data", False) and tool_name == "query_business_funnel":
        partial = {
            "date_range": args.get("date_range", "7d"),
            "channel": args.get("channel", "all"),
            "available_days": 1,
            "revenue": 2610,
            "orders": 68,
            "prev_revenue": None,
            "prev_orders": None,
            "note": "POS 系统仅回传近 1 天零星数据，缺少完整 7 天周期对比基线、新老客拆分与周卡核销明细。",
        }
        return {
            "status": "insufficient_data",
            "tool": tool_name,
            "arguments": args,
            "latency_ms": 24,
            "data": partial,
            "error": "可用样本不足（仅 1 天局部数据且缺少上期对比基线），禁止基于残缺样本做全周期归因。",
        }

    snap = db.data
    latency = 14 + int((time.time() - start) * 1000)

    if tool_name == "query_business_funnel":
        funnel = deepcopy(snap["funnel"])
        channel = args.get("channel", "all")
        date_range = args.get("date_range", "7d")
        segment = args.get("segment", "all")
        if date_range == "yesterday" and funnel.get("daily_trend"):
            last_day = funnel["daily_trend"][-1]
            funnel["date_range_label"] = f"{last_day['day']} 单日 vs 上期日均"
            funnel["revenue"] = last_day["revenue"]
            funnel["prev_revenue"] = last_day["prev"]
        elif date_range == "30d":
            funnel["date_range_label"] = "近30天估算 vs 上30天"
            funnel["revenue"] = int(funnel["revenue"] * 4.1)
            funnel["prev_revenue"] = int(funnel["prev_revenue"] * 4.1)
            funnel["orders"] = int(funnel["orders"] * 4.1)
            funnel["prev_orders"] = int(funnel["prev_orders"] * 4.1)
        result = {
            "query_date_range": date_range,
            "query_channel": channel,
            "query_segment": segment,
            "funnel": funnel,
            "weather_ops": deepcopy(snap["weather_ops"]),
        }
        if channel in ("delivery", "dine_in") and channel in funnel["channels"]:
            result["focused_channel"] = funnel["channels"][channel]
        if segment == "pass_bundle":
            result["focused_skus"] = [s for s in funnel["skus"] if "周卡" in s["category"] or "周卡" in s["name"]]
        return {
            "status": "ok",
            "tool": tool_name,
            "arguments": args,
            "latency_ms": latency,
            "data": result,
            "error": None,
        }

    if tool_name == "query_reviews_feedback":
        reviews = deepcopy(snap["reviews"])
        sentiment = args.get("sentiment", "negative")
        kw = str(args.get("keyword_or_sku", "") or "").strip()
        items = reviews["items"]
        if sentiment == "negative":
            items = [r for r in items if int(r.get("rating", 5)) <= 3]
        if kw:
            items = [
                r
                for r in items
                if kw in r["sku"] or kw in r["text"] or any(kw in k for k in r.get("keywords", []))
            ]
        reviews["items"] = items
        reviews["matched_items"] = items
        return {
            "status": "ok",
            "tool": tool_name,
            "arguments": args,
            "latency_ms": latency + 4,
            "data": reviews,
            "error": None,
        }

    if tool_name == "query_ingredient_ledger":
        status_filter = args.get("status_filter", "all")
        name_filter = str(args.get("ingredient_name", "") or "").strip()
        items = deepcopy(snap["ingredients"])
        if status_filter == "abnormal":
            items = [i for i in items if i["status"] in ("expired", "expiring")]
        if name_filter:
            items = [i for i in items if name_filter in i["name"]]
        abnormal_count = sum(1 for i in snap["ingredients"] if i["status"] in ("expired", "expiring"))
        return {
            "status": "ok",
            "tool": tool_name,
            "arguments": args,
            "latency_ms": latency + 2,
            "data": {
                "total_batches": len(snap["ingredients"]),
                "abnormal_count": abnormal_count,
                "batches": items,
            },
            "error": None,
        }

    if tool_name == "query_marketing_and_competitors":
        include_comp = args.get("include_competitors", True)
        result = {
            "marketing": deepcopy(snap["marketing"]),
            "competitors": deepcopy(snap["competitors"]) if include_comp else [],
        }
        return {
            "status": "ok",
            "tool": tool_name,
            "arguments": args,
            "latency_ms": latency + 6,
            "data": result,
            "error": None,
        }

    return {
        "status": "error",
        "tool": tool_name,
        "arguments": args,
        "latency_ms": latency,
        "data": None,
        "error": f"未知工具名称: {tool_name}",
    }
