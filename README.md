# RenderMux MCP Server - AI Video, Image, Voice & 3D Generation

Official quick-start guide and configuration templates for connecting **Claude Desktop, Claude Code, Cursor, Codex, ChatGPT, and Antigravity** to the **[RenderMux](https://rendermux.com/)** hosted MCP server (`https://rendermux.com/mcp`).

Generate production video (`Wan 4`, `Seedance 2.5 Flash`, `Veo 3.1 Fast`, `Kling 4.0`), 2K images (`Nano Banana Pro`), neural voice (`ElevenLabs v4`), and 3D meshes (`Tripo 3D`) through one pay-as-you-go wholesale balance with live cost pre-estimation (`estimate_cost`).

## Live Cost Calculator & Benchmarks
- **Interactive Monthly Cost Calculator (18+ models):** https://rendermux.com/calculator
- **1-Click MCP Setup Dashboard:** https://rendermux.com/dashboard/mcp
- **Creator Studio UI:** https://shotfloor.com/

## Prepare a ShotFloor timeline

[Calculate clip lengths and handles](shot-timing/README.md) from frame numbers before scheduling a batch. [Sample shot list](shot-timing/example.csv) and [expected results](shot-timing/expected.csv) are included. The script runs offline.

## Quick Setup

### Claude Code / CLI
```bash
claude mcp add rendermux --transport http https://rendermux.com/mcp \
  --header "Authorization: Bearer $RENDERMUX_API_KEY"
```

### Cursor / Antigravity (`mcp_config.json`)
```json
{
  "mcpServers": {
    "rendermux": {
      "url": "https://rendermux.com/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_RENDERMUX_API_KEY"
      }
    }
  }
}
```

### OpenAI Codex (`~/.codex/config.toml`)
```toml
[mcp_servers.rendermux]
url = "https://rendermux.com/mcp"
bearer_token_env_var = "RENDERMUX_API_KEY"
```

## Available MCP Tools
- `list_models` - query live pricing, resolutions, and durations across 18+ models
- `estimate_cost` - get exact USD cost before running any generation job
- `generate_media` - run async/sync video, image, audio, or 3D generation
- `get_job_status` - poll output URLs and final billed cost

## Compare planned and recorded usage offline

[Check a batch of jobs](usage-check/README.md) with Python. Supply planned quantities, recorded usage and your own rate for each job. See the difference for each line and the batch total. The script runs locally without an API key and makes no generation requests.

[Example jobs](usage-check/example.csv) - [Expected breakdown](usage-check/expected.csv)

## License
MIT - maintained by [RenderMux](https://rendermux.com/).
