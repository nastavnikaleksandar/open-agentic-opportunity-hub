# Local setup

## Requirements
- Node.js 22+
- Python 3.11+
- Ollama (optional, for free local inference)

## Build and run
From the project root:

```bash
node scripts/build_network.mjs opportunity_hub.hocon --manifest agent-manifest.json --check
node scripts/serve_site.mjs . --host 127.0.0.1 --port 8080
node --test tests/*.test.mjs
python3 -m unittest discover -s tests -p 'test_*.py' -v
```

Open `http://127.0.0.1:8080/`. The current local instance already uses this port.

## Local model
- OpenAI-compatible base URL: `http://127.0.0.1:11434/v1`
- Model: `qwen3:1.7b-tools`
- Placeholder token: `ollama-local` (not a secret; Ollama ignores it).
- `OLLAMA_ORIGINS` is restricted to `http://127.0.0.1:8080`. Do not broaden it to `*`.

## Refresh market data

```bash
python3 scripts/export_public_snapshot.py --db ../autonomous-ai-workbench/data/workbench.sqlite3 --out data/opportunities.json
node scripts/build_network.mjs opportunity_hub.hocon --manifest agent-manifest.json
```

Review the snapshot diff before publishing. Unknown fees and unverified discoveries must remain blocked.
