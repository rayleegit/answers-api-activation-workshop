# You.com Review Package

## Executive Summary

The updated workshop is a focused You.com + Hermes build session:

```text
You.com grounds the workflow.
Hermes governs and packages it.
Attendees leave with a reusable workflow card and an archetype-specific first run.
```

The client-facing story is broad and practical: source-grounded workflows that can be reused safely across product, engineering, support, sales, founder, and admin contexts.

## Workshop Outcome

Attendees leave with:

- a recurring source-sensitive workflow,
- a source policy,
- a trusted output format,
- a quality scorecard,
- a Hermes workflow card,
- a human review rule,
- an archetype-specific first run,
- and a two-week pilot plan.

## Recommended Live Demo

Use the PM/engineer release-impact workflow:

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

Why this demo:

- It needs fresh sources.
- It benefits from official docs, release notes, and recent trusted references.
- It creates two role-specific outputs from the same source bundle.
- It makes source quality visible.
- It shows why a Draft-first Hermes workflow card matters.
- It avoids making the event feel like a sales/GTM-only workshop.

## API Story

Public wording:
Describe this as a source-grounded workflow built with You.com's public API surface, led by Search API.

Search API:
Source discovery, snippets, metadata, domains, freshness, and raw result control.

Search API + livecrawl:
Discovery plus full page content when the workflow needs deeper context from search results.

Contents API:
Clean extraction from known URLs when the workflow needs page-level detail.

Research API:
Deeper synthesis with citations or structured output when quality matters more than speed.

Finance Research API:
Finance-grounded synthesis for earnings, filings, market data, financial metrics, and finance news.

You.com MCP server:
Agent-ready access to You.com tools inside Hermes, IDEs, and MCP-enabled workflows.

Hermes:
Workflow packaging, owner, trigger, input schema, output schema, source policy, review rules, blocked behavior, audit notes, benchmark checks, and pilot metric.

One-line value add:

```text
You.com gives the workflow an inspectable source layer; Hermes turns that source layer into a reusable governed workflow.
```

## Why Not Just OpenAI

Recommended framing:

```text
OpenAI is the model and answer layer.
You.com is the source API layer.
Hermes is the governed workflow layer.
```

OpenAI web search is strong for fast cited answers and agentic research inside the OpenAI stack. You.com is the right emphasis for this workshop because the attendee is not only asking for an answer; they are building a repeatable workflow with explicit source discovery, source acceptance rules, page extraction, finance-specific research when relevant, MCP access, and Hermes governance.

Two demos make this concrete:

| Demo | OpenAI-only path | You.com + Hermes value |
| --- | --- | --- |
| Product / engineering release-impact workflow | Fast cited answer about what changed. | Inspect source candidates, require official docs, reject weak sources, read known release pages, and save the policy in Hermes. |
| Sales / CS / founder finance-heavy meeting brief | Fast cited summary for a public company or market question. | Route financial evidence to Finance Research, separate public narrative from finance-specific evidence, and require review before customer, investor, or board-facing use. |

## Agenda

1. Frame the trust job: answer, evidence, reuse, governance.
2. Map the You.com source layer.
3. Build the trusted output with citations and role-specific formatting.
4. Map the workflow to archetype-specific first runs.
5. Score correctness, citation support, freshness, latency, formatting, and failure handling.
6. Package the workflow in Hermes.
7. Define the pilot and review rule.

## Archetype Conversion Paths

| Archetype | First useful workflow | Why it converts |
| --- | --- | --- |
| Product | Release-impact or market/customer signal brief | Turns current sources into decision support. |
| Engineer / Solutions | Technical change or vendor-readiness brief | Cuts research time before implementation decisions. |
| Support / DevRel | Trusted answer brief | Produces sourced answers with clear uncertainty. |
| Sales / AE | Account action brief | Better outbound and discovery relevance. |
| Customer Success | Renewal or expansion risk brief | Reduces blind spots before QBRs and escalations. |
| Founder | Investor, partner, or target-customer brief | Immediate meeting-prep value. |
| RevOps / GTM Ops | Standardized account research workflow | Makes account prep consistent across a team. |
| Partnerships | Partner fit brief | Speeds up partner qualification. |
| AI Platform / Admin | Governed workflow pilot | Shows permissions, review gates, and auditability. |

## Demo Cards To Include

Each archetype should have a short demo card with:

- demo question,
- inputs,
- You.com API path,
- output format,
- Hermes workflow rule,
- pilot metric,
- and conversion moment.

Recommended demo set:

| Archetype | Demo question | Primary API emphasis |
| --- | --- | --- |
| Product | What changed in the latest release, who is affected, and what should PMs and engineers do next? | Search, Contents, Research |
| Engineer / Solutions | Is this vendor/tool ready for our use case, and what risks should we test first? | Search, Contents, MCP |
| Support / DevRel | What is the safest sourced answer to this customer/developer question? | Search, Contents, Research |
| Sales / AE | What recent signals matter before the next account conversation? | Search, Contents, Finance Research where relevant |
| Customer Success | What renewal risk or expansion signals should we review before the QBR? | Search, Research, Finance Research where relevant |
| Founder | What should I know before this investor, partner, or target-customer meeting? | Search, Contents, Research |
| RevOps / GTM Ops | How should our team standardize account research before pipeline review? | Search, MCP, Hermes governance |
| Partnerships | Is this company a strong partner candidate? | Search, Contents, Research |
| AI Platform / Admin | Is this workflow safe enough for a two-week pilot? | MCP, source controls, Hermes governance |

## Decision Requests For You.com

1. Confirm the preferred public wording for Search API, Contents, Research, Finance Research, and MCP.
2. Confirm whether Search API should be positioned as the primary entry point for the live demo.
3. Confirm which supporting APIs to show live: livecrawl, Contents, Research, Finance Research, and MCP.
4. Confirm whether the PM/engineer release-impact demo is the right default.
5. Confirm which archetype paths are most attractive for this audience.
6. Confirm what source-quality or benchmark claims are safe to make live.
7. Confirm whether Hermes should be named in the event title or kept in the description.
8. Confirm the API credits or test access needed for the demo.

## What We Removed

Removed from the main event narrative:

- broad integration menus,
- unrelated automation paths,
- extra build/deployment tracks,
- research sidebars.

This keeps the workshop focused while preserving the strongest actionable use cases by archetype.

## Sendable Blurb

The workshop is a focused You.com + Hermes build session around governed, source-grounded workflows. The live demo shows how You.com Search, livecrawl, Contents, Research, Finance Research where relevant, and MCP create an inspectable source layer for a PM/engineer release-impact workflow; Hermes then packages the pattern with owner, trigger, source policy, output schema, review rule, benchmark checks, and a two-week pilot plan. The event is positioned to attract product, engineering, support/devrel, founder, GTM, and AI platform audiences.
