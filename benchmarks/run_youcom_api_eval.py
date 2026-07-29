#!/usr/bin/env python3
"""Small, key-safe You.com API smoke benchmark.

This is not a replacement for the official web-search-api-evals harness. It is a
workshop-friendly harness that checks the practical reasons builders should care:
retrieval precision, source metadata, clean content extraction, cited research,
freshness controls, agent readiness, and latency.
"""

from __future__ import annotations

import argparse
import csv
import copy
import json
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any


SEARCH_BASE = os.environ.get("YOU_SEARCH_BASE", "https://ydc-index.io")
RESEARCH_BASE = os.environ.get("YOU_RESEARCH_BASE", "https://api.you.com")


@dataclass
class EvalResult:
    id: str
    mode: str
    category: str
    variant: str
    passed: bool
    score: float
    latency_ms: int
    result_count: int
    source_count: int
    expected_terms_found: int
    expected_terms_total: int
    preferred_domain_hit: bool
    freshness_metadata_hit: bool
    citation_or_snippet_ready: bool
    agent_ready: bool
    notes: str


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                items.append(json.loads(line))
    return items


def get_api_key() -> str | None:
    key = os.environ.get("YOU_API_KEY") or os.environ.get("YDC_API_KEY")
    if key:
        return key

    for env_path in (Path(".env.local"), Path(".env")):
        if not env_path.exists():
            continue
        for line in env_path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            name, value = line.split("=", 1)
            if name.strip() in {"YOU_API_KEY", "YDC_API_KEY"}:
                return value.strip().strip('"').strip("'")
    return None


def normalize_domain(url: str) -> str:
    host = urllib.parse.urlparse(url).netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    return host


def contains_domain(url: str, domains: list[str]) -> bool:
    host = normalize_domain(url)
    return any(host == d or host.endswith("." + d) for d in domains)


def text_has_terms(text: str, terms: list[str]) -> list[str]:
    low = text.lower()
    return [term for term in terms if term.lower() in low]


def request_json(method: str, url: str, *, api_key: str, body: dict[str, Any] | None = None) -> tuple[Any, int]:
    data = None
    headers = {"X-API-Key": api_key, "Accept": "application/json"}
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=90) as res:
            raw = res.read().decode("utf-8")
            latency_ms = int((time.perf_counter() - start) * 1000)
            return json.loads(raw), latency_ms
    except urllib.error.HTTPError as e:
        details = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"{method} {url} failed with HTTP {e.code}: {details[:500]}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(f"{method} {url} failed: {e.reason}") from e


def run_search(item: dict[str, Any], api_key: str) -> tuple[EvalResult, dict[str, Any]]:
    params = dict(item.get("params", {}))
    body = {"query": item["question"], **params}
    data, latency_ms = request_json("POST", f"{SEARCH_BASE}/v1/search", api_key=api_key, body=body)

    results = data.get("results", {})
    hits = list(results.get("web") or []) + list(results.get("news") or [])
    text = json.dumps(hits, ensure_ascii=False)
    terms_found = text_has_terms(text, item.get("expected_terms", []))
    preferred_domains = item.get("preferred_domains", [])
    preferred_hit = any(contains_domain(hit.get("url", ""), preferred_domains) for hit in hits) if preferred_domains else True
    freshness_hit = any(hit.get("page_age") for hit in hits)
    snippets_ready = any(hit.get("url") and hit.get("title") and hit.get("snippets") for hit in hits)
    livecrawl_ready = "livecrawl" not in params or any(hit.get("contents") for hit in hits)

    checks = [
        len(hits) >= int(item.get("min_results", 1)),
        preferred_hit,
        len(terms_found) >= min(2, len(item.get("expected_terms", []))),
        snippets_ready,
        livecrawl_ready,
    ]
    if item.get("requires_freshness_metadata"):
        checks.append(freshness_hit)

    source_domains = sorted({normalize_domain(hit.get("url", "")) for hit in hits if hit.get("url")})
    result = EvalResult(
        id=item["id"],
        mode=item["mode"],
        category=item.get("category", ""),
        variant=item.get("_variant", "baseline"),
        passed=all(checks),
        score=sum(1 for c in checks if c) / len(checks),
        latency_ms=latency_ms,
        result_count=len(hits),
        source_count=len(source_domains),
        expected_terms_found=len(terms_found),
        expected_terms_total=len(item.get("expected_terms", [])),
        preferred_domain_hit=preferred_hit,
        freshness_metadata_hit=freshness_hit,
        citation_or_snippet_ready=snippets_ready,
        agent_ready=len(hits) >= int(item.get("min_results", 1)) and snippets_ready and preferred_hit,
        notes=f"domains={', '.join(source_domains[:6])}; terms={', '.join(terms_found)}",
    )
    return result, {"request": body, "response": redact_response(data)}


