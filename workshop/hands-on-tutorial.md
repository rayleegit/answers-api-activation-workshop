# Hands-On Tutorial

## Goal

Create a reusable, source-grounded workflow using You.com and package it as a governed Hermes workflow card.

By the end, you should have:

- one recurring workflow use case,
- one source policy,
- one trusted output format,
- one quality scorecard,
- one Hermes workflow card,
- and one two-week pilot plan.

Terminology note:

```text
This tutorial teaches you to build a source-grounded workflow with You.com's public API surface: Search API, livecrawl, Contents, Research, Finance Research when relevant, and MCP.
```

## Step 1: Pick A Recurring, Source-Sensitive Job

Choose a workflow your team already runs manually and where facts change over time.

Good examples:

- Product: What changed in this release, and what should PMs and engineers do next?
- Support / DevRel: What is the safest sourced answer to this customer or developer question?
- Sales: What should we know before meeting this account?
- Customer Success: What renewal or expansion risks should we review before a QBR?
- Founder: What should I know before an investor, partner, or target-customer meeting?
- AI Platform / Admin: Is this workflow safe enough to pilot with a team?

Write yours:

```text
When I am:

I need:

So I can:

The first workflow I will build:
```

Default demo:

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

## Step 2: Choose Your Archetype Path

Use the same source-grounded workflow pattern, but aim it at your job.

```text
Product:
Release-impact brief or market/customer signal brief.

Engineer / Solutions:
Technical change or vendor-readiness brief.

Support / DevRel:
Trusted answer brief.

Sales / AE:
Account action brief.

Customer Success:
Renewal or expansion risk brief.

Founder:
Investor, partner, or target-customer brief.

RevOps / GTM Ops:
Standardized account research workflow.

Partnerships:
Partner fit brief.

AI Platform / Admin:
Governed workflow pilot.
```

Write yours:

```text
My archetype:

My first useful workflow:

The first question/company/topic I will run:

The review rule I need:

The success signal I will measure:
```

Open `workshop/archetype-demo-cards.md` and choose the card closest to your role. You will use that card for the rest of the tutorial.

## Step 3: Define The Workflow Inputs

Start with the smallest input set that makes the workflow useful.

For the default release-impact demo:

```text
Required:
- product, framework, vendor, or release

Recommended:
- audience
- affected product surface
- freshness requirement
- preferred official sources

Optional later:
- internal context
- customer segment
- output format
- reviewer
```

For account or GTM use cases, use:

```text
company:
website:
goal:
output_audience:
```

## Step 4: Define The Trusted Output

A workflow is easier to govern when the output format is stable.

Default release-impact output:

```text
Short answer:
What changed:
Who is affected:
PM brief:
Engineering checklist:
Claims And Sources:
Freshness note:
Uncertainty note:
Follow-up questions:
Review status:
```

If you choose another archetype, adapt the middle sections but keep:

- Short answer or brief.
- Claims And Sources.
- Freshness note.
- Uncertainty note.
- Human review status.

## Step 5: Write The Source Policy

The source policy tells the workflow what evidence is preferred and what evidence should be avoided.

Template:

```text
Preferred sources:
Blocked sources:
Freshness requirement:
Minimum source count:
Official-source requirement:
When to say "not enough evidence":
```

Default demo example:

```text
Preferred sources:
Official release notes, official docs, changelogs, GitHub releases, reputable technical analysis.

Blocked sources:
Low-quality SEO summaries, stale tutorials, unsourced social posts.

Freshness requirement:
Prefer sources published or updated within the relevant release window.

Minimum source count:
At least 3 sources, including 1 official source when available.
```

## Step 6: Use You.com Search For Discovery

Use Search API to find current source candidates.

Suggested demo query:

```text
TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact
```

Capture:

```text
Query:
Top source URLs:
Official sources found:
Recent sources found:
Sources rejected:
Reason rejected:
```

What to notice:

- Search returns structured source candidates, not only prose.
- Snippets and URLs are useful evidence artifacts.
- `include_domains`, `boost_domains`, `freshness`, and result count can express governance rules.

## Step 7: Use Contents For Source Reading

Use Contents when you already have URLs and need clean page text.

Best for:

- docs,
- changelogs,
- release notes,
- product pages,
- press releases,
- official company pages.

For each important source, capture:

```text
Source title:
Source URL:
Publisher:
Date or freshness:
What claim does this support?
Is this source strong enough for internal use?
Is this source strong enough for external use?
What is missing?
```

## Step 8: Use Research When Synthesis Matters

Use Research when the workflow needs multi-source reasoning with citations.

Good prompt:

```text
What changed in [TOPIC], who is affected, and what should [AUDIENCE] do next? Prefer official sources and cite claims.
```

Require:

- concise synthesis,
- source references,
- uncertainties,
- claims that need review.

Decision rule:

