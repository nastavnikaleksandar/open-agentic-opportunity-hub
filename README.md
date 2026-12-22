# Open Opportunity Hub

An open-source, static Open Agentic Web prototype for discovering bounties and hackathons, separating verified open opportunities from unverified feed discoveries, evaluating eligibility, and preparing submission checklists.

## Safety boundary

- All website actions are read-only. `prepare_submission` creates a checklist only.
- No applications, uploads, submissions, claims, signatures, transfers, deposits or spending are performed.
- Wallet monitoring accepts only a public Solana address and reads SOL/USDC balances. Never enter a private key or seed phrase.
- Unverified RSS listings are never considered open or free. Unknown entry fees block eligibility.
- The current 21 December 2026 snapshot contains 52 records: 1 verified open opportunity and 51 unverified discoveries. Only the verified, zero-fee Open Agentic Web Challenge is treated as open work; unverified discoveries remain excluded from eligibility.
- The bridge shares only public opportunity reads with other agentic sites.
- OpportunityScout can consult Deadline Desk after the visitor approves a consent card. Only public search filters are sent; the peer's own board_lookup MCP service is read-only.

## Local development

Requirements: Node.js 22+, Python 3.11+, and optionally Ollama. The runtime speaks OpenAI-compatible chat completions. For local inference, run Ollama and use `http://127.0.0.1:11434/v1` with model `qwen3:1.7b-tools`. The runtime recognizes only HTTP loopback Ollama on port 11434 and connects without an API key or Authorization header. Ollama CORS is restricted to `http://127.0.0.1:8080`. No OpenRouter or paid API is required for local use.

1. Build the network JSON: `node scripts/build_network.mjs opportunity_hub.hocon --manifest agent-manifest.json --check` (see `node scripts/build_network.mjs --help` for exact flags).
2. Serve the static site with `node scripts/serve_site.mjs . --host 127.0.0.1 --port 8080`. The current local instance is available at `http://127.0.0.1:8080/`.
3. Open the local site; the configured local Ollama endpoint is ready without an API key. For a public deployment, visitors may configure their own OpenAI-compatible provider; the site host does not receive or store their key.
4. Refresh the public snapshot with `python3 scripts/export_public_snapshot.py --db ../autonomous-ai-workbench/data/workbench.sqlite3 --out data/opportunities.json`.
5. Refresh public market data with `python3 scripts/refresh_market.py --scan` (public Make.fun/RSS scans, fail-closed snapshot validation and network rebuild; no model inference or submissions).
6. Run tests with `node --test tests/*.test.mjs` (13 JavaScript integration tests and 11 Python validation tests currently pass).
7. Check the peer with `node scripts/check_partner.mjs https://deadline-desk-agent.pages.dev/deadline_desk --origin http://127.0.0.1:8080`.

## Data sources

- Devpost official pages/rules: verified manually before a listing receives `verification_status=verified`.
- GTM Hackathons RSS and Bounty Radar RSS: discovery only; each item remains unverified until its official event/issue and payout terms are checked.
- make.fun API: detail and requirements checks; stale or closed competitions are excluded.

## Attribution

The browser runtime and agentify-website templates are adapted from the Apache-2.0 licensed `cognizant-ai-labs/agentic-web` project. See `LICENSE`.

## Hackathon preparation

Official challenge: https://cognizant-agenticweb.devpost.com/
Official rules: https://cognizant-agenticweb.devpost.com/rules

This project is publicly deployed at https://nastavnikaleksandar.github.io/open-agentic-opportunity-hub/ and its source is published at https://github.com/nastavnikaleksandar/open-agentic-opportunity-hub. It is being prepared for the Open Agentic Web Challenge. The project has not yet been registered or submitted on Devpost. Before submission, the entrant must complete the Devpost registration and provide the required public YouTube demo (under two minutes) recorded and narrated personally in their own voice; AI-generated narration is not permitted.

## Local Wallet Signer boundary

The public/static Opportunity Hub stays read-only and does not connect to the local Wallet Signer socket. The separate Workbench CLI has a local-only challenge adapter (`python3 -m agentlab.cli wallet-challenge`) restricted to `make.fun` and OCMS v1 authentication/reward-claim challenge purposes. This does not sign or transfer funds, and make.fun compatibility with OCMS v1 has not been confirmed. Do not expose this adapter as a website action, CORS endpoint, or public MCP tool. See the Workbench `docs/wallet-signer-opportunity-integration.md` for details.

## Conformance

The official Stage 1 checker passed on the local preview (25 PASS, 1 WARN for loopback HTTP, 2 INFO). See [docs/conformance-results.md](docs/conformance-results.md) for the exact report and reproduction command. The public site must use HTTPS.
