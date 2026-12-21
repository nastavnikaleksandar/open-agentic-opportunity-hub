# Official Open Agentic Web conformance results

Checked: 20 December 2026
Target: local preview at http://127.0.0.1:8080/
Official checker: Cognizant AI Lab conformance/check_site.mjs, version 1.0.0
Browser: Google Chrome for Testing 157.0.8103.78, headless, sandbox enabled
Profile: Open Agentic Web MVP 0.3 (the challenge rules accept profile 0.2 or 0.3).

## Result

PASS — the files and page meet the Stage 1 criteria.

- 25 PASS
- 1 WARN
- 2 INFO
- No FAIL findings.

The single warning is expected for a local test: the preview uses HTTP on loopback. The published site must use HTTPS. The check's page-model request was skipped because no CONFORMANCE_OTARI_API_KEY was set; no paid API was called. The check used its scripted model to exercise the browser runtime and tool path. The other informational result notes that no actions are marked irreversible, so no confirmation prompt was needed.

The checker also confirmed:
- agent-manifest.json is public JSON and has permissive CORS.
- The manifest lists the opportunity_hub network and its OpportunityScout front agent.
- opportunity_hub.network.json is public, parseable, resolved data with CORS.
- Four agents and six site actions are registered and their references resolve.
- No public API key was found in the files read.
- The page runs the published network and calls website_get_opportunities.
- The page asks before contacting Deadline Desk; the scripted visitor declined and the page sent no peer request.
- The visitor's model key was sent only to the model router.
- links.json is not required because there are no named partner links.

## Separate real local-model browser test

Firefox headless loaded the page, connected to local qwen3:1.7b-tools through Ollama at 127.0.0.1:11434/v1 without an API key, and ran the website_get_opportunities action. The final query returned:
- 1 verified open opportunity
- Title: Open Agentic Web Challenge
- Official URL: https://cognizant-agenticweb.devpost.com/

The local model test used no paid provider and no external API key.

## Reproduction

From the agentic-web upstream repository, with a compatible Chrome/Chromium and its sandbox correctly configured:

CHROME_DEVEL_SANDBOX=/path/to/root-owned-4755-chrome-sandbox node conformance/check_site.mjs http://127.0.0.1:8080/ --local-site --chrome /path/to/chrome --timeout 60000 --json

The temporary Chrome sandbox helper used for this check was removed after the run. No persistent privileged helper remains installed.

## Evidence

The machine-readable report and full console log are stored in:
workspace/runs/open-agentic-hub-refresh-20261220T1635/official-conformance.json
workspace/runs/open-agentic-hub-refresh-20261220T1635/official-conformance.log

The exact local browser chat and trace are also stored in the same run directory.
