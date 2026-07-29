# Run Of Show

## Purpose

Run a practical workshop that turns You.com source grounding into a governed Hermes workflow attendees can reuse after the session.

The session should feel like a build session, not a product webinar.

## Core Story

```text
Recurring question
-> You.com source layer
-> cited answer or brief
-> quality score
-> Hermes workflow card
-> archetype-specific first run
-> two-week team pilot
```

You.com handles live source discovery and evidence. Hermes handles reuse, permissions, review rules, and workflow governance.

## Recommended Length

60 minutes.

Use 75 minutes if you want live attendee work time or office hours.

## Default Demo

Use the PM/engineer release-impact workflow as the live demo:

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

Why this works:

- It requires fresh source discovery.
- It rewards official announcements, docs, release metadata, and reputable migration analysis.
- It makes the difference between raw search results, extracted page context, and synthesized answers easy to see.
- It naturally splits the same source bundle into PM and engineering outputs.
- It creates a real review moment around performance claims, compatibility, defaults, deprecations, and rollout timing.
- It generalizes cleanly to sales, support, founder, product, and admin workflows.

## Agenda

### 0:00-0:05 - Frame The Trust Job

Opening line:

```text
Today we are not trying to get one impressive AI answer. We are building a workflow a teammate can rerun, an admin can govern, and a team can pilot.
```

Cover:

- Source-grounded answers are useful.
- Reusable governed workflows are more valuable.
- You.com is the evidence layer.
- Hermes is the governed workflow layer.
- The attendee artifact is a Hermes workflow card.
- OpenAI is still useful as a reasoning and answer-generation layer; You.com is included because the workshop needs the source layer to be explicit and governable.

### 0:05-0:15 - Walk The You.com APIs

Use the release-impact demo question.

Show:

- Search API for current source candidates, snippets, URLs, domains, and freshness.
- Search API with livecrawl when you want source discovery and page content together.
- Contents for clean page text from selected URLs.
- Research for multi-source synthesis with citations when the workflow needs reasoning.
- Finance Research for finance-heavy workflows such as public-company account research, investor prep, earnings analysis, or renewal risk.
- You.com MCP when the same tools should be available inside Hermes or another agent surface.

Presenter line:

```text
We run the APIs manually first so you can inspect the evidence. Hermes can then package the same chain as a repeatable workflow.
```

Positioning line:

```text
Search API is the entry point. livecrawl adds page content to search results, Contents reads selected URLs, Research synthesizes cited answers, Finance Research handles financial questions, and MCP brings those tools into agent workflows.
```

Suggested query:

```text
TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact
```

Governance points to call out:

- `include_domains`, `boost_domains`, `freshness`, and source counts are workflow controls, not just search tweaks.
- Search with livecrawl is useful when source discovery and full page content should happen together.
- Contents is for known URLs you want to inspect carefully.
- Research is for synthesis, not for hiding the source layer.
- Finance Research is for finance-specific synthesis, not generic account summaries.
- MCP is the easiest way to make You.com tools available inside agent workflows while preserving a narrow tool surface.
- Compatibility and migration caveats should trigger human review before a team changes build tooling or customer-facing guidance.

OpenAI comparison line:

```text
OpenAI can produce a strong cited answer with web search. We add You.com when we need to inspect the source candidates, apply domain and freshness policy, read selected URLs, route finance-heavy questions, and save those source rules into Hermes.
```

### 0:15-0:28 - Build The Trusted Output

Walk through the output shape:

```text
Short answer
What changed
Who is affected
PM brief
Engineering checklist
Claims And Sources
Freshness note
Uncertainty note
Follow-up questions
```

Facilitator point:

```text
The source layer is shared. The output format changes by user.
```

Comparison demo:

```text
Show the difference between a polished final answer and a reusable source bundle. The You.com moment is when attendees can see which sources were found, which were rejected, and which policy Hermes will preserve for the next run.
```

### 0:28-0:36 - Map To Archetype Use Cases

Ask attendees to choose one path:

```text
Product -> release-impact brief or market/customer signal brief.
Engineer / solutions -> technical change or vendor-readiness brief.
Support / devrel -> trusted answer brief.
Sales -> account action brief.
CS -> renewal or expansion risk brief.
Founder -> investor, partner, or target-customer brief.
RevOps -> standardized account research workflow.
Partnerships -> partner fit brief.
AI platform / admin -> governed workflow pilot.
```

Use the demo cards in `workshop/archetype-demo-cards.md`.

For each archetype, show:

- the demo question,
- required inputs,
- You.com APIs used,
- trusted output format,
- Hermes review rule,
- and pilot metric.

Prompt:

```text
What recurring question changes often enough that your team should stop answering it from memory?
```

### 0:36-0:45 - Score Trust And Failure Handling

Use the quality scorecard:

- Correctness.
- Citation support.
- Source freshness.
- Official or preferred-domain coverage.
- Latency.
- Formatting.
- Failure handling.
- Human review fit.

Ask:

```text
Would you let a teammate reuse this workflow without you watching? If not, what rule is missing?
```

### 0:45-0:54 - Package The Hermes Workflow

Fill the Hermes workflow card live:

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

Minimum success before attendees leave:

- Workflow card has an owner, trigger, inputs, source policy, review rule, and pilot metric.
- Output format is defined.
- Claims & Sources requires real URLs.
- Review status defaults to Draft.
- No auto-send or automatic system writeback is allowed.

Safety line:

```text
Hermes computer use is not required for this workshop. Start with APIs, sandbox accounts, read-only or draft-only behavior, and human review before external action.
```

### 0:54-1:00 - Close With First Run

Have attendees choose:

- one workflow they will run this week,
- one source policy,
- one review rule,
- one success metric,
- one date to review results.

Close:

```text
Before you leave, choose the workflow you would actually run this week and write the review rule that keeps it safe.
```

Follow-up paths:

- Help me finish my Hermes workflow card.
- Help me test my You.com source policy.
- Help me adapt the release-impact demo to my workflow.
- Help me design a two-week pilot.

## Facilitator Checklist

Before the workshop:

- Prepare You.com API examples for the release-impact demo.
- Prepare one short demo card for each audience segment you expect in the room.
- Prepare one saved API response in case live calls fail.
- Prepare the answer quality scorecard.
- Prepare the Hermes workflow card template.
- Prepare the archetype use-case map.
- Prepare the You.com API value-add explanation.
- Prepare the You.com vs OpenAI comparison examples.
- Prepare the Hermes computer-use safety talking points.
- Decide whether attendees will run Hermes live or complete the workflow card only.

During the workshop:

- Keep the story focused on You.com + Hermes.
- Do not drift into broad integration menus.
- Ask attendees to write a real workflow card.
- Capture setup blockers.
- End with a first-run commitment.

After the workshop:

- Send the workflow card template.
- Send the scorecard.
- Send the archetype use-case map.
- Send the archetype demo cards.
- Send the You.com vs OpenAI demo examples.
- Offer office hours for source policy and Hermes workflow review.
- Route product feedback to You.com.
- Route Hermes governance questions to the Hermes owner or partner contact.
