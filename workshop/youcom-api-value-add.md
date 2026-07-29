# You.com API Value Add

## Positioning Note

As of July 29, 2026, You.com's public docs describe four core APIs:

- Web Search API
- Contents API
- Research API
- Finance Research API

They also describe a You.com MCP server that exposes You.com tools to MCP-enabled agents and IDEs.

Use this public language:

```text
We will build a source-grounded workflow using You.com Search API as the entry point, then add livecrawl, Contents, Research, Finance Research, and MCP where they increase trust or workflow value.
```

Keep Search API central. Treat the other APIs as supporting paths, not competing headlines.

## Why You.com Instead Of A Plain LLM Call

A plain LLM call can generate a fluent response, but the workshop is about a workflow a team can reuse. That requires the workflow to expose evidence, freshness, source policy, and failure behavior.

You.com adds value because it turns source retrieval into a controllable product surface:

| Need | You.com value | Workshop demo moment |
| --- | --- | --- |
| Current web context | Search returns real-time web and news results as structured data. | Show source candidates, snippets, domains, and freshness before generating the answer. |
| Inspectable evidence | Results include URLs, titles, snippets, metadata, and optional full-page content. | Ask attendees which sources they would accept or reject. |
| Known-page extraction | Contents turns selected URLs into clean Markdown or HTML. | Open one official source and show the page-level text the workflow can inspect. |
| Cited synthesis | Research searches, reads, and synthesizes into a cited answer or structured output. | Compare raw source candidates with a synthesized answer and source list. |
| Finance-specific research | Finance Research handles earnings, market, filings, and finance-heavy questions. | Use only for founder, investor, CS, or account workflows where financial evidence matters. |
| Agent integration | MCP exposes You.com tools to compatible agents and IDEs. | Show how Hermes or an agent can call the same source tools inside a governed workflow. |
| Governance | Domain controls, freshness controls, review rules, and output schemas can become workflow policy. | Convert search choices into the Hermes workflow card. |

## Why You.com When OpenAI Also Has Web Search

OpenAI web search is strong for fast cited answers and agentic research inside the OpenAI stack. The reason to include You.com is not "OpenAI cannot search." The reason is that this workshop is about building a governed workflow where the source layer itself is a product surface.

Use this distinction:

```text
OpenAI-only:
Best when the user wants a final cited answer from a model-centered experience.

You.com + Hermes:
Best when the team needs to inspect source candidates, enforce source policy, extract known pages, route finance-heavy questions, expose tools through MCP, and save the rules as a reusable workflow.
```

Two demo examples are included in `workshop/youcom-vs-openai-demo-examples.md`:

- Product / engineering release-impact workflow.
- Sales / CS / founder finance-heavy meeting brief.

## API Decision Rule

Use this simple rule in the workshop:

```text
Search API:
Use when you need to discover current sources.

Search API + livecrawl:
Use when you want discovery and full page content in one pass.

Contents API:
Use when you already know the URLs and need clean text.

Research API:
Use when the workflow needs multi-source synthesis, citations, or structured output.

Finance Research API:
Use when the workflow depends on earnings, filings, financial metrics, market data, or finance news.

MCP server:
Use when the workflow should run inside Hermes or another approved MCP-enabled agent surface.
```

## Search API First Demo

Use Search API first in every demo. It makes the value visible quickly:

```text
Question:
What changed in the TypeScript 7.0 release, who is affected, and what should PMs and engineers do next?

Search API:
Find current source candidates, titles, URLs, snippets, freshness, and domains.

Workflow decision:
Which sources are official?
Which sources are recent?
Which sources should be rejected?
Do we need full page content or cited synthesis?
```

Then branch:

- If the top search results include enough evidence, draft directly from the source bundle.
- If the official page must be read fully, use livecrawl or Contents.
- If the answer requires multiple sources and explicit citations, use Research.
- If the use case depends on earnings, filings, or market data, use Finance Research.
- If the workflow should run inside Hermes or another agent surface, expose the same source tools through MCP.

## Speaker-Friendly Explanation

```text
The point is not that You.com writes a nicer paragraph. The point is that it gives the workflow a source layer we can inspect, constrain, score, and reuse. Search finds candidate evidence, Contents reads selected pages, Research synthesizes when needed, Finance Research handles finance-heavy questions, and MCP lets the same tools show up inside agent workflows. Hermes then turns that into a governed workflow instead of a one-off prompt.
```

## What To Ask You.com To Confirm

Ask You.com to confirm:

- Whether Search API should be positioned as the primary entry point for source-grounded workflows.
- Which supporting APIs should be shown live: livecrawl, Contents, Research, Finance Research, and MCP.
- Which API should power each archetype demo.
- Which claims about latency, freshness, ranking, or benchmarks are approved for public use.
- Whether MCP free-tier search should be shown live as a low-friction onboarding path.

## Public Source Links

- You.com API quickstart: https://you.com/docs/quickstart
- Web Search API overview: https://you.com/docs/guides/search
- Contents API overview: https://you.com/docs/guides/contents
- Research API overview: https://you.com/docs/guides/research
- Finance Research API overview: https://you.com/docs/guides/finance-research
- You.com MCP server: https://you.com/docs/build-with-agents/mcp-server
- OpenAI web search tool: https://platform.openai.com/docs/guides/tools-web-search
- OpenAI API quickstart: https://platform.openai.com/docs/quickstart/make-your-first-api-request
