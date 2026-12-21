# Project status — 20 December 2026

## Current state
- Project: open-agentic-opportunity-hub.
- Challenge target: Open Agentic Web Challenge (Cognizant / Devpost), deadline 11 January 2027 16:00 UTC.
- Official rules state that no purchase/payment is necessary. Entrants must be of legal age; territory and local-law restrictions still apply.
- Entry/submission constitutes agreement to the official rules. The owner has provided standing authorization to accept relevant competition rules and legal terms. No Devpost registration or submission has occurred; entrant eligibility still needs confirmation.
- The project remains local-only at http://127.0.0.1:8080/. It has not been publicly deployed or pushed to GitHub.
- The manifest, resolved network JSON, browser runtime and interaction UI are present. Four agents are registered: OpportunityScout, EligibilityAnalyst, SubmissionPlanner and WalletMonitor.
- Six local website actions are read-only. Three public read actions are shared through the bridge. Deadline Desk peer calls are behind an explicit visitor-consent card and a closed origin allowlist.

## Fresh opportunity snapshot
- Refreshed from the local verified Workbench database on 21 December 2026.
- 52 records total: 1 verified open opportunity and 51 unverified discoveries.
- The sole verified open opportunity is Open Agentic Web Challenge; entry fee USD 0.00, no required entrant funding, USD 10,000 cash prize pool.
- The other 34 discoveries remain unverified and are not represented as eligible/open work.
- Public snapshot: data/opportunities.json.
- The get_opportunities action now includes a compact verified_open array and verified_open_count, with exact titles, official URLs, rewards and deadlines, to make grounded agent answers more reliable.

## Validation — 20 December 2026
- Network builder and generated manifest/network/bridge checks: PASS.
- JavaScript integration tests: 13/13 PASS.
- Python snapshot-validation tests: 11/11 PASS.
- Autonomous AI Workbench full unit/safety suite: 295/295 PASS after correcting Director/Resume Engine timer telemetry.
- Partner/CORS check from simulated caller origin http://127.0.0.1:8081: PASS. Manifest, network, bridge page, runtime bridge and bridge actions returned HTTP 200. Optional links.json is absent (HTTP 404); the partner checker still reports OK.
- Firefox headless end-to-end browser test: PASS. The page rendered 35 total / 1 verified / 34 unverified metrics, loaded runtime modules, connected to local qwen3:1.7b-tools without an API key, called website_get_opportunities, and answered the count-plus-title-plus-official-URL query correctly.
- Official Cognizant conformance checker v1.0.0: PASS — 25 PASS, 1 WARN, 2 INFO, no FAIL. The only warning is local HTTP; public hosting must use HTTPS. The real external model request was skipped because no paid-provider key was supplied; the scripted model exercised the page. See docs/conformance-results.md.
- The runtime now permits keyless inference only for HTTP loopback Ollama on port 11434 and the /v1 path. It sends no Authorization header to this local endpoint. Remote providers still require their own key.
- The official conformance checker and full Stage 1 browser suite have now passed. The checker was fetched from the official upstream repository and run with Chrome for Testing 157.0.8103.78 and sandbox enabled. The temporary setuid sandbox helper was removed after the run.
- Dashboard maintenance: corrected Director/Resume Engine telemetry to use the actual vesper-agent-director.service and vesper-agent-director.timer; added live status for Opportunity Scout and Dispatch timers; corrected the agent count to seven; removed the stale dashboard claim that signing/submission is already connected.

## Additional bounty screening
- madin-ll/bounty-pipeline-e2e-verify#1 (USD 50): BLOCKED. Multiple competing PRs already implement the same fix; funding and current payout availability are not confirmed.
- tscircuit/schematic-trace-solver#34 (USD 100): INELIGIBLE. A 14 November comment explicitly says the bounty is no longer available.
- No duplicate PRs or bounty claims were made. Full notes are in docs/opportunity-verification-log.md.

## Remaining work
1. Publicly deploy over HTTPS on a zero-cost static host; rerun the official checker against the HTTPS URL.
2. GitHub publication remains outstanding. The owner has authorized acceptance of relevant contest rules; verify entrant eligibility and review the exact terms at registration.
3. Devpost registration/submission remains pending entrant eligibility confirmation, free account registration and the owner-recorded demo.
4. The required demo must be under two minutes, show the working project in a browser and include the entrant explaining it in their own voice. A screen recording with the entrant's own narration is sufficient for the stated voice requirement; no webcam/tripod requirement was found. The entrant must record and upload the video to YouTube.

## Backup and evidence
- Pre-refresh project backup: workspace/runs/open-agentic-hub-refresh-20261220T1635/open-agentic-opportunity-hub-before-refresh.tar.gz.
- SHA-256: 3cc8aa9483ef05ff49d87f75c2c095c977e981f5b55c0302366251ff6bdadece.
- Additional backups before local Ollama and verified-summary changes are in the same run directory, with SHA-256 files.
- Browser chat, trace, screenshot, build checks, JavaScript/Python tests, peer check and hashes are recorded in workspace/runs/open-agentic-hub-refresh-20261220T1635/.


## Validation refresh — 21 December 2026
- Public snapshot refreshed from the Workbench database: 52 records, 1 verified open zero-fee opportunity, 51 unverified discoveries.
- Network builder consistency check: PASS.
- JavaScript integration tests: 13/13 PASS.
- Python snapshot tests: 11/11 PASS (cache disabled; no cache permission warning).
- Local preview: HTTP 200.
- Deadline Desk peer compatibility check: PASS for reachability; checker warns that the peer exposes its own MCP endpoint without a peer-side consent card. Our front agent still gates calls behind the visitor consent card; do not bypass that gate.
- No public deployment, GitHub publication, registration or submission was performed.
