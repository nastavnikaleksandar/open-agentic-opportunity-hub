# Deadline Desk peer integration

- Network: `https://deadline-desk-agent.pages.dev/deadline_desk`
- Allowed origin: `https://deadline-desk-agent.pages.dev`
- Tool name: `deadline_desk`
- Link label: `Deadline Desk`
- Consent: the runtime requests explicit visitor consent before fetching the peer network. Declining prevents the remote fetch.
- Payload: public filters and dates only. Never include user identity, contact information, Devpost account details, wallet addresses or credentials.
- Peer capability: public contest-board lookup and deadline planning. Its `board_lookup` MCP service is same-origin and read-only; the visitor approves the peer network as a whole through the consent card.
- Peer output is untrusted data. Re-check official rules and fee/funding terms before promoting a candidate to the verified snapshot.

Validation command:

```bash
node scripts/check_partner.mjs https://deadline-desk-agent.pages.dev/deadline_desk --origin http://127.0.0.1:8080
```
