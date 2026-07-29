# Benchmark Demo Script

## Purpose

Use this as a short proof point after the release-impact source-layer demo.

The goal is not to crown a universal winner. The goal is to show attendees how to evaluate whether You.com is doing the source-layer jobs their product needs.

## What To Prove

```text
Can You.com reliably produce the source bundle needed before OpenAI, Anthropic, Gemini, or another model writes the final answer?
```

Benchmark dimensions:

```text
Retrieval:
- enough source candidates
- preferred or official domains appear
- snippets are ready to show or feed into a model

Freshness:
- recency filter works for release/news/change questions
- freshness metadata appears when needed

Extraction:
- known URLs return clean Markdown or metadata

Research:
- deeper synthesis includes citations and sources
- source controls are respected

Product fit:
- the same source bundle can support role-specific workflow outputs

Agent readiness:
- the workflow has clear inputs
- the response has source artifacts Hermes can inspect
- the output can be parsed without reading prose manually
- permissions and human-review rules are explicit
- the result can be packaged as a Hermes workflow card
- failure states are known
```

## Live Run

From the repo root:

```bash
python3 benchmarks/run_youcom_api_eval.py --skip-network
```

Then, after adding `YOU_API_KEY` to `.env.local`:

```bash
python3 benchmarks/run_youcom_api_eval.py --mode search --limit 4
python3 benchmarks/run_youcom_api_eval.py --mode research --limit 3
python3 benchmarks/run_youcom_api_eval.py
```

For the polished client-facing run, use the optimizer:

```bash
python3 benchmarks/run_youcom_api_eval.py \
  --optimize \
  --max-rounds 3 \
  --target-pass-rate 1.0 \
  --target-average-score 0.95
```

Only use the cost-aware variant if you want to spend extra credits testing livecrawl and standard Research:

```bash
python3 benchmarks/run_youcom_api_eval.py \
  --optimize \
  --max-rounds 3 \
  --target-pass-rate 1.0 \
  --target-average-score 0.95 \
  --allow-livecrawl \
  --allow-standard-research
```

The runner writes:

```text
benchmarks/results/youcom_eval_summary_[timestamp].csv
benchmarks/results/youcom_eval_raw_[timestamp].json
benchmarks/results/youcom_eval_report_[timestamp].md
```

## How To Present The Results

Show the Markdown report, then say:

```text
This is the practical benchmark: not just "did the model sound smart," but did the product get the source-layer artifacts it needs?
```

Point to:

- Pass rate.
- Median latency.
- Preferred-domain hits.
- Snippet or citation readiness.
- Source count.
- Agent-ready result count.
- Hermes workflow-card readiness.
- The PM/engineer release-impact task.

## Evidence-Based Open Source Comparison

Use this when attendees ask why You.com is needed if open-source deep research exists.

```text
Open-source deep research is real and improving. Hugging Face reported 55.15% on GAIA validation for Open Deep Research, and OpenResearcher reports 54.8% on BrowseComp-Plus. But those results still depend on a strong retriever/search layer, page reading, tool orchestration, sandboxing, citation checking, and evals.
```

Then say:

```text
You.com helps by making the source layer managed and benchmarkable: Search for discovery, Contents for clean page reads, Research for cited synthesis, and evals for provider comparison.
```

Point attendees to `workshop/open-source-deep-research-evidence-and-demos.md` for the full source-backed comparison and demo sequence.

## What To Say If A Task Fails

Use failures as product learning:

```text
This is why we benchmark. A failing result tells us whether we need a better query, stricter source controls, a known-URL Contents call, deeper Research, or a human review rule.
```

## Follow-Up Benchmark

Ask attendees to contribute one real task from their workflow:

```text
Question:
Trusted source domains:
Freshness requirement:
Expected source terms:
Answer should become:
- PM brief
- engineer checklist
- support reply
- sales note
- market brief
- GitHub/Linear/Jira issue
- account action brief
```

Add the strongest examples to `benchmarks/curated_youcom_eval.jsonl`.

Then ask:

```text
Could Hermes run this tomorrow with a different company, customer, release, or market question without me explaining the process again?
```
