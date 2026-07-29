# Instructor Guide

## Workshop Title

You.com + Hermes: Build Governed, Source-Grounded Agent Workflows

## Instructor Promise

By the end of the session, each attendee should be able to turn a recurring, source-sensitive question into a reusable workflow using:

- You.com Search API for source discovery,
- livecrawl or Contents when page-level detail matters,
- Research when cited synthesis is needed,
- Finance Research for finance-heavy workflows,
- MCP when the workflow should run inside Hermes or another agent surface,
- Hermes for workflow packaging, review rules, and safe reuse.

## Before You Start

Have these open:

- `outputs/youcom-hermes-workshop-outline.pptx`
- `instructor/live-demo-runbook.md`
- `templates/hermes-release-impact-workflow-creator-prompt.md`
- `templates/hermes-workflow-card-template.md`
- `templates/answer-quality-scorecard.csv`
- `workshop/archetype-demo-cards.md`

Optional:

- A You.com API key or saved API responses.
- A blank document where you can fill the workflow card live.
- A chat or community thread where attendees can post their first workflow.

## Core Teaching Frame

Say this early:

```text
Today we are not trying to get one impressive AI answer. We are building a workflow a teammate can rerun, an admin can govern, and a team can pilot.
```

Then anchor the whole session:

```text
You.com provides the source layer.
Hermes packages and governs the workflow.
The attendee leaves with a reusable workflow card and a first run they can try this week.
```

## 60-Minute Teaching Plan

### 0:00-0:05 - Frame The Trust Job

Use slides 1-2.

Goal:

- Explain why the workshop is about repeatable workflows, not one-off answers.
- Set expectations: attendees will build a workflow card by the end.

Say:

```text
The question is not just "can the model answer?" The question is "can this workflow retrieve current evidence, show sources, follow a source policy, fail safely, and be rerun by someone else?"
```

Checkpoint:

Ask attendees:

```text
What recurring question do you or your team keep answering from memory even though the facts change?
```

### 0:05-0:15 - Explain The You.com API Stack

Use slide 4.

Goal:

- Make Search API the entry point.
- Explain when the other APIs matter.

Teach the API decision rule:

```text
Search API:
Use when you need current source candidates.

Search + livecrawl:
Use when discovery and page content should happen together.

Contents:
Use when you already know the URLs and need clean text.

Research:
Use when multi-source cited synthesis is worth the added depth.

Finance Research:
Use when filings, earnings, equity data, financial metrics, or finance news matter.

MCP:
Use when You.com tools should be available inside Hermes or another agent workflow.
```

Say:

```text
Search API anchors the workflow. The other APIs add depth when the workflow needs more evidence, cleaner extraction, deeper synthesis, finance context, or agent access.
```

### 0:15-0:30 - Run The Flagship Demo

Use slides 3 and 6, then follow `instructor/live-demo-runbook.md`.

Demo question:

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

Goal:

- Show Hermes as the parameter console for topic, audience, source policy, API path, and review rules.
- Show source discovery.
- Show why official sources matter.
- Show how one source bundle becomes two role-specific outputs.

Instructor move:

Start in Hermes, set the parameters, then show the API request those parameters produce. Do not over-explain every API parameter. Keep the demo centered on the workflow:

```text
Question -> Hermes parameters -> source bundle -> trusted output -> review rule -> Hermes workflow card.
```

If Hermes can create workflows from a prompt, use `templates/hermes-release-impact-workflow-creator-prompt.md` as the fast path and treat the workflow card template as a checklist rather than a manual copy-paste exercise.

Checkpoint:

Ask:

```text
Which source would you trust most for this workflow, and which source would you reject?
```

### 0:30-0:38 - Handle The "Why Not Just OpenAI?" Objection

Use slide 8.

Goal:

- Keep the comparison respectful and accurate.
- Show where You.com creates workflow value.

Say:

```text
OpenAI can produce a strong cited answer with web search. We add You.com when we need the source layer itself to be inspectable and governable: source candidates, domain policy, freshness policy, selected URL extraction, finance-specific research, MCP access, and rules Hermes can preserve for the next run.
```

Use two examples:

- Release-impact workflow: official docs, rejected weak sources, reusable source policy.
- Finance-heavy meeting brief: public company signals, Finance Research, human review before external use.

### 0:38-0:45 - Map To Archetype Demo Cards

Use slide 9 and `workshop/archetype-demo-cards.md`.

Goal:

- Help every attendee find a use case that fits their role.

Ask attendees to choose one:

- Product: release-impact or market/customer signal brief.
- Engineering: vendor-readiness or technical change brief.
- Support / DevRel: trusted answer brief.
- Sales / AE: account action brief.
- Customer Success: renewal risk brief.
- Founder: investor, partner, or customer meeting prep.
- RevOps: standardized account research workflow.
- Partnerships: partner fit brief.
- AI Platform / Admin: governed workflow pilot.

Prompt:

```text
Pick the row closest to your job. What is the first real question you would run through this workflow?
```

### 0:45-0:54 - Fill The Hermes Workflow Card

Use slide 7 and `templates/hermes-workflow-card-template.md`.

Goal:

- Turn the demo from "cool output" into an operational workflow.

Fill this live:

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

Minimum viable card:

- owner,
- trigger,
- inputs,
- source policy,
- output format,
- review rule,
- pilot metric.

Safety line:

```text
Hermes computer use is not required for this workshop. Start with APIs, sandbox accounts, read-only or draft-only behavior, and human review before external action.
```

### 0:54-1:00 - Close With A First Run

Use slide 10.

Goal:

- Make each attendee commit to one concrete next action.

Ask attendees to write:

```text
This week I will run:

My review rule is:

My success metric is:

I will review results on:
```

Close:

```text
The workshop is successful when each person leaves with one workflow they can run safely, not when the demo produces one polished answer.
```

## 75-Minute Version

Add 15 minutes after the flagship demo:

- 5 minutes: attendees choose archetype card.
- 5 minutes: attendees fill their first workflow card.
- 5 minutes: pair-share or live review of two cards.

## Common Instructor Traps

Avoid:

- Turning the session into an API catalog.
- Running every archetype demo live.
- Over-centering account research.
- Letting the workshop become a generic AI-search comparison.
- Suggesting broad computer-use access is required.
- Letting outputs skip sources, uncertainty, or review status.

Do:

- Keep Search API central.
- Show sources before final output.
- Ask which sources should be trusted or rejected.
- Force a review rule.
- End with a two-week pilot metric.

## Fallback If Live APIs Fail

Say:

```text
The workflow still matters even if the live call fails. We will use a saved source bundle and focus on the decisions: which sources are acceptable, what the output should look like, and what Hermes should preserve for reuse.
```

Then continue with:

- a saved source list,
- the trusted output template,
- the Hermes workflow card,
- and the quality scorecard.
