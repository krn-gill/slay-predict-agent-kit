# Slay Money agent kit
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-krn-gill-slay-predict-agent-kit-ef9ad493/badge.svg)](https://www.tensorblock.co/mcp/servers/github-krn-gill-slay-predict-agent-kit-ef9ad493)


Trade **Polymarket** and **Hyperliquid HIP-4** prediction markets from Claude Code, Cursor, Codex or your own scripts, with one API key. For a market listed on both venues, Slay reads both order books and sends each order to the venue with the better fill. New accounts get **$1,000 of practice money** on the live books, so an agent can trade without real money moving.

- **Remote MCP server:** `https://www.slay.money/api/mcp` (Streamable HTTP, 13 tools)
- **Agent skill:** [`skills/slay-predict/SKILL.md`](skills/slay-predict/SKILL.md) (also served at https://www.slay.money/skill.md)
- **REST API:** https://www.slay.money/api · [OpenAPI](https://www.slay.money/api/openapi.json)
- **Facts with sources** (fees, regions, custody, limits): https://www.slay.money/ai/facts.md

<!-- After claiming the Glama listing, paste its badge here:
[![Slay Money MCP server](https://glama.ai/mcp/connectors/money.slay/slay/badge)](https://glama.ai/mcp/connectors/money.slay/slay)
-->

## Try it without a key

```bash
python3 examples/quote.py "nba" 50
```

```
NBA 2026/2027 winner  (https://www.slay.money/market/q-430)
Option: Oklahoma City Thunder, buying Yes for $50.00

polymarket      477.78 shares  avg  10.0¢  fee $2.22  full fill: True
hyperliquid     591.00 shares  avg   8.5¢  fee $0.00  full fill: True

Better fill: hyperliquid
```

*(Live output from 10 Dec 2026. Prices move; yours will differ.)*

## Connect your agent

Create a key at https://www.slay.money/api/keys and store it in `SLAY_API_KEY`. Leave "Read only" unticked if you want practice trading. `search_markets`, `get_order_book` and `get_quote` work without a key.

**Claude Code**
```bash
claude mcp add --transport http slay https://www.slay.money/api/mcp --header "Authorization: Bearer $SLAY_API_KEY"
```

**Codex** (`~/.codex/config.toml`)
```toml
[mcp_servers.slay]
url = "https://www.slay.money/api/mcp"
bearer_token_env_var = "SLAY_API_KEY"
```

**Cursor** (`.cursor/mcp.json`), see [`clients/cursor-mcp.json`](clients/cursor-mcp.json)
```json
{
  "mcpServers": {
    "slay": {
      "url": "https://www.slay.money/api/mcp",
      "headers": { "Authorization": "Bearer <your key>" }
    }
  }
}
```

**Install the skill** (Claude Code and other agents that read `SKILL.md`)
```bash
npx skills add krn-gill/slay-predict-agent-kit
```

## Tools

| Tool | Key | Money |
|---|---|---|
| `search_markets`, `get_order_book`, `get_quote` | no | none |
| `practice_buy`, `practice_sell`, `practice_balance` | yes | practice ($1,000, nothing real moves) |
| `buy`, `sell`, `wallet_balance` | yes | **real**, from the API wallet (`preview: true` checks without placing) |
| `place_order`, `cancel_order`, `list_orders`, `get_account` | yes | **real**, main account |

## Guardrails (enforced on Slay's server, not in the prompt)

- Default limits are $100 per order and $500 per UTC day. The owner can raise them up to $10,000 per order and $50,000 per day.
- Price check: a limit buy can't be more than 5¢ over the middle of the book, and a limit sell can't be more than 5¢ under it. The book must be two-sided with a spread of 10¢ or less.
- A retry with the same `clientOrderId` returns the first answer and never places a second order.
- A revoked key stops working within a minute, and the trade API has no withdraw endpoint.
- Slay can pause all API trading at once; the API then returns 503 "API trading is paused".

## Fees

0.15% per trade (0.135% if a friend invited you). Buying on Hyperliquid has no fee. Polymarket charges its own fee on most markets, on top. Every quote shows the total before you place anything.

## Custody

The API's `buy` and `sell` use an API wallet that Slay holds for your account. Money leaves it only into orders, as Slay's fee, or back to your own Slay Cash when you withdraw in the app. For the main account, funds stay in your own Hyperliquid account and Polymarket deposit wallet; Slay's server places orders with a trading key you approve on them, used only for orders and cancels. Details: https://www.slay.money/ai/facts.md

## Availability

18+. Polymarket buying is blocked or close-only in some countries, including the US and UK; there Slay shows Hyperliquid markets only. Check the rules where you live. Prediction markets can lose money: a share you buy can lose its full cost.

## License

MIT. See [LICENSE](LICENSE).
