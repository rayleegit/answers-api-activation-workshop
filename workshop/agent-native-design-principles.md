# Agent-Native Design Principles

## Principle

A workflow is agent-native when another agent or teammate can discover it, run it, understand the output, verify the evidence, and know when to ask a human.

For this workshop:

```text
You.com = source layer
Hermes = governed workflow layer
```

## Checklist

The workflow should be:

- discoverable: clear name and purpose,
- callable: stable trigger and inputs,
- parseable: explicit output schema,
- permissioned: allowed and blocked behavior,
- grounded: source policy and citations,
- benchmarkable: quality checks and failure rules,
- reusable: owner, review rule, and pilot metric.

## Thin Harness, Fat Skill

Thin harness:

- run the workflow,
- call You.com APIs,
- format outputs,
- enforce review gates.

Fat skill:

- source policy,
- workflow steps,
- output schema,
- failure states,
- benchmark checks,
- Hermes workflow card.

## Presenter Line

```text
The workflow should not depend on one clever prompt. It should carry enough structure that a teammate can rerun it safely.
```
