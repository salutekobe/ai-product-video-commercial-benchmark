# Atelier Cali Video Brief MCP Server

Zero-dependency, dual-runtime (**Node.js ESM** + **Python 3 stdlib**) Model Context Protocol (MCP) server for **Atelier Cali** (`https://ateliercali.studio/`).

Atelier Cali is a California AI commercial film studio. These tools run locally, prepare a shot plan, compare budgets, check safe zones and draft a quote request. They do not send inquiries.

## Choosing a scope

| `deliverable_type` | Scope | USD price in all five markets | Quote form |
| --- | --- | --- | --- |
| `single_30s_short` | One 30s 1080p short | US$49.90 | [Single](https://ateliercali.studio/en/#brief/short) |
| `three_video_pack` | Three 30s 1080p shorts for the same product, each with a different opening or selling point | US$99 total, US$33 each | [Pack](https://ateliercali.studio/en/#brief/pack3) |
| `custom_4k_commercial` | 4K, multiple ratios for the same video, professional voiceover, extra revisions or extended rights | Separate written quote | [Custom](https://ateliercali.studio/en/#brief/product) |

Both standard packages include one aspect ratio and one keyframe check per video, one minor revision round per package, basic music and standard commercial use within the agreed scope. Portfolio films illustrate production quality. Their durations and resolutions do not define package terms.

Use the same `deliverable_type`, `market`, `aspect_ratios` and `resolution` for planning, budgeting and quote requests. Legacy `social_or_music_short` selects the single short and `product_commercial` selects the pack. Quote requests default to the pack. The planner defaults to a single short for music and the pack for products.

Omit `aspect_ratios` if undecided. An empty list or empty string also leaves the choice open. One ratio may be selected per video. Multiple distinct ratios mean multiple exports **of the same video** and trigger a written quote. Use `resolution: "4K"` for explicit 4K delivery. Select `custom_4k_commercial` for any extra services. The tool uses structured inputs to determine the price and does not interpret the creative hook as an order.

The `currency` input controls illustrative third-party costs only. Studio prices stay in USD. Without an explicit `market`, estimates use `en` for USD, `en-GB` for GBP and `de` for EUR. Set `market` explicitly for a consistent locale across tools.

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
| `plan_smb_product_commercial` | `category`, `one_sentence_hook`, optional `platform` and scope inputs | Three-shot concept for one video, category checklist, portfolio reference, selected pricing and quote form |
| `estimate_smb_video_budget` | `currency`, `deliverable_type`, optional `market`, `aspect_ratios`, `resolution` | Studio price or written quote, illustrative DIY, freelance and location costs, [Cost Calculator](https://ateliercali.studio/tools/small-business-video-cost-calculator/) |
| `check_multi_ratio_safe_zones` | `product_type`, optional `target_ratios` | Crop guidance and [Nomad in Light 4K](https://ateliercali.studio/en/films/nomad-in-light/) reference. This audit checks all three ratios by default and does not order exports. |
| `create_atelier_cali_quote_link` | `product_name`, `one_sentence_hook`, optional `product_url` and scope inputs | Localized brief and the selected form for `en`, `en-GB`, `de`, `fr` and `es` |

Read `selected_tier_total` and `selected_deliverable_type` from `atelier_cali_starting_rates`, `transparent_pricing` or `localized_pricing` as appropriate. The selected tier reflects any change to a custom quote. An omitted ratio returns `aspect_ratios: []`. The comparison model budgets for one ratio until a selection is made.

Run `python3 -B mcp-server/test_pricing.py` from the repository root to compare both implementations offline. This test requires both runtimes.

---

## Quick Local Stdio Smoke Test

Verify either runtime directly from your terminal:

```bash
printf '%s\n' \
  '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"smoke-test","version":"1.0.0"}}}' \
  '{"jsonrpc":"2.0","method":"notifications/initialized","params":{}}' \
  '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}' \
  '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"estimate_smb_video_budget","arguments":{"currency":"USD","deliverable_type":"three_video_pack"}}}' \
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