```text
Search:
Use for source discovery.

Search + livecrawl:
Use for discovery plus full page content in one pass.

Contents:
Use for known URLs that must be read cleanly.

Research:
Use when synthesis and citations matter more than speed.

Finance Research:
Use when the question depends on earnings, filings, market data, financial metrics, or financial news.

MCP:
Use when the same You.com tools should run inside Hermes or another approved MCP-enabled agent.
```

Value-add check:

```text
Which part of the workflow does You.com make inspectable?

[ ] Source discovery
[ ] Known-page extraction
[ ] Cited synthesis
[ ] Finance-specific research
[ ] Agent/Hermes tool access
[ ] Freshness and domain policy
```

OpenAI comparison:

```text
OpenAI can produce a strong cited answer with web search. Use You.com in this workshop when you want the source layer itself to be explicit: source candidates, domain policy, freshness policy, selected URL extraction, finance-specific research, MCP tool access, and Hermes review rules.
```

Pick one comparison demo:

```text
[ ] Product / engineering release-impact workflow:
    Show official source selection and rejected weak sources before generating the final answer.

[ ] Sales / CS / founder finance-heavy brief:
    Show how public company or market evidence gets routed through Finance Research and reviewed before external use.
```

## Step 9: Draft The Workflow Output

Create the output using the trusted format from Step 4.

Rules:

- Do not make unsupported claims.
- Include source URLs for factual claims.
- Prefer official, recent, and directly relevant sources.
- Separate sourced facts from recommendations.
- Mark assumptions clearly.
- Keep review status as Draft.

## Step 10: Score The Output

Score from 1 to 5:

```text
Correctness:
Citation support:
Freshness:
Official-source coverage:
Latency:
Formatting:
Failure handling:
Human review fit:
```

Write the one rule that would make the workflow safer:

```text
Before this workflow can be reused, it must:
```

## Step 11: Package The Hermes Workflow

Fill this workflow card.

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

Reusable instruction:

```text
You are running a governed source-grounded workflow.

Goal:
Create a concise, useful output that helps a team decide what to do next.

Required behavior:
1. Confirm the workflow input and audience.
2. Search for current sources using You.com.
3. Prefer official, recent, and directly relevant sources.
4. Use Contents to inspect important URLs when snippets are not enough.
5. Use Research only when synthesis is needed.
6. Separate sourced facts from recommendations.
7. Include source URLs for factual claims.
8. Mark weak evidence and assumptions.
9. Produce the approved output format.
10. End with review status and next action.

Do not:
- Invent facts.
- Treat old sources as current.
- Mix private internal context into external messaging.
- Send messages or write to systems unless explicitly approved.
```

## Step 12: Handle Hermes Access Safely

Default posture:

```text
No broad computer-use access is required.
Start with APIs, sandbox accounts, read-only source retrieval, draft-only outputs, and explicit human review.
```

Permission ladder:

1. Read-only You.com source retrieval.
2. Draft-only Hermes output.
3. Human-approved external use.
4. Narrow sandbox automation.
5. Computer use only when no safer API or workflow path exists.

Do not use computer use for:

- credentials,
- financial systems,
- production admin consoles,
- private customer data,
- unreviewed external messages,
- irreversible changes.

## Step 13: Test Three Runs

Do not pilot after one good run. Test three examples.

```text
Run 1: Easy case with strong public sources.
Run 2: Harder case with limited public information.
Run 3: Case where internal context or human judgment matters.
```

For each run:

```text
Input:
Was the output useful? yes/no
Were the sources strong? 1-5
Were there unsupported claims? yes/no
Did the workflow separate facts from recommendations? yes/no
Did the output match the required format? yes/no
Would you use this in a real workflow? yes/no
What should change before pilot?
```

## Step 14: Design The Two-Week Pilot

```text
Pilot owner:
Pilot users:
First three runs:
Workflow trigger:
Run frequency:
Success metric:
Review meeting date:
What would make us stop:
What would make us expand:
```

Recommended success metrics:

- Time saved per run.
- Source quality score.
- Number of revisions needed.
- Number of successful reruns.
- User trust rating.
- Number of decisions supported.

## Step 15: Leave With One Commitment

Choose one:

```text
[ ] I will test my source policy.
[ ] I will finish my Hermes workflow card.
[ ] I will run the release-impact demo.
[ ] I will adapt the workflow to my archetype.
[ ] I will bring this to one teammate for review.
[ ] I will design a two-week pilot.
```

## Reference Files

- `templates/hermes-workflow-card-template.md`
- `templates/answer-quality-scorecard.csv`
- `workshop/archetype-use-cases.md`
- `workshop/archetype-demo-cards.md`
- `workshop/youcom-api-value-add.md`
- `workshop/youcom-vs-openai-demo-examples.md`
- `workshop/hermes-computer-use-safety-guide.md`
- `workshop/benchmark-demo-script.md`