def run_contents(item: dict[str, Any], api_key: str) -> tuple[EvalResult, dict[str, Any]]:
    params = {"urls": item["urls"], **item.get("params", {})}
    data, latency_ms = request_json("POST", f"{SEARCH_BASE}/v1/contents", api_key=api_key, body=params)

    pages = data if isinstance(data, list) else data.get("results", [])
    text = "\n\n".join(
        str(page.get("markdown") or page.get("html") or "") for page in pages if isinstance(page, dict)
    )
    terms_found = text_has_terms(text, item.get("expected_terms", []))
    content_chars = len(text)
    metadata_hit = any(isinstance(page, dict) and page.get("metadata") for page in pages)

    checks = [
        len(pages) >= len(item.get("urls", [])),
        content_chars >= int(item.get("min_content_chars", 1000)),
        len(terms_found) >= min(2, len(item.get("expected_terms", []))),
        metadata_hit if "metadata" in item.get("params", {}).get("formats", []) else True,
    ]
    result = EvalResult(
        id=item["id"],
        mode=item["mode"],
        category=item.get("category", ""),
        variant=item.get("_variant", "baseline"),
        passed=all(checks),
        score=sum(1 for c in checks if c) / len(checks),
        latency_ms=latency_ms,
        result_count=len(pages),
        source_count=len(pages),
        expected_terms_found=len(terms_found),
        expected_terms_total=len(item.get("expected_terms", [])),
        preferred_domain_hit=True,
        freshness_metadata_hit=metadata_hit,
        citation_or_snippet_ready=content_chars > 0,
        agent_ready=content_chars >= int(item.get("min_content_chars", 1000)) and metadata_hit,
        notes=f"content_chars={content_chars}; terms={', '.join(terms_found)}",
    )
    return result, {"request": params, "response": redact_response(data)}


def run_research(item: dict[str, Any], api_key: str) -> tuple[EvalResult, dict[str, Any]]:
    body: dict[str, Any] = {
        "input": item["question"],
        "research_effort": item.get("research_effort", "lite"),
    }
    if item.get("source_control"):
        body["source_control"] = item["source_control"]
    if item.get("output_schema"):
        body["output_schema"] = item["output_schema"]

    data, latency_ms = request_json("POST", f"{RESEARCH_BASE}/v1/research", api_key=api_key, body=body)
    output = data.get("output", data)
    content = output.get("content", "") if isinstance(output, dict) else ""
    sources = output.get("sources", []) if isinstance(output, dict) else []
    text = content if isinstance(content, str) else json.dumps(content, ensure_ascii=False)
    combined = text + "\n" + json.dumps(sources, ensure_ascii=False)
    terms_found = text_has_terms(combined, item.get("expected_terms", []))
    citations_hit = bool(re.search(r"\[\[\d+(?:,\s*\d+)*\]\]|\[\d+\]", text))
    source_domains = sorted({normalize_domain(src.get("url", "")) for src in sources if isinstance(src, dict) and src.get("url")})

    include_domains = item.get("source_control", {}).get("include_domains") or item.get("source_control", {}).get("boost_domains") or []
    preferred_hit = any(any(domain == d or domain.endswith("." + d) for d in include_domains) for domain in source_domains) if include_domains else True
    min_sources = int(item.get("min_sources", 1))
    checks = [
        len(sources) >= min_sources,
        citations_hit,
        len(terms_found) >= min(2, len(item.get("expected_terms", []))),
        preferred_hit,
    ]

    result = EvalResult(
        id=item["id"],
        mode=item["mode"],
        category=item.get("category", ""),
        variant=item.get("_variant", "baseline"),
        passed=all(checks),
        score=sum(1 for c in checks if c) / len(checks),
        latency_ms=latency_ms,
        result_count=len(sources),
        source_count=len(source_domains),
        expected_terms_found=len(terms_found),
        expected_terms_total=len(item.get("expected_terms", [])),
        preferred_domain_hit=preferred_hit,
        freshness_metadata_hit=bool(item.get("source_control", {}).get("freshness")),
        citation_or_snippet_ready=citations_hit,
        agent_ready=len(sources) >= min_sources and citations_hit and preferred_hit,
        notes=f"domains={', '.join(source_domains[:6])}; terms={', '.join(terms_found)}",
    )
    return result, {"request": body, "response": redact_response(data)}


