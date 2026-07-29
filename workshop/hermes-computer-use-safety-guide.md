# Hermes Computer Use Safety Guide

## Workshop Position

Computer-use access is not required for this workshop.

The default workshop path is:

```text
You.com Search / Contents / Research
-> source-backed workflow output
-> Hermes workflow card
-> human-reviewed next step
```

Treat Hermes computer use as an advanced, optional, supervised execution mode. It should only be used when the You.com API workflow and a sandboxed Hermes run cannot accomplish the job safely.

## Why Attendees Will Be Skeptical

Work laptops often contain sensitive surfaces:

- Email, calendar, Slack, docs, CRM, tickets, and customer records.
- Browser sessions, SSO, cookies, password managers, and 2FA prompts.
- Local files, downloads, screenshots, notifications, and internal tools.
- Production admin panels and systems of record.

That skepticism is valid. The workshop should never imply that attendees need to grant broad desktop control to participate.

## Permission Ladder

Use the lowest level that accomplishes the workflow.

```text
Level 0:
No computer use. Use You.com APIs, copied source URLs, and Hermes workflow cards.

Level 1:
Public-web only. Agent reads public sources through You.com Search, Contents, or Research.

Level 2:
Sandbox browser or demo account. No work SSO, no customer data, no production systems.

Level 3:
Draft-only Hermes run. Output is a proposed next step, not a send/write.

Level 4:
Supervised computer use in a sandbox environment. Human watches every step and approves.

Level 5:
Work-laptop or production-system computer use. Only after IT/security approval, scoped access, logging, and revocation plan.
```

For the workshop, stay at Levels 0-3 unless a participant's organization has already approved a stronger setup.

## Do's

- Do state clearly that broad work-laptop access is optional and not needed for the workshop.
- Do use You.com APIs and Hermes workflow cards before considering computer use.
- Do use a sandbox browser profile, demo account, or disposable environment for any live agent action.
- Do close sensitive apps, tabs, notifications, password managers, and internal tools before any supervised demo.
- Do define the exact task, allowed apps, allowed domains, and stop condition before the agent starts.
- Do keep external actions read-only or draft-only until a human approves.
- Do require human confirmation before sending, posting, creating, updating, deleting, or changing permissions.
- Do use least-privilege credentials and separate workshop/demo accounts.
- Do avoid exposing secrets, API keys, customer data, private roadmaps, contracts, or production admin screens.
- Do log the source URLs, proposed action, reviewer, and approval decision for team pilots.
- Do revoke temporary sessions, tokens, permissions, and connected accounts after the demo or pilot.
- Do ask attendees to follow their company IT, security, legal, and data-handling policies.

## Don'ts

- Do not ask attendees to enable broad computer control on a work laptop during the live workshop.
- Do not ask anyone to bypass company policy, IT approval, MDM controls, or security review.
- Do not use real customer data, private email, CRM records, ticketing queues, or production admin panels in a public workshop demo.
- Do not let an agent interact with password managers, SSO flows, 2FA prompts, private files, downloads, or internal dashboards.
- Do not let computer use run unattended.
- Do not let the agent send messages, post publicly, create tickets, update CRM records, change docs, or modify production systems without explicit human approval.
- Do not rely on hidden UI state as the source of truth when an API, log, or structured response is available.
- Do not keep broad sessions, cookies, or connected accounts active after the workshop.
- Do not position computer use as the safest first path when a You.com API workflow can do the job.

## Safer Demo Setups

Preferred workshop demo:

```text
You.com Search API retrieves public source candidates.
Hermes workflow card defines inputs, source policy, review rules, and pilot metric.
Hermes produces a proposed brief, answer, checklist, or next-step recommendation.
Human reviews before anything is sent, posted, created, updated, or shared.
```

Acceptable computer-use demo:

```text
Sandbox browser profile.
Demo account only.
Public docs or test project only.
No work SSO.
No customer data.
No production systems.
Human watching the whole run.
Draft-only output.
```

Avoid in workshop:

```text
Live work email.
Live CRM.
Live customer tickets.
Production admin console.
Private docs.
Password manager.
Local filesystem browsing.
Unattended operation.
```

## Hermes Workflow Card Fields

Add these fields when a team considers computer use:

```text
Computer use required:

Why the You.com API + Hermes workflow card is insufficient:

Approved environment:

Allowed apps or domains:

Blocked apps or domains:

Allowed data:

Data off-limits:

Permission level:

Human supervision rule:

Actions requiring approval:

Logging/audit owner:

Revocation plan:

Security/IT approval owner:
```

## Facilitator Script

Use this language when introducing Hermes:

```text
You do not need to give Hermes broad computer-use access today. For this workshop, we will use You.com APIs for source grounding, then package the workflow with Hermes governance. If your team later wants computer use, treat it as an optional execution mode: sandbox first, demo accounts first, draft-only first, and work-laptop access only after your company's security process approves it.
```

If an attendee asks whether they should enable computer use during the session:

```text
For this workshop, no. Build the workflow card first. If computer use is genuinely needed later, we will scope the environment, data boundaries, allowed apps, approval steps, and revocation plan before turning anything on.
```

## Good First Pilot

```text
Use case:
Release-impact brief, trusted answer brief, account action brief, or another archetype-specific workflow.

Environment:
Public company pages, public news, public product pages, and public investor or market context.

Tools:
You.com Search, Contents, Research, Hermes workflow card.

Computer use:
Not required.

Approval:
Human approves before issue creation, Slack post, customer reply, CRM update, or docs change.
```

## Red Flags

Pause the workflow if:

- The agent asks for broad accessibility, screen, or filesystem access without a narrow reason.
- The task can be done through the You.com API workflow instead.
- The next step touches customer data, credentials, production systems, or private communications.
- The agent cannot explain what it is about to do.
- There is no human review rule.
- There is no revocation plan.
