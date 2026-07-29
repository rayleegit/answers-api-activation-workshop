# You.com + Hermes Workshop: Activation Package

This repo contains the workshop content, attendee tutorial, benchmark assets, and follow-up materials for:

You.com Search API + Hermes: Build Governed, Source-Grounded Agent Workflows

Luma: https://luma.com/osey7rhj

## Workshop Goal

Help builders turn a recurring, source-sensitive task into a reusable workflow that is grounded in current sources, easy for a teammate to run, and governed enough for a team pilot.

Attendees should leave with:

1. A trusted source-grounded workflow pattern using You.com Search API, livecrawl, Contents, Research, Finance Research where relevant, and MCP.
2. A Hermes workflow card that defines owner, trigger, inputs, output schema, source policy, review rules, and pilot metrics.
3. A lightweight scorecard for source quality, citation support, freshness, latency, and failure handling.
4. A safe rollout plan that avoids broad computer-use access by default.
5. One concrete archetype demo path they can run after the workshop.

## Core Promise

Build a governed workflow that turns a changing question into:

- a source-backed answer or brief,
- visible evidence,
- an uncertainty and freshness note,
- a role-specific output,
- a Hermes workflow card,
- and a two-week pilot plan.

The workshop is intentionally focused. You.com is the source layer. Hermes is the workflow and governance layer. The live build should showcase one flagship workflow, then use archetype paths to help each attendee pick their own first use case.

## Default Demo

Use this flagship question:

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

Why this works:

- It needs fresh source discovery.
- It benefits from official announcement posts, release notes, docs, package metadata, and reputable migration analysis.
- It naturally splits one source bundle into two role-specific outputs.
- It demonstrates why source evidence, output schema, and review rules matter.
- It has concrete benefits and caveats: native compiler speedups are attractive, while defaults, deprecations, and API rollout timing require review.
- It can become a reusable Hermes workflow rather than a one-off prompt.

The same pattern adapts across product, engineering, support, GTM, founder, partnerships, and admin workflows.

## You.com API Story

Public You.com docs currently describe Web Search, Contents, Research, Finance Research, and the You.com MCP server. Position the workshop around Search API as the entry point for source-grounded workflows, with the rest of the APIs adding depth when the use case calls for it.

Use this decision rule:

- Search API: discover current source candidates, snippets, URLs, domains, and freshness.
- Search API + livecrawl: discover sources and retrieve full page content in one pass.
- Contents API: read known URLs as clean Markdown or HTML.
- Research API: synthesize multi-source answers with citations or structured output.
- Finance Research API: answer finance-heavy questions grounded in filings, earnings, market data, and financial news.
- You.com MCP server: expose You.com tools inside Hermes, IDEs, and other MCP-enabled agent surfaces.

The value add is not just a better paragraph. It is an inspectable source layer that a workflow can constrain, score, audit, and reuse.

## Why Not Just OpenAI

Do not position this as a zero-sum provider comparison. OpenAI is excellent for reasoning, generation, tool orchestration, and final answer UX. You.com is valuable when the workshop needs to make the source layer explicit:

- source candidates before answer generation,
- accepted and rejected sources,
- domain and freshness policy,
- full page extraction from known URLs,
- finance-specific research,
- MCP access for agent workflows,
- and source rules that can be saved into a Hermes workflow card.

Use two concrete demos to make this real:

- Product / engineering release-impact workflow.
- Sales / CS / founder finance-heavy meeting brief.

## Highest-Value Use Cases

Use these as conversion paths after the live demo:

- Product: release-impact brief or market/customer signal brief.
- Engineering / solutions: technical change or vendor-readiness brief.
- Support / DevRel: trusted answer brief for recurring customer or developer questions.
- Sales / GTM: account action brief before outbound, discovery, renewal, or expansion.
- Customer Success: renewal or expansion risk brief.
- Founder: investor, partner, or target-customer brief.
- RevOps / GTM Ops: standardized account research workflow.
- Partnerships: partner fit brief.
- AI Platform / Admin: governed workflow pilot with permissions, review gates, and audit notes.

## Repo Map

