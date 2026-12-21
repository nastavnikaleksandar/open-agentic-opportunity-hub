# Open Agentic Web Challenge — Submission Preparation

Prepared: 2026-12-21  
Status: Local preparation only; not registered, deployed, or submitted.

## Official event facts

- Event: Open Agentic Web Challenge, hosted by Cognizant on Devpost.
- Submission deadline: 2027-01-11 08:00 Pacific Time / 16:00 UTC.
- No purchase or payment is necessary to enter or win.
- Individuals must be at least the age of majority where they reside. The official rules exclude certain jurisdictions and sanctioned locations; eligibility must be checked against the entrant's actual residency and status.
- Project must be original, owned by the entrant, and either created during the submission period or significantly updated after it began on 2026-11-11.
- Project must be publicly accessible, browser-functional, free for judging/testing through the judging period, and in English (or accompanied by English translations).
- Required public website contents: a conforming JSON agent-network description, a browser runtime, and an interface for users/agents. LLM/key configuration is optional. The network should interact with its website and may interact with or be called by other agentic websites.
- Required Devpost materials: public website URL, English project description, one or more screenshots, and a public YouTube demo under two minutes. The video must show the project running in a browser and include the entrant explaining it in their own voice; an AI-generated explanation does not satisfy this requirement.
- Judging period ends 2027-01-18. The project must remain available free of charge for testing through that period.

Official sources:
- Rules: https://cognizant-agenticweb.devpost.com/rules
- Event page: https://cognizant-agenticweb.devpost.com/
- Specification repository: https://github.com/cognizant-ai-labs/agentic-web

## Project fit — Open Agentic Opportunity Hub

The current local project is intended as an open opportunity-discovery and deadline-monitoring website with:
- a public opportunity snapshot and filtering interface;
- an agent network manifest and network descriptor;
- a browser runtime and user-facing assistant panel;
- user-controlled LLM configuration (BYOK/local model path);
- consent-gated calls to a peer agentic website;
- visible opportunity status, source, deadline, and confidence/verification distinction.

The project has been locally tested. The static staging bundle contains 57 files and is approximately 544 KB compressed. Local HTTP smoke tests returned HTTP 200 for the root page, manifests, network descriptor, data snapshot, runtime, bridge, and .well-known metadata.

## Remaining gates before a valid submission

1. Re-check the latest official specification and compare every required field/route against the deployed site.
2. Confirm the entrant's Devpost account, age-of-majority eligibility, residency, and ownership/authority to submit the project.
3. Publish a public repository under the entrant's account with an OSI-approved license and a clean, reproducible commit.
4. Deploy the site to a stable public HTTPS URL. The judges must be able to use it without payment or login.
5. Test the deployed website from a clean browser profile and from an external network; verify every manifest/runtime/data URL and the agent interaction path.
6. Capture clear screenshots of the live site.
7. Record a human-narrated browser demo (maximum 1:59) and upload it publicly to YouTube. Do not use AI-generated narration or copyrighted music/trademarks without permission.
8. Complete the Devpost submission form in English and submit before the deadline.
9. Keep the website online and free to test through 2027-01-18.

## Draft project description

**Open Agentic Opportunity Hub** is an open, browser-based opportunity discovery hub that helps people and AI agents find relevant work, inspect its requirements, and track deadlines without hiding uncertainty. It exposes a machine-readable agent network and a browser runtime alongside a human-facing interface. The hub distinguishes verified opportunities from unverified listings, surfaces source and deadline context, and supports user-controlled model configuration. Its peer-agent workflow is consent-gated: users can inspect a proposed external interaction before allowing the local agent to call another agentic website. The goal is to make opportunity discovery more transparent, interoperable, and accountable while keeping control with the user.

## Human demo script (target: 1 minute 35 seconds)

"Hello, I'm demonstrating Open Agentic Opportunity Hub.

This project helps people and AI agents discover opportunities and understand which listings are actually verified, what they require, and when they close.

Here is the opportunity board. I can filter the snapshot and inspect an opportunity's source, deadline, and verification status. The distinction matters: an unverified listing is never presented as confirmed work.

The site also publishes a machine-readable agent-network description and a browser runtime. That lets another compatible agent inspect the network's capabilities instead of relying only on a human-readable page.

The assistant panel can use a model configured by the user, including a local model where available. Before the agent contacts another agentic website, it shows the proposed interaction and waits for the user's consent.

The purpose is simple: make opportunity discovery more open and useful, while keeping sources, uncertainty, and user control visible. Thank you."

## Current operational state

- Local tests: JavaScript integration 13/13 PASS; Python snapshot tests 11/11 PASS.
- Static deployment archive prepared at `workspace/runs/open-agentic-hub-deploy-20261221/open-agentic-opportunity-hub-static.zip`.
- No public deployment, repository publication, Devpost registration, video upload, or submission has been performed.
- GitHub CLI was previously unauthenticated. Do not assume repository creation/push is available until the account connection is verified.
- Browser-based Cloudflare deployment through TinyFish is metered; do not use it if it would incur a charge. Prefer a free deployment route with no paid usage.
