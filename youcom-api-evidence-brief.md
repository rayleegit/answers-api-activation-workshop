# You.com API Evidence Brief

## Claim

You.com is compelling for this workshop because it gives a workflow an inspectable source layer.

The workshop should demonstrate:

- fresh source discovery,
- official-source preference,
- source metadata,
- source discovery plus live page content when useful,
- clean known-page extraction,
- cited synthesis when needed,
- finance-specific synthesis when the use case calls for it,
- MCP-based access for agent workflows,
- and benchmarkable retrieval behavior.

## Why Use You.com Here

For a governed Hermes workflow, the important question is not only:

```text
Can a model answer this?
```

It is:

```text
Can the workflow retrieve current evidence, show its sources, follow a source policy, fail safely, and be rerun by a teammate?
```

You.com helps because source discovery and source handling are explicit parts of the workflow instead of hidden inside a chat response.

## Demo Evidence To Show

Use the PM/engineer release-impact demo.

Show:

1. Search API returns candidate sources.
2. Search with livecrawl can return full page content alongside discovered results when needed.
3. Official or preferred sources are identified.
4. Stale or weak sources are rejected.
5. Contents reads a known page when detail matters.
6. Research is used only when deeper cited synthesis is worth the latency.
7. Finance Research is available for finance-heavy archetypes such as account research, investor prep, earnings analysis, or renewal risk.
8. MCP makes the same You.com tools usable from Hermes or other agent surfaces.
9. The PM brief and engineering checklist include citations, freshness, and uncertainty.
10. Hermes stores the source policy and review rule for reuse.

## Benchmark Angle

Score the source layer, not just the prose.

Suggested checks:

- Did the search return relevant sources?
- Did it include an official source when available?
- Did it surface recent material?
- Were snippets useful enough to choose sources?
- Did Contents extract the needed page cleanly?
- Did Research provide citation-ready synthesis?
- Did Finance Research improve finance-heavy use cases?
- Did MCP make the workflow easier to package inside an agent surface?
- Did the workflow know when to escalate or fail?

## Recommended Presenter Line

```text
You.com makes the evidence layer explicit. Hermes makes the workflow layer reusable.
```