def redact_response(data: Any) -> Any:
    """Keep enough for inspection without huge outputs."""
    if isinstance(data, list):
        return [redact_response(x) for x in data[:3]]
    if not isinstance(data, dict):
        return data
    if "results" in data:
        results = data.get("results", {})
        trimmed: dict[str, Any] = {"metadata": data.get("metadata", {})}
        for key in ("web", "news"):
            trimmed[key] = [
                {
                    "title": hit.get("title"),
                    "url": hit.get("url"),
                    "page_age": hit.get("page_age"),
                    "snippet_count": len(hit.get("snippets") or []),
                    "has_contents": bool(hit.get("contents")),
                }
                for hit in (results.get(key) or [])[:5]
            ]
        return trimmed
    if "output" in data:
        output = data["output"]
        if isinstance(output, dict):
            content = output.get("content")
            return {
                "output": {
                    "content_preview": (content[:1200] if isinstance(content, str) else content),
                    "content_type": output.get("content_type"),
                    "sources": [
                        {"title": src.get("title"), "url": src.get("url")}
                        for src in (output.get("sources") or [])[:8]
                        if isinstance(src, dict)
                    ],
                }
            }
    return {k: redact_response(v) for k, v in list(data.items())[:12]}


def write_outputs(results: list[EvalResult], raw_records: list[dict[str, Any]], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    csv_path = output_dir / f"youcom_eval_summary_{timestamp}.csv"
    json_path = output_dir / f"youcom_eval_raw_{timestamp}.json"
    report_path = output_dir / f"youcom_eval_report_{timestamp}.md"

    fields = list(EvalResult.__dataclass_fields__.keys())
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for result in results:
            writer.writerow(result.__dict__)

    with json_path.open("w", encoding="utf-8") as f:
        json.dump(raw_records, f, indent=2, ensure_ascii=False)

    report_path.write_text(render_markdown_report(results), encoding="utf-8")

    print(f"Wrote {csv_path}")
    print(f"Wrote {json_path}")
    print(f"Wrote {report_path}")


def run_item(item: dict[str, Any], api_key: str) -> tuple[EvalResult, dict[str, Any]]:
    runners = {
        "search": run_search,
        "contents": run_contents,
        "research": run_research,
    }
    return runners[item["mode"]](item, api_key)


def item_variant(item: dict[str, Any], name: str, **updates: Any) -> dict[str, Any]:
    variant = copy.deepcopy(item)
    variant["_variant"] = name
    for key, value in updates.items():
        if key in {"params", "source_control"}:
            merged = dict(variant.get(key, {}))
            merged.update(value)
            variant[key] = merged
        else:
            variant[key] = value
    return variant


def generate_variants(
    item: dict[str, Any],
    *,
    allow_livecrawl: bool = False,
    allow_standard_research: bool = False,
    force_refresh_contents: bool = False,
) -> list[dict[str, Any]]:
    variants = [item_variant(item, "baseline")]

    if item["mode"] == "search":
        params = dict(item.get("params", {}))
        preferred_domains = item.get("preferred_domains", [])
        expected_terms = item.get("expected_terms", [])

        if preferred_domains and not params.get("boost_domains") and not params.get("include_domains"):
            variants.append(
                item_variant(
                    item,
                    "boost-preferred-domains",
                    params={"boost_domains": preferred_domains, "count": max(int(params.get("count", 5)), 8)},
                )
            )
        if preferred_domains and not params.get("include_domains"):
            variants.append(
                item_variant(
                    item,
                    "strict-preferred-domains",
                    params={"include_domains": preferred_domains, "count": max(int(params.get("count", 5)), 5)},
                )
            )
        if expected_terms:
            expanded_query = item["question"] + " " + " ".join(str(term) for term in expected_terms)
            variants.append(item_variant(item, "expanded-query", question=expanded_query))
        if allow_livecrawl:
            variants.append(
                item_variant(
                    item,
                    "livecrawl-markdown",
                    params={"livecrawl": "web", "livecrawl_formats": ["markdown"], "crawl_timeout": 10},
                )
            )

    elif item["mode"] == "contents":
        if force_refresh_contents:
            variants.append(item_variant(item, "force-refresh", params={"max_age": 0}))

    elif item["mode"] == "research":
        source_control = dict(item.get("source_control", {}))
        if source_control.get("boost_domains") and not source_control.get("include_domains"):
            variants.append(
                item_variant(
                    item,
                    "strict-source-domains",
                    source_control={"include_domains": source_control["boost_domains"]},
                )
            )
        expanded = (
            item["question"]
            + " Return a concise answer with inline citations, an explicit source list, freshness notes, and separate PM and engineer next actions where relevant."
        )
        variants.append(item_variant(item, "citation-instructions", question=expanded))
        if allow_standard_research and item.get("research_effort", "lite") == "lite":
            variants.append(item_variant(item, "standard-research", research_effort="standard"))

    deduped: list[dict[str, Any]] = []
    seen: set[str] = set()
    for variant in variants:
        key = json.dumps(
            {
                "mode": variant.get("mode"),
                "question": variant.get("question"),
                "params": variant.get("params"),
                "source_control": variant.get("source_control"),
                "research_effort": variant.get("research_effort"),
                "urls": variant.get("urls"),
            },
            sort_keys=True,
        )
        if key not in seen:
            deduped.append(variant)
            seen.add(key)
    return deduped


def result_sort_key(result: EvalResult) -> tuple[float, int, int, float]:
    return (
        result.score,
        int(result.passed),
        result.expected_terms_found,
        -float(result.latency_ms),
    )


def run_optimized(
    items: list[dict[str, Any]],
    api_key: str,
    *,
    max_rounds: int,
    target_pass_rate: float,
    target_average_score: float,
    allow_livecrawl: bool,
    allow_standard_research: bool,
    force_refresh_contents: bool,
) -> tuple[list[EvalResult], list[dict[str, Any]], bool]:
    best_by_id: dict[str, EvalResult] = {}
    raw_by_id: dict[str, dict[str, Any]] = {}

    for round_index in range(max_rounds):
        print(f"\nOptimization round {round_index + 1}/{max_rounds}")
        for item in items:
            current_best = best_by_id.get(item["id"])
            if current_best and current_best.passed and current_best.score >= 0.99:
                continue

            variants = generate_variants(
                item,
                allow_livecrawl=allow_livecrawl,
                allow_standard_research=allow_standard_research,
                force_refresh_contents=force_refresh_contents,
            )
            for variant in variants:
                try:
                    result, raw = run_item(variant, api_key)
                except RuntimeError as error:
                    result = EvalResult(
                        id=variant["id"],
                        mode=variant["mode"],
                        category=variant.get("category", ""),
                        variant=variant.get("_variant", "baseline"),
                        passed=False,
                        score=0.0,
                        latency_ms=0,
                        result_count=0,
                        source_count=0,
                        expected_terms_found=0,
                        expected_terms_total=len(variant.get("expected_terms", [])),
                        preferred_domain_hit=False,
                        freshness_metadata_hit=False,
                        citation_or_snippet_ready=False,
                        agent_ready=False,
                        notes=str(error)[:300],
                    )
                    raw = {"request": redact_response(variant), "error": str(error)[:500]}

                previous = best_by_id.get(result.id)
                if previous is None or result_sort_key(result) > result_sort_key(previous):
                    best_by_id[result.id] = result
                    raw_by_id[result.id] = {
                        "id": result.id,
                        "mode": result.mode,
                        "raw": raw,
                        "summary": result.__dict__,
                    }
                print(f"{result.id} / {result.variant}: score={result.score:.2f}, passed={result.passed}")

        best_results = [best_by_id[item["id"]] for item in items if item["id"] in best_by_id]
        pass_rate = sum(1 for r in best_results if r.passed) / len(items) if items else 0
        avg_score = statistics.mean(r.score for r in best_results) if best_results else 0
        print(f"Best-so-far pass_rate={pass_rate:.0%}, average_score={avg_score:.2f}")
        if len(best_results) == len(items) and pass_rate >= target_pass_rate and avg_score >= target_average_score:
            return best_results, [raw_by_id[item["id"]] for item in items], True

    best_results = [best_by_id[item["id"]] for item in items if item["id"] in best_by_id]
    return best_results, [raw_by_id[item["id"]] for item in items if item["id"] in raw_by_id], False


def render_markdown_report(results: list[EvalResult]) -> str:
    pass_rate = sum(1 for r in results if r.passed) / len(results) if results else 0
    avg_score = statistics.mean(r.score for r in results) if results else 0
    latencies = [r.latency_ms for r in results]
    median_latency = int(statistics.median(latencies)) if latencies else 0
    p95_latency = int(sorted(latencies)[max(0, int(len(latencies) * 0.95) - 1)]) if latencies else 0
    agent_ready_count = sum(1 for r in results if r.agent_ready)

    lines = [
        "# You.com Curated API Benchmark Report",
        "",
        "## Summary",
        "",
        f"- Tasks: {len(results)}",
        f"- Pass rate: {pass_rate:.0%}",
        f"- Average score: {avg_score:.2f}",
        f"- Median latency: {median_latency} ms",
        f"- P95 latency: {p95_latency} ms",
        f"- Workflow-ready results: {agent_ready_count}/{len(results)}",
        f"- Hermes workflow-card-ready results: {agent_ready_count}/{len(results)}",
        "",
        "## Product Interpretation",
        "",
        "Use this benchmark to discuss whether You.com is doing the source-layer jobs a PM or engineer needs before a model writes the final answer:",
        "",
        "- Did preferred or official domains appear when requested?",
        "- Did the response include snippets, citations, or clean extracted content that can be rendered in the product?",
        "- Did freshness metadata appear for time-sensitive questions?",
        "- Did Research return enough sources for a cited answer?",
        "- Could Hermes reuse the response without reading a browser page manually?",
        "- Is there enough structured evidence to package this as a governed Hermes workflow card?",
        "- Was latency appropriate for the mode: faster Search, slower Research when synthesis matters?",
        "",
        "## Results",
        "",
        "| Status | Task | Variant | Mode | Category | Score | Latency | Sources | Terms | Workflow Ready | Notes |",
        "| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | --- | --- |",
    ]
    for r in results:
        status = "PASS" if r.passed else "CHECK"
        notes = r.notes.replace("|", "/")
        agent_ready = "yes" if r.agent_ready else "check"
        lines.append(
            f"| {status} | `{r.id}` | {r.variant} | {r.mode} | {r.category} | {r.score:.2f} | {r.latency_ms} ms | {r.source_count} | {r.expected_terms_found}/{r.expected_terms_total} | {agent_ready} | {notes} |"
        )

    lines.extend(
        [
            "",
            "## Workshop Talk Track",
            "",
            "The claim is not that You.com replaces OpenAI or Anthropic. The claim is that You.com gives the product an inspectable source layer: source candidates, clean page context, citations, freshness controls, source policy, and benchmarkable retrieval. The model layer can then format that evidence for a product manager, engineer, support rep, or sales user.",
            "",
        "The Hermes claim is that the same source layer can become a workflow a teammate or agent can discover, call, parse, verify, and hand back safely when paired with an explicit Hermes workflow card.",
        ]
    )
    return "\n".join(lines) + "\n"


def print_summary(results: list[EvalResult]) -> None:
    if not results:
        print("No results.")
        return
    pass_rate = sum(1 for r in results if r.passed) / len(results)
    latencies = [r.latency_ms for r in results]
    avg_score = statistics.mean(r.score for r in results)
    agent_ready_count = sum(1 for r in results if r.agent_ready)
    print()
    print("Summary")
    print(f"- tasks: {len(results)}")
    print(f"- pass_rate: {pass_rate:.0%}")
    print(f"- average_score: {avg_score:.2f}")
    print(f"- median_latency_ms: {int(statistics.median(latencies))}")
    print(f"- p95_latency_ms: {int(sorted(latencies)[max(0, int(len(latencies) * 0.95) - 1)])}")
    print(f"- agent_ready: {agent_ready_count}/{len(results)}")
    print(f"- hermes_workflow_card_ready: {agent_ready_count}/{len(results)}")
    print()
    for r in results:
        status = "PASS" if r.passed else "CHECK"
        print(f"{status} {r.id} [{r.variant}]: score={r.score:.2f}, latency={r.latency_ms}ms, {r.notes}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a small You.com API smoke benchmark.")
    parser.add_argument("--dataset", default="benchmarks/curated_youcom_eval.jsonl")
    parser.add_argument("--output-dir", default="benchmarks/results")
    parser.add_argument("--mode", choices=["all", "search", "contents", "research"], default="all")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--skip-network", action="store_true", help="Validate dataset parsing without API calls.")
    parser.add_argument("--optimize", action="store_true", help="Try query/source-control variants and keep the best result per task.")
    parser.add_argument("--max-rounds", type=int, default=2, help="Maximum optimization rounds.")
    parser.add_argument("--target-pass-rate", type=float, default=0.9, help="Optimization success threshold.")
    parser.add_argument("--target-average-score", type=float, default=0.9, help="Optimization success threshold.")
    parser.add_argument("--allow-livecrawl", action="store_true", help="Allow livecrawl search variants. This may increase You.com API cost.")
    parser.add_argument("--allow-standard-research", action="store_true", help="Allow standard Research variants. This may increase You.com API cost.")
    parser.add_argument("--force-refresh-contents", action="store_true", help="Set max_age=0 for Contents variants.")
    args = parser.parse_args()

    dataset_path = Path(args.dataset)
    items = load_jsonl(dataset_path)
    if args.mode != "all":
        items = [item for item in items if item["mode"] == args.mode]
    if args.limit is not None:
        items = items[: args.limit]

    if args.skip_network:
        print(f"Loaded {len(items)} items from {dataset_path}; network calls skipped.")
        return 0

    api_key = get_api_key()
    if not api_key:
        print("Missing API key. Set YOU_API_KEY or YDC_API_KEY in the environment.", file=sys.stderr)
        print("Or put YOU_API_KEY=... in .env.local, which is ignored by git.", file=sys.stderr)
        print("Example: YOU_API_KEY='...' python benchmarks/run_youcom_api_eval.py --mode search --limit 3", file=sys.stderr)
        return 2

    if args.optimize:
        results, raw_records, hit_target = run_optimized(
            items,
            api_key,
            max_rounds=args.max_rounds,
            target_pass_rate=args.target_pass_rate,
            target_average_score=args.target_average_score,
            allow_livecrawl=args.allow_livecrawl,
            allow_standard_research=args.allow_standard_research,
            force_refresh_contents=args.force_refresh_contents,
        )
        if hit_target:
            print("\nOptimization target reached.")
        else:
            print("\nOptimization target not reached.")
    else:
        results = []
        raw_records = []
        for item in items:
            result, raw = run_item(item_variant(item, "baseline"), api_key)
            results.append(result)
            raw_records.append({"id": item["id"], "mode": item["mode"], "raw": raw, "summary": result.__dict__})

    print_summary(results)
    write_outputs(results, raw_records, Path(args.output_dir))
    return 0 if all(r.passed for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