- [instructor/README.md](instructor/README.md): start here for instructor-facing teaching materials.
- [instructor/instructor-guide.md](instructor/instructor-guide.md): minute-by-minute teaching script.
- [instructor/slide-by-slide-notes.md](instructor/slide-by-slide-notes.md): speaker notes for the deck.
- [instructor/live-demo-runbook.md](instructor/live-demo-runbook.md): step-by-step live demo guide.
- [instructor/prep-checklist.md](instructor/prep-checklist.md): instructor preparation checklist.
- [instructor/student-materials-to-share.md](instructor/student-materials-to-share.md): attendee handout list and sendable copy.
- [event-brief.md](event-brief.md): concise event positioning and audience promise.
- [youcom-review-package.md](youcom-review-package.md): You.com-facing alignment package and API framing notes.
- [youcom-feedback-brief.md](youcom-feedback-brief.md): short sendable brief for You.com.
- [youcom-api-evidence-brief.md](youcom-api-evidence-brief.md): evidence-backed case for You.com as the source layer.
- [workshop/run-of-show.md](workshop/run-of-show.md): live workshop agenda and facilitator guide.
- [workshop/end-to-end-workshop-review.md](workshop/end-to-end-workshop-review.md): start-here workshop walkthrough.
- [workshop/hands-on-tutorial.md](workshop/hands-on-tutorial.md): attendee tutorial for building their own workflow.
- [workshop/demo-flow.md](workshop/demo-flow.md): live demo path for the trusted answer workflow.
- [workshop/archetype-use-cases.md](workshop/archetype-use-cases.md): actionable first workflows by attendee archetype.
- [workshop/archetype-demo-cards.md](workshop/archetype-demo-cards.md): step-by-step mini-demos for product, engineering, support, sales, CS, founder, RevOps, partnerships, and admin audiences.
- [workshop/youcom-api-value-add.md](workshop/youcom-api-value-add.md): clear API positioning for Search API, livecrawl, Contents, Research, Finance Research, and MCP.
- [workshop/youcom-vs-openai-demo-examples.md](workshop/youcom-vs-openai-demo-examples.md): two solid demo examples for why You.com is useful even when OpenAI web search is available.
- [workshop/demo-topic-selection.md](workshop/demo-topic-selection.md): rationale for using TypeScript 7.0 instead of the latest React patch as the flagship software-update demo.
- [workshop/hermes-integration-playbook.md](workshop/hermes-integration-playbook.md): Hermes workflow packaging and governance path.
- [workshop/hermes-computer-use-safety-guide.md](workshop/hermes-computer-use-safety-guide.md): do's, don'ts, and permission ladder for Hermes computer-use concerns.
- [workshop/pm-engineer-source-layer-demo.md](workshop/pm-engineer-source-layer-demo.md): PM/engineer demo using the same source-layer pattern.
- [workshop/benchmark-demo-script.md](workshop/benchmark-demo-script.md): live benchmark script for source-layer proof.
- [workshop/open-source-deep-research-evidence-and-demos.md](workshop/open-source-deep-research-evidence-and-demos.md): supporting evidence for source-layer tradeoffs.
- [workshop/agent-native-design-principles.md](workshop/agent-native-design-principles.md): checklist for making the Hermes workflow discoverable, callable, parseable, permissioned, benchmarkable, and reusable.
- [messaging/luma-page-description.md](messaging/luma-page-description.md): paste-ready Luma title, description, agenda, and leave-behinds.
- [messaging/promotion-copy.md](messaging/promotion-copy.md): LinkedIn, email, community, and DM copy.
- [messaging/follow-up-sequences.md](messaging/follow-up-sequences.md): post-event email/SMS/community follow-up.
- [onboarding/activation-onboarding-plan.md](onboarding/activation-onboarding-plan.md): setup and activation plan.
- [onboarding/prior-attendee-follow-up-plan.md](onboarding/prior-attendee-follow-up-plan.md): plan for prior workshop attendees.
- [onboarding/community-sms-email-bot-playbook.md](onboarding/community-sms-email-bot-playbook.md): bot workflow and routing rules.
- [templates/hermes-workflow-card-template.md](templates/hermes-workflow-card-template.md): reusable Hermes workflow card.
- [templates/answer-quality-scorecard.csv](templates/answer-quality-scorecard.csv): quality scorecard template.
- [benchmarks/](benchmarks/): curated source-layer smoke-test dataset and runner.
- [outputs/youcom-hermes-workshop-outline.pptx](outputs/youcom-hermes-workshop-outline.pptx): instructor deck with embedded speaker notes.

## Operating Principle

Every public artifact should reinforce the same story:

```text
You.com grounds the workflow.
Hermes packages and governs the workflow.
The attendee leaves with a reusable workflow card and an archetype-specific first run.
```

Do not lead with partner menus or generic integration maps. If a participant needs another tool, handle it as follow-up after the You.com + Hermes workflow is clear.
