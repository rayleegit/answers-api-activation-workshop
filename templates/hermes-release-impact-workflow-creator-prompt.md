# Hermes Release-impact Workflow Creator Prompt

Use this prompt inside Hermes to create the workshop workflow without manually copying each field from the runbook. After Hermes creates the workflow, review the acceptance checklist at the bottom.

```text
Create a reusable Hermes workflow named "Release-impact brief".

Goal:
Create a source-grounded brief for a major framework, vendor, API, product, or platform release. The workflow should help product managers and engineers understand what changed, who is affected, and what each role should do next.

Workspace/folder:
Place this in "You.com Source-Grounded Workflows" -> "Workshop workflows" if those exist. If they do not exist, create them.

Primary users:
- Product managers
- Engineering leads
- Support leads
- Solutions engineers
- Founders
- AI workflow admins

Trigger:
Manual run. Optional later trigger: scheduled weekly monitoring for named vendors, frameworks, APIs, or competitors.

Visible user inputs:
1. technology_or_release
   Type: short text
   Required: yes
   Default: TypeScript 7.0
   Help text: The release, vendor, product, framework, API, or market change to brief.

2. audience
   Type: short text or dropdown
   Required: yes
   Default: Product managers and engineers
   Help text: Who the output should be written for.

3. job_to_be_done
   Type: long text
   Required: yes
   Default: Explain what changed, who is affected, and what each role should do next.
   Help text: The decision or action this brief should support.

4. freshness_window
   Type: dropdown
   Required: yes
   Default: year
   Allowed values: day, week, month, year, custom date range
   Help text: How recent sources should be.

5. preferred_domains
   Type: comma-separated list
   Required: no
   Default: devblogs.microsoft.com, typescriptlang.org, github.com, npmjs.com
   Help text: Domains to prefer or allow.

6. blocked_domains
   Type: comma-separated list
   Required: no
   Default: low-quality SEO summaries, stale tutorials, unsourced social posts
   Help text: Sources to reject or avoid.

7. reviewer
   Type: person or short text
   Required: yes
   Default: Product or engineering owner
   Help text: Human accountable for approving use.

Advanced/admin inputs:
1. api_path
   Type: dropdown
   Default: search_then_contents
   Allowed values: search_only, search_with_livecrawl, search_then_contents, search_then_research

2. search_query
   Type: long text
   Default: TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact

3. result_count
   Type: number
   Default: 8
   Minimum: 3
   Maximum: 20

4. source_mode
   Type: dropdown
   Default: boost preferred domains
   Allowed values: boost preferred domains, strict allowlist, exclude blocked domains

5. known_urls
   Type: URL list
   Default: blank until Search finds official URLs

6. content_formats
   Type: multi-select
   Default: markdown, metadata
   Allowed values: markdown, html, metadata

7. crawl_timeout
   Type: number
   Default: 10
   Allowed range: 1-60

8. research_effort
   Type: dropdown
   Default: standard
   Allowed values: lite, standard, deep
   Note: Do not use lite if output_schema is used.

9. output_schema
   Type: dropdown or hidden text
   Default: release-impact brief

Tool connection:
Use the existing "You.com Source Tools" connection if it exists. If it does not exist, create or request it.

Allowed tools:
- You.com Search
- You.com Contents
- You.com Research, optional
- Hermes drafting step

Optional MCP setup:
If Hermes supports MCP and this workspace has permission to use it, add the You.com MCP server at https://api.you.com/mcp. Expose Search by default. Add Contents or Research only if required. Keep the workflow read-only or draft-only.

API mapping:
- technology_or_release + job_to_be_done -> Search API query
- freshness_window -> Search API freshness
- result_count -> Search API count
- preferred_domains + source_mode -> Search API boost_domains or include_domains
- blocked_domains -> Search API exclude_domains or source rejection policy
- known_urls -> Contents API urls
- content_formats -> Contents API formats or Search livecrawl_formats
- crawl_timeout -> Contents/Search crawl_timeout
- research_effort -> Research API research_effort
- output_schema -> final drafting prompt or Research API output_schema
- reviewer -> workflow review gate

Workflow steps:
1. Normalize inputs.
   Output: resolved search query and source policy.

2. Call You.com Search.
   Output: source candidates with title, URL, snippets, description, page_age, and domain.

3. Apply source policy.
   Output: accepted sources, rejected sources, official-source coverage, and review triggers.

4. Fetch page content if needed.
   Use Search + livecrawl when discovery and page text should happen together.
   Use Contents when official URLs are already known.
   Output: clean Markdown passages and metadata.

5. Optional Research synthesis.
   Use only when the topic needs multi-source synthesis beyond the source bundle.
   Output: cited synthesis and source list.

6. Draft the trusted output.
   Output: release-impact brief in the required schema.

7. Score the output.
   Output: answer-quality scorecard.

8. Gate the result.
   Output: Draft, Needs Review, or Approved.

9. Save audit note.
   Output: query, parameters, source list, rejected sources, final output, score, reviewer, and review status.

Core workflow instruction:
You are running the Release-impact brief workflow.

Rules:
- Use Hermes inputs as the source of truth for topic, audience, source policy, freshness, API path, output format, and reviewer.
- Use You.com Search first to discover current source candidates.
- Prefer official docs, changelogs, release notes, GitHub/npm metadata, and reputable technical sources.
- Use Search + livecrawl or Contents when snippets are not enough and page-level evidence is needed.
- Use Research only when multi-source synthesis is worth the additional depth and latency.
- Separate sourced facts from recommendations.
- Every factual claim must map to an accepted source.
- List rejected or weak sources when they influenced the review decision.
- If official-source coverage is missing, stale, or weak, say so and mark the result Needs Review.
- Do not recommend production changes, external customer messaging, roadmap action, support guidance, or implementation action without human review.
- Do not use browser or computer use for this workflow unless a separate admin approval exists.

Output format:
Short answer:

What changed:

Who is affected:

PM brief:

Engineering checklist:

Claims and sources:

Rejected or weak sources:

Compatibility and rollout caveats:

Freshness note:

Uncertainty note:

Follow-up questions:

Quality score:

Review status:
Draft. Human review required before external use or team action.

Review gate:
Default status: Draft.

Automatically mark Needs Review when:
- fewer than 3 accepted sources are available,
- no official source is available,
- sources conflict,
- source freshness does not match freshness_window,
- the output includes migration risk,
- the output includes changed defaults or deprecated behavior,
- the output recommends a roadmap, support, customer, or implementation action.

Only mark Approved when:
- the named reviewer approves,
- the scorecard is 4 or higher on citation support,
- the scorecard is 4 or higher on freshness,
- the scorecard is 4 or higher on official-source coverage.

Permission posture:
- Read-only source retrieval.
- Draft-only output.
- No email send.
- No CRM writeback.
- No browser or computer use.
- No file or system changes.
- Human review before customer, roadmap, support, or implementation action.

After creating the workflow, show me:
1. The workflow inputs.
2. The advanced/admin parameters.
3. The allowed tools.
4. The generated Search API request for the default TypeScript 7.0 run.
5. The review gate.
6. Any fields or permissions you could not create automatically.
```

## Acceptance Checklist

After Hermes creates the workflow, verify:

```text
Workflow is named Release-impact brief.
Visible inputs exist.
Advanced/admin inputs exist.
You.com Search is available.
Contents is available or clearly marked optional.
Research is optional, not required for every run.
No browser or computer use is enabled.
Output schema matches the runbook.
Review status defaults to Draft.
Needs Review triggers are configured or written into the workflow instruction.
The default TypeScript 7.0 run generates a Search request.
The workflow can show accepted sources and rejected sources.
```
