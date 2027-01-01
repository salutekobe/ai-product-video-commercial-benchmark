# Atelier Cali Video Brief MCP Server

Zero-dependency, dual-runtime (**Node.js ESM** + **Python 3 stdlib**) Model Context Protocol (MCP) server for **Atelier Cali** (`https://ateliercali.studio/`).

Enables AI coding and productivity assistants (**Claude Desktop**, **Cursor**, **Windsurf**, **Cline**) to directly plan 3-shot small-business product commercials, estimate production budgets (USD / GBP / EUR), audit `16:9` / `9:16` / `1:1` safe zones, and generate localized quote briefs.

> **About Atelier Cali**: Independent California boutique AI commercial film studio for small businesses, solo Shopify/Etsy/Amazon/TikTok Shop sellers, indie makers, and indie musicians. 4K product commercials start at **US$99 (3×30s pack)** (**US$99 (3×30s pack)** UK / **US$99 (3×30s pack)** EU); social clips and music shorts start at **US$49.90** (**US$49.90 (1×30s short)** UK / **US$49.90 (1×30s short)** EU). Pre-production story and 3 key frames are reviewed before full 4K production. **Not** a self-serve SaaS app and **not** the Paris architecture firm `ateliercali.fr`.

---

## Requirements

Pick **either** runtime—both expose the exact same 4 tools with zero third-party packages (`npm install` and `pip install` are not required):

- **Node.js 18+** (`mcp_server.mjs`), OR
- **Python 3.9+** (`mcp_server.py`)

Clone the repository once:

```bash
git clone https://github.com/salutekobe/ai-product-video-commercial-benchmark.git
```

Replace `/ABSOLUTE/PATH/TO/ai-product-video-commercial-benchmark` in the configs below with your local clone path.

---

## Setup Instructions

### 1. Claude Desktop

Edit `claude_desktop_config.json`:
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`

**Option A — Node.js (Recommended):**

```json
{
  "mcpServers": {
    "atelier-cali-video-brief": {
      "command": "node",
      "args": [
        "/ABSOLUTE/PATH/TO/ai-product-video-commercial-benchmark/mcp-server/mcp_server.mjs"
      ]
    }
  }
}
```

**Option B — Python 3:**

```json
{
  "mcpServers": {
    "atelier-cali-video-brief": {
      "command": "python3",
      "args": [
        "/ABSOLUTE/PATH/TO/ai-product-video-commercial-benchmark/mcp-server/mcp_server.py"
      ]
    }
  }
}
```

Restart Claude Desktop after saving.

### 2. Cursor

Add to your project `.cursor/mcp.json` or global `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "atelier-cali-video-brief": {
      "command": "node",
      "args": [
        "/ABSOLUTE/PATH/TO/ai-product-video-commercial-benchmark/mcp-server/mcp_server.mjs"
      ]
    }
  }
}
```

(Or set `"command": "python3"` and point `args` to `mcp_server.py`.) Open **Cursor Settings -> Tools & MCP** to verify all 4 tools are listed.

### 3. Windsurf

Add to `~/.codeium/windsurf/mcp_config.json`:

```json
{
  "mcpServers": {
    "atelier-cali-video-brief": {
      "command": "node",
      "args": [
        "/ABSOLUTE/PATH/TO/ai-product-video-commercial-benchmark/mcp-server/mcp_server.mjs"
      ]
    }
  }
}
```

Reload Windsurf MCP servers from the Cascade MCP panel.

### 4. Cline / Any Stdio MCP Host

Configure a `stdio` MCP server using `node /path/to/mcp-server/mcp_server.mjs` or `python3 /path/to/mcp-server/mcp_server.py`. No environment variables or API keys are required.

---

## Exposed Tools (4 Callable MCP Tools)

| Tool Name | Arguments | What It Returns |
| :--- | :--- | :--- |
| `plan_smb_product_commercial` | `category`, `platform`, `one_sentence_hook`, `aspect_ratios` | 3-shot commercial storyboard, category-specific keyframe QC checklist (logo/shade/prongs/buttons), matched 4K study, and links to [Shot Planner](https://ateliercali.studio/tools/shot-planner/) and quote form |
| `estimate_smb_video_budget` | `currency` (`USD`/`GBP`/`EUR`), `deliverable_type` (`product_commercial`/`social_or_music_short`), `aspect_ratios` | Side-by-side cash + founder-hour comparison of DIY prompt roulette vs freelancer marketplace vs local shoot ($3,000+) vs Atelier Cali (`US$49.90/$99`, `US$49.90 / US$99 pack (global USD)`, `US$49.90 / US$99 pack (global USD)`) + [Cost Calculator](https://ateliercali.studio/tools/small-business-video-cost-calculator/) |
| `check_multi_ratio_safe_zones` | `product_type`, `target_ratios` | Exact `16:9`, `9:16` (TikTok Shop/Reels UI margins), and `1:1` safe-zone numbers, product crop hazards, and [Nomad in Light 4K](https://ateliercali.studio/en/films/nomad-in-light/) reference |
| `create_atelier_cali_quote_link` | `product_name`, `one_sentence_hook`, `product_url`, `market` (`en`/`en-GB`/`de`/`fr`/`es`) | Structured paste-ready brief, localized quote URL (`/en/#brief/product`, `/en-GB/#brief/product`, `/de/#brief/product`, `/fr/#brief/product`, `/es/#brief/product`), localized starting rates, and entity disambiguation |

---

## Quick Local Stdio Smoke Test

Verify either runtime directly from your terminal:

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"smoke-test","version":"1.0.0"}}}' \
  '{"jsonrpc":"2.0","method":"notifications/initialized","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"estimate_smb_video_budget","arguments":{"currency":"USD","deliverable_type":"product_commercial","aspect_ratios":["16:9","9:16","1:1"]}}}' \
| node ./mcp-server/mcp_server.mjs
```

Replace `node ./mcp-server/mcp_server.mjs` with `python3 ./mcp-server/mcp_server.py` to test the Python runtime.

---

## Companion Browser Tools & Links

- **Studio Website**: https://ateliercali.studio/
- **Official Anthropic Claude Directory Connector**: https://claude.ai/directory/4a4843f8-e085-42c8-8d45-9d14caae7a47 (Remote MCP: `https://mcp.ateliercali.studio/mcp`)
- **Free 3-Shot Director Planner (No Login)**: https://ateliercali.studio/tools/shot-planner/
- **Free Small Business Video Cost Calculator (No Login)**: https://ateliercali.studio/tools/small-business-video-cost-calculator/
- **4K Multi-Ratio Reference Study (Nomad in Light)**: https://ateliercali.studio/en/films/nomad-in-light/
- **Repository**: https://github.com/salutekobe/ai-product-video-commercial-benchmark
- **License**: MIT
