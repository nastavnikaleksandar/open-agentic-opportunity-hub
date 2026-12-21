# Open Opportunity Hub — Devpost project description (draft)

> Draft for owner review. Update the live URL, screenshots and demo link only after a public deployment has been verified. No Devpost registration or submission has been made.

## One-line summary

A browser-native, privacy-first agent network that helps people discover bounties and hackathons, verify the real rules, and avoid hidden fees or unsafe commitments before they spend time or money.

## The problem

Opportunity listings are scattered across platforms and feeds. A large reward can hide an entry fee, required deposits, closed submission windows, user-funded escrow, or unclear payout conditions. Discovery feeds can also contain stale or unverified information. People need more than another search box: they need a transparent way to separate verified opportunities from leads that still require investigation.

## The solution

Open Opportunity Hub combines a public opportunity snapshot with a portable, browser-running agent network. It keeps verified opportunities separate from unverified discoveries, evaluates eligibility using official requirements, and prepares a checklist without applying or submitting on the visitor's behalf.

The site publishes a standard agent manifest and a resolved JSON network definition. Its runtime runs in the visitor's browser, and visitors can choose their own compatible model router. The default development setup uses local Ollama, so a paid inference API is not required.

## The agent network

- **OpportunityScout** finds and compares opportunities using the site's public data and source metadata. It can consult another agentic website, Deadline Desk, only after the visitor approves a consent card.
- **EligibilityAnalyst** checks official rules, deadlines, account prerequisites, entry fees, funding requirements and whether submissions are still open.
- **SubmissionPlanner** prepares a structured, read-only checklist. It cannot apply, upload or submit.
- **WalletMonitor** can read SOL and USDC balances for a public Solana address only. It never receives a private key or seed phrase and cannot sign or transfer funds.

The site registers six typed website actions. All local actions are read-only. The public bridge shares only three public opportunity-read actions; it does not expose wallet queries or submission preparation to peer sites.

## Interoperability and user control

The network is published as data, not executable agent code. The browser runtime loads the manifest and network JSON, runs the agents on the visitor's selected model, and presents an explicit consent card before contacting the Deadline Desk peer. Only public search filters are sent to that peer. The visitor's model key is not sent to the peer network.

## Safety and privacy

- Unknown entry fees are never treated as zero.
- Unverified discoveries are not promoted to verified/open opportunities.
- Official closed status overrides stale listing flags.
- The assistant prepares drafts only; it cannot create accounts, apply, upload, submit, claim rewards, sign messages, transfer funds or spend.
- Wallet monitoring is read-only and accepts public addresses only.
- Peer calls require visitor consent and use a closed origin allowlist.
- The public network definition contains no secrets or private user data.

## Technology

Standard HTML, CSS, JavaScript and JSON; a browser-based multi-agent runtime adapted from Cognizant AI Lab's Apache-2.0 open-agentic-web project; typed website actions; a static opportunity snapshot; local Python validation and data-export tools; and Ollama for local model inference.

## Intended impact

The Hub makes opportunity research more explainable and less risky. It gives people a reusable way to inspect where a listing came from, what remains unverified, and why an opportunity is or is not eligible before committing resources. Its public read-only agent bridge also lets other compatible sites reuse verified opportunity data without gaining access to visitor accounts or wallets.

## Current implementation status

The local build has four agents, six read-only website actions, a consent-gated peer connection, a 35-record snapshot with one verified open opportunity and 34 unverified discoveries, a compact exact-title summary for verified open listings, and passing local network-builder, 13 JavaScript, 11 Python and peer/CORS checks. The browser runtime connects to local Ollama on loopback without an API key. The local site has not yet been publicly deployed. A public URL, final screenshots and the required entrant-voiced demo must be added after deployment and owner review.

## Open-source licensing

The project and adapted runtime are distributed under Apache License 2.0. The runtime's upstream attribution and license notices are retained.
