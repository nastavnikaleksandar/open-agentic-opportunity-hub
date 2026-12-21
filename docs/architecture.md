# Open Opportunity Hub — architecture

## Browser-first agent network

The Hub is a static website. Its Open Agentic Web runtime runs in the visitor's browser. The local model is selected by the visitor; the project does not embed a paid inference API key or operate a server-side model proxy.

### Four agents
- **OpportunityScout** — searches verified opportunities, unverified discoveries and source information; can consult Deadline Desk after peer consent.
- **EligibilityAnalyst** — evaluates official rules, account prerequisites, entry fees, funding requirements and whether a listing is genuinely open.
- **SubmissionPlanner** — creates a read-only checklist/draft; it never submits or uploads.
- **WalletMonitor** — reads SOL and USDC balances for a public Solana address only.

### Six local website actions
`get_opportunities`, `get_opportunity`, `get_sources`, `evaluate_opportunity`, `prepare_submission`, and `wallet_balance`. All are read-only. The public bridge exports only `get_opportunities`, `get_opportunity` and `get_sources`; it does not expose visitor wallet queries or submission preparation.

## Deadline Desk peer

The front agent can call `https://deadline-desk-agent.pages.dev/deadline_desk` after the browser runtime presents a consent card. It sends only public search filters. The peer runs on the visitor's selected model and within this site's step budget. Its `board_lookup` MCP service is on the peer's own origin and provides read-only public contest-board lookups; the consent card covers contacting the peer network. The Hub never sends names, email addresses, account credentials or wallet data.

## Data pipeline

1. `autonomous-ai-workbench` scans make.fun and public discovery feeds.
2. `scripts/export_public_snapshot.py` exports a static public snapshot.
3. Only records with official verification, a confirmed zero entry fee, no required user funding and open submission status are marked verified/open. RSS discoveries remain unverified until checked on their official source.
4. The browser agent reads the snapshot. The get_opportunities action includes a compact verified_open summary with exact titles, official URLs, rewards and deadlines to make grounded answers reliable. It does not mutate the database or submit entries.

## Local inference

Default local router: http://127.0.0.1:11434/v1; model: qwen3:1.7b-tools. The runtime recognizes only HTTP loopback Ollama on port 11434 and the /v1 path, so no API key or Authorization header is sent. The local Ollama service currently allows browser origin http://127.0.0.1:8080. No OpenRouter or paid API is required.
