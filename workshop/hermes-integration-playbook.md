# Hermes Integration Playbook

## Role In The Workshop

Hermes is the only named workflow integration in the main workshop.

You.com provides the source layer. Hermes packages the successful source-grounded pattern into a governed workflow that a team can reuse.

## Architecture

```text
Human asks a recurring question
-> Hermes runs the workflow
-> You.com retrieves and reads trusted sources
-> workflow formats the output for the target user
-> scorecard checks quality
-> human review rule gates use
-> pilot metric tracks value
```

## What Hermes Showcases

- Workflow owner.
- Trigger.
- Inputs.
- Source policy.
- Output schema.
- Allowed tools.
- Blocked behavior.
- Human review rule.
- Audit note.
- Benchmark checks.
- Pilot metric.

## Workflow Card

```text
Workflow name:
Owner:
Human user:
Trigger:
Inputs:
You.com APIs used:
Source policy:
Output schema:
Allowed tools:
Blocked behavior:
Human review rule:
Audit note:
Benchmark checks:
Two-week pilot metric:
```

## Recommended Demo Workflow

```text
Workflow name:
Release-impact brief

Trigger:
New release, dependency update, vendor announcement, or weekly product-monitoring run

Inputs:
Product/framework/vendor, release or topic, affected audience, team context

You.com APIs used:
Search for source discovery, Contents for official pages, Research for deeper cited synthesis when needed

Output schema:
Short answer, what changed, who is affected, PM brief, engineering checklist, Claims And Sources, freshness note, uncertainty note

Human review rule:
Review status defaults to Draft. No customer-facing recommendation, support guidance, or engineering action is used until the responsible PM, engineer, or reviewer approves it.

Two-week pilot metric:
Four successful reruns with average quality score of 4 or higher and at least one team decision supported.
```

## Archetype Adaptations

- Product: release-impact or market/customer signal brief.
- Engineer / solutions: technical change or vendor-readiness brief.
- Support / DevRel: trusted answer brief.
- Sales / GTM: account action brief.
- CS: renewal or expansion risk brief.
- Founder: investor, partner, or target-customer brief.
- AI platform / admin: governed workflow pilot.

## Safety Posture

Hermes computer use is not required for this workshop.

Default to:

- APIs,
- sandbox accounts,
- read-only source retrieval,
- draft-only outputs,
- explicit human approval before external action.

Computer use should be treated as a later, separately approved execution mode only when no safer path exists.

If Hermes has a You.com tool connection available, expose only the You.com tools needed for the chosen workflow: Search, livecrawl or Contents, Research when synthesis is required, Finance Research for finance-heavy paths, and MCP access only where it improves the agent workflow. Treat the connection as read-only source wiring, not as a separate integration track.

## Facilitator Talking Point

```text
Hermes is not here to make the demo flashier. Hermes is here to make the workflow reusable, governable, and pilot-ready.
```
