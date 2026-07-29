# Demo Flow

## Demo Goal

Show the full path from a changing question to a governed Hermes workflow.

```text
Question
-> You.com source discovery
-> cited answer
-> role-specific output
-> quality score
-> Hermes workflow card
```

## Demo Question

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

## Step 1: Frame The Job

Frame the user need:

```text
A PM or engineering lead needs a current, source-backed release-impact brief that can be rerun whenever a major dependency, product, vendor, or market signal changes.
```

## Step 2: Retrieve Sources With You.com

Use Search API to discover source candidates.

Suggested query:

```text
TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact
```

Capture:

- official source,
- recent source,
- reputable secondary source,
- stale or rejected source.
- migration or compatibility caveat that requires review.

Presenter line:

```text
The value is not just the final answer. The value is an inspectable source bundle the workflow can reuse.
```

## Step 3: Add Source Depth

Use Contents for known source URLs.

Use Research when the answer requires deeper multi-source synthesis.

Decision rule:

```text
Search for discovery.
Search + livecrawl for discovery plus page content.
Contents for known pages.
Research for deeper cited synthesis.
Finance Research for finance-heavy questions.
MCP for agent/Hermes access.
```

Presenter line:

```text
We are building a source-grounded workflow, not hiding evidence inside a black-box chat response.
```

## Step 4: Generate The Trusted Output

Output:

```text
Short answer:
What changed:
Who is affected:
PM brief:
Engineering checklist:
Claims And Sources:
Compatibility and rollout caveats:
Freshness note:
Uncertainty note:
Follow-up questions:
Review status:
```

Review status:

```text
Draft. Human review required before external use or team action.
```

## Step 5: Map The Pattern To Archetypes

Show that the same workflow pattern supports:

- Product release-impact briefs.
- Engineering readiness briefs.
- Support/devrel trusted answers.
- Sales account action briefs.
- CS renewal risk briefs.
- Founder meeting prep.
- AI platform governance pilots.

Presenter line:

```text
The source layer stays inspectable. The output changes by archetype.
```

For actionable examples, use `workshop/archetype-demo-cards.md`.

## Step 6: Score The Output

Use the scorecard:

- correctness,
- citation support,
- freshness,
- official-source coverage,
- latency,
- formatting,
- failure handling,
- human review fit.

Ask:

```text
What would stop us from letting a teammate rerun this workflow?
```

## Step 7: Fill The Hermes Workflow Card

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

## Step 8: Close With The Pilot

Pilot plan:

```text
First three runs:
Pilot users:
Review rule:
Success metric:
Review date:
Expansion decision:
```

Closing line:

```text
The demo is successful when a trusted answer becomes a governed workflow, not when the model says something polished once.
```
