# Source-Layer Evidence And Demo Notes

## Purpose

Use this only as supporting material when someone asks why the workflow needs an explicit source layer.

Do not turn this into a separate workshop track.

## Practical Answer

Open-source research systems and model-native search can be useful. For this workshop, the reason to use You.com is that the source layer becomes inspectable, benchmarkable, and reusable inside a Hermes workflow.

## Comparison Frame

Use this framing:

```text
If you only need one chat answer, model-native search may be enough.
If you need a reusable workflow, you need a source policy, source metadata, citations, freshness, failure handling, and review rules.
```

## Demo Point

Show the same workflow with three artifacts:

1. Source bundle from You.com.
2. Role-specific answer.
3. Hermes workflow card.

The source bundle is what makes the workflow auditable. The Hermes card is what makes it reusable.

## Objection Handling

Question:

```text
Why not just ask a general model?
```

Answer:

```text
For informal use, that may be fine. For team workflows, we need to know which sources were used, whether they were fresh, whether official sources were preferred, when the answer should fail, and who reviews the output before it is reused.
```

Question:

```text
Why not build retrieval ourselves?
```

Answer:

```text
You can, if retrieval is your differentiator. If the goal is to pilot a governed workflow quickly, You.com gives you managed source discovery and extraction so the team can focus on workflow design, review rules, and reuse.
```
