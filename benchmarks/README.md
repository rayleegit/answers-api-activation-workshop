# Benchmarks

This directory contains a lightweight source-layer evaluation runner for the workshop.

The goal is to test whether You.com gives a Hermes workflow enough source evidence to produce a trustworthy, reviewable output.

## What The Runner Checks

- Relevant source discovery.
- Preferred or official source coverage.
- Freshness.
- Useful snippets.
- Citation readiness.
- Clean known-page extraction where applicable.
- Failure handling.
- Whether the evidence can support a reusable workflow output.

## Usage

Dry run:

```bash
python3 benchmarks/run_youcom_api_eval.py --skip-network
```

Live run:

```bash
YOUCOM_API_KEY=... python3 benchmarks/run_youcom_api_eval.py
```

## Workshop Use

Use the benchmark to reinforce one point:

```text
We are scoring whether the workflow received trustworthy evidence, not whether a final answer sounded confident.
```

Default live proof:

```text
Release-impact workflow.
Search finds source candidates.
Contents reads selected official URLs.
Research synthesizes the answer when needed.
Hermes packages the output as Draft with Claims And Sources.
```
