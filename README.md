# Deeptime MCP Server (`deeptime-mcp`)

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache%202.0-1b4d3e.svg)](./LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-0%20(Python%20stdlib)-b84a27.svg)](#quick-setup)
[![Auth: None](https://img.shields.io/badge/Auth-Zero%20Auth%20(Read--Only)-14201c.svg)](#tools-provided)
[![Glama MCP Directory](https://img.shields.io/badge/Glama-MCP%20Server-1b4d3e.svg)](https://glama.ai/mcp/servers/deeptimeInc/deeptime-mcp)

Zero-dependency, zero-auth, read-only **Model Context Protocol (MCP)** server connecting any AI agent (Claude Desktop, Cursor, Antigravity, Windsurf, Cline, etc.) to the **Deeptime Global Observatory** ([deeptimeinc.com](https://deeptimeinc.com/) / [news.deeptimeinc.com](https://news.deeptimeinc.com/)).

Equip your AI agent with:
1. **Verifiable Public-API Civilizational Indicators** (CrossRef, arXiv, GitHub, SpaceDevs, NASA DONKI) across 5 long-horizon themes.
2. **Bilingual (JA / EN) Global Frontier Radar** covering AI/AGI alignment, humanoid robotics, post-quantum & ZK cryptography, biology, space science, physics, longevity, and cultural continuity.
3. **A 1,000-Year Civilizational Lens (`deeptime-lens`)** structured across 10Y / 100Y / 1000Y horizons.

---

## Tools Provided

| Tool | Description |
| :--- | :--- |
| `get_deeptime_market` | Live public-API snapshots across 5 themes (Digital Permanence, Technology Alignment, Space Values, Time Redefinition, Cultural Continuity) with 7d/30d changes and source URLs. |
| `search_deeptime_news` | Search bilingual (`ja` / `en`) daily dispatches by category, horizon (`10Y` / `100Y` / `1000Y`), or keyword. |
| `get_monthly_review` | Retrieve the latest Monthly Deep Time Review synthesis essay & key signals. |
| `deeptime_lens_rubric` | Structured 5-theme × 3-horizon evaluation rubric enriched with live Market context. |

---

## Quick Setup (10 Seconds, No `pip install` Required)

Requires only **Python 3.9+** (standard library only, no API keys required).

### Option A: Download single file directly
```bash
curl -fsSL https://news.deeptimeinc.com/mcp/deeptime-mcp.py -o deeptime-mcp.py
```

### Option B: Clone & configure MCP client
Add to `claude_desktop_config.json`, Cursor `.cursor/mcp.json`, or Antigravity `mcp_config.json`:

```json
{
  "mcpServers": {
    "deeptime": {
      "command": "python3",
      "args": ["/absolute/path/to/deeptime-mcp.py"]
    }
  }
}
```

---

## Agent Skill (`SKILL.md`), OpenAPI & A2A

- **Agent Skill (`SKILL.md`)**: `https://news.deeptimeinc.com/skills/deeptime-lens/SKILL.md`
- **OpenAPI 3.1 Spec**: `https://news.deeptimeinc.com/openapi.json`
- **A2A Agent Card**: `https://deeptimeinc.com/.well-known/agent.json`
- **Human Hub**: `https://news.deeptimeinc.com/agents.html`

---

## Try & Inspect on Glama

You can also view the official listing for `deeptime-mcp` on [Glama MCP Servers](https://glama.ai/mcp/servers/deeptimeInc/deeptime-mcp) to:

- browse the server's four tools and inspect its quality score
- test the server online using [MCP Inspector](https://glama.ai/mcp/inspector)

---

## 日本語クイックガイド

`deeptime-mcp` は **APIキー不要・外部ライブラリ不要（Python標準ライブラリのみ）・読み取り専用** の MCP サーバーです。

1. `curl -fsSL https://news.deeptimeinc.com/mcp/deeptime-mcp.py -o deeptime-mcp.py` で単一ファイルを取得
2. Claude Desktop / Cursor / Antigravity 等の MCP 設定に上記 JSON を追記
3. 「Deeptime Market の最新指標と直近のAI安全性ニュースを1000年視点で分析して」とプロンプトするだけで即動作します

## License

Apache-2.0 © 2025–2026 [Deeptime Inc.](https://deeptimeinc.com/)
