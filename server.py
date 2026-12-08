#!/usr/bin/env python3
"""
Deeptime MCP Server (Zero-Dependency, Serverless Read-Only)

Connects any MCP-compatible AI client (Claude Desktop, Cursor, Antigravity, etc.)
to Deeptime Observatory's live public JSON feeds at https://news.deeptimeinc.com/
with zero hosting cost and zero external Python dependencies.

Usage:
  python3 server.py
"""

import json
import sys
import urllib.request
from typing import Any, Dict, List, Optional

BASE_URL = "https://news.deeptimeinc.com/assets/data"
USER_AGENT = "DeeptimeMCP/1.0 (+https://news.deeptimeinc.com/agents.html)"
TIMEOUT = 15

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "deeptime-mcp", "version": "1.0.0"}

TOOLS = [
    {
        "name": "get_deeptime_market",
        "description": (
            "Fetch the latest Deeptime Market public-API frontier radar snapshot (CrossRef, arXiv, GitHub, "
            "SpaceDevs, NASA DONKI) covering AI/AGI & humanoid robotics, post-quantum/ZK cryptography & "
            "civic infrastructure, synthetic biology, quantum physics/hardware, space, and cultural continuity "
            "with 7d/30d changes, human-readable browse URLs, and sample primary records."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "description": "Optional category filter: digital_permanence, technology_harmony, space_values, time_redefinition, or cultural_continuity.",
                }
            },
        },
    },
    {
        "name": "search_deeptime_news",
        "description": (
            "Search bilingual (ja/en) global dispatches from Deeptime News filtered by theme, "
            "time horizon (10Y/100Y/1000Y), language, or keyword."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "category": {"type": "string", "description": "Optional theme ID."},
                "horizon": {"type": "string", "enum": ["10Y", "100Y", "1000Y"], "description": "Optional time horizon filter."},
                "lang": {"type": "string", "enum": ["ja", "en"], "description": "Language filter (default: en)."},
                "query": {"type": "string", "description": "Optional keyword to match in title or summary."},
                "limit": {"type": "integer", "description": "Maximum results to return (default: 5, max: 20)."},
            },
        },
    },
    {
        "name": "get_monthly_review",
        "description": "Fetch the latest bilingual Monthly Deep Time Review synthesis essay.",
        "inputSchema": {"type": "object", "properties": {}},
    },
    {
        "name": "deeptime_lens_rubric",
        "description": (
            "Return a structured 5-theme x 10Y/100Y/1000Y Deep Time evaluation rubric for any topic, "
            "paired with the latest live Market indicator snapshot."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "topic": {"type": "string", "description": "Technology, policy, or cultural topic to evaluate."}
            },
            "required": ["topic"],
        },
    },
]


def fetch_json(filename: str) -> Any:
    url = f"{BASE_URL}/{filename}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return json.loads(resp.read().decode("utf-8"))


