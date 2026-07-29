# PM And Engineer Source-Layer Demo

## Point

Show that the same You.com source bundle can support multiple role-specific outputs, then use Hermes to govern reuse.

## Demo Question

```text
What changed in TypeScript 7.0, who is affected, and what should our product and engineering teams do next?
```

## Source Bundle

Collect:

- official TypeScript announcement or release notes,
- official docs or migration guidance when available,
- GitHub or npm release metadata when useful,
- reputable developer explanation,
- timestamp or freshness note,
- rejected source if one looked stale or unsupported.

## PM Output

```text
Decision brief:
User/customer impact:
Roadmap implication:
Docs/support implication:
Decision needed:
Sources:
Uncertainty:
```

## Engineer Output

```text
Technical change:
Migration risk:
Compatibility/default-change caveat:
Systems to inspect:
Tests to run:
Issue draft:
Sources:
Uncertainty:
```

## Hermes Packaging

```text
Workflow name:
Release-impact brief

Owner:
Product or engineering lead

Trigger:
New release or weekly monitoring run

Inputs:
Framework/product name, release identifier, affected surface, audience

Source policy:
Prefer official docs and release notes; require at least one recent trusted source.

Output schema:
PM brief plus engineering checklist.

Review rule:
Human review before customer-facing communication or engineering action.
```

## Presenter Line

```text
You.com makes the evidence reusable. Hermes makes the workflow reusable.
```