def handle_tool_call(name: str, args: Dict[str, Any]) -> str:
    if name == "get_deeptime_market":
        data = fetch_json("deeptime_market.json")
        cat_filter = (args.get("category") or "").strip()
        categories = data.get("categories", [])
        if cat_filter:
            categories = [c for c in categories if c.get("id") == cat_filter]
        summary = {
            "last_updated": data.get("last_updated"),
            "data_quality": data.get("data_quality"),
            "source_page": "https://news.deeptimeinc.com/market.html",
            "categories": [
                {
                    "id": c.get("id"),
                    "name_en": c.get("name_en"),
                    "name_ja": c.get("name"),
                    "primary_metric": c.get("primary_metric"),
                    "all_metrics": c.get("all_metrics"),
                }
                for c in categories
            ],
        }
        return json.dumps(summary, ensure_ascii=False, indent=2)

    if name == "search_deeptime_news":
        raw = fetch_json("news.json")
        articles: List[Dict[str, Any]] = raw if isinstance(raw, list) else raw.get("news", [])
        lang = args.get("lang") or "en"
        cat = (args.get("category") or "").strip()
        horizon = (args.get("horizon") or "").strip()
        query = (args.get("query") or "").strip().lower()
        limit = min(max(int(args.get("limit") or 5), 1), 20)

        results = []
        for a in articles:
            if a.get("hidden"):
                continue
            if lang and a.get("lang") != lang:
                continue
            if cat and a.get("category") != cat:
                continue
            if horizon and a.get("time_horizon") != horizon:
                continue
            if query:
                hay = f"{a.get('title', '')} {a.get('summary', '')} {a.get('source_title', '')}".lower()
                if query not in hay:
                    continue
            results.append(
                {
                    "title": a.get("title"),
                    "date": a.get("date"),
                    "category": a.get("category"),
                    "time_horizon": a.get("time_horizon", "100Y"),
                    "url": f"https://news.deeptimeinc.com{a.get('url', '')}",
                    "summary": a.get("summary"),
                    "source_url": a.get("source_url"),
                }
            )
            if len(results) >= limit:
                break
        return json.dumps({"count": len(results), "articles": results}, ensure_ascii=False, indent=2)

    if name == "get_monthly_review":
        data = fetch_json("monthly_reviews.json")
        reviews = data.get("reviews", [])
        latest = reviews[0] if reviews else {}
        return json.dumps(latest, ensure_ascii=False, indent=2)

    if name == "deeptime_lens_rubric":
        topic = (args.get("topic") or "").strip()
        market_snapshot = {}
        try:
            m = fetch_json("deeptime_market.json")
            market_snapshot = {
                c.get("id"): {
                    "value": (c.get("primary_metric") or {}).get("value"),
                    "unit": (c.get("primary_metric") or {}).get("unit"),
                    "change_30d_pct": (c.get("primary_metric") or {}).get("change_30d_pct"),
                }
                for c in m.get("categories", [])
            }
        except Exception:
            market_snapshot = {}

        rubric = {
            "topic": topic,
            "framework": "Deep-Time Perspective — 5 Plural-Value Themes x 3 Time Horizons",
            "horizons": ["10Y (Inflection)", "100Y (Generational Infrastructure)", "1000Y (Civilizational Resilience)"],
            "themes": [
                "digital_permanence: Format legibility, open archiving, documentary longevity",
                "technology_harmony: Plural human values vs. single-metric optimization",
                "space_values: Off-world stewardship, planetary defense, cosmic commons",
                "time_redefinition: Intergenerational justice and multi-century governance",
                "cultural_continuity: Linguistic/cultural plurality and systemic resilience",
            ],
            "latest_market_context": market_snapshot,
            "skill_url": "https://news.deeptimeinc.com/skills/deeptime-lens/SKILL.md",
        }
        return json.dumps(rubric, ensure_ascii=False, indent=2)

    raise ValueError(f"Unknown tool: {name}")


def send_response(msg: Dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue

        req_id = req.get("id")
        method = req.get("method")
        params = req.get("params") or {}

        if method == "initialize":
            send_response(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {
                        "protocolVersion": PROTOCOL_VERSION,
                        "capabilities": {"tools": {}},
                        "serverInfo": SERVER_INFO,
                    },
                }
            )
        elif method == "notifications/initialized":
            continue
        elif method == "ping":
            send_response({"jsonrpc": "2.0", "id": req_id, "result": {}})
        elif method == "tools/list":
            send_response({"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            tool_name = params.get("name", "")
            tool_args = params.get("arguments") or {}
            try:
                text = handle_tool_call(tool_name, tool_args)
                send_response(
                    {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {"content": [{"type": "text", "text": text}]},
                    }
                )
            except Exception as exc:
                send_response(
                    {
                        "jsonrpc": "2.0",
                        "id": req_id,
                        "result": {
                            "content": [{"type": "text", "text": f"Error: {exc}"}],
                            "isError": True,
                        },
                    }
                )
        elif req_id is not None:
            send_response(
                {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Method not found: {method}"},
                }
            )


if __name__ == "__main__":
    main()
