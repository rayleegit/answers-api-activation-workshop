# Live Demo Runbook

## Demo Goal

Show how one changing question becomes a governed Hermes workflow.

```text
Question
-> Hermes parameter setup
-> You.com Search API source discovery
-> source inspection and source policy
-> optional Search livecrawl / Contents / Research
-> trusted output
-> quality score
-> Hermes workflow card with saved parameters
```

The audience should leave understanding exactly where to enter a prompt, how Hermes can hold the workflow parameters, which You.com API to call, what to copy from the response, and how to package the result in Hermes.

## Demo Question

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

## Demo Setup

Have these open before the workshop starts:

- Hermes, or a Hermes-shaped parameter worksheet if you do not have live Hermes access.
- A terminal, API client, or Postman workspace for live API calls, if you want to show the generated requests.
- A drafting surface: Hermes, a chat model, or a plain document where you can paste sources and prompts if Hermes is not live.
- A source worksheet: use a doc, spreadsheet, or the capture tables below.
- `templates/hermes-release-impact-workflow-creator-prompt.md`
- `templates/hermes-workflow-card-template.md`
- `templates/answer-quality-scorecard.csv`
- `workshop/archetype-demo-cards.md`

If you are calling the APIs live, set the key before attendees arrive:

```bash
export YDC_API_KEY="paste-your-key-here"
```

Do not show the API key on the projector. If you do not want to use a live key, show the request payloads and use a saved response bundle.

Endpoint note:

```text
Current You.com docs show Search and Contents examples on https://ydc-index.io.
Current You.com Research examples use https://api.you.com.
Check the latest docs before teaching in case host names or SDKs change.
```

## Teaching Surfaces

Use four visible surfaces during the live demo.

```text
1. Hermes parameter panel
   Use this as the front door for topic, audience, source policy, API path, and review settings.

2. API client or terminal
   Use this only to show the API call that Hermes parameters produce, or to run the call live.

3. Source worksheet
   Paste titles, URLs, snippets, freshness, and rejection notes here.

4. Hermes workflow card and output view
   Paste the successful pattern into the reusable workflow template and show the trusted output.
```

Where the prompt goes:

```text
Search API:
In Hermes-first mode, the user enters topic, audience, and source preferences in Hermes. Hermes maps those fields into the Search API query, freshness, count, include_domains, exclude_domains, or boost_domains parameters.

In terminal/API-client mode, the search prompt goes directly in the query parameter.

Research API:
In Hermes-first mode, Hermes builds the synthesis instruction from the workflow inputs and puts it in the Research API input field.

In terminal/API-client mode, the synthesis prompt goes directly in the input field.

Contents API:
There is no question prompt. Hermes passes known official URLs into the urls array and asks for markdown, html, and/or metadata.

Drafting model or Hermes:
The final instruction prompt goes in the main message, skill instruction, playbook instruction, or workflow instruction field.

Hermes workflow run:
The attendee's topic goes into workflow inputs, such as technology_or_release, audience, freshness_window, preferred_domains, and reviewer.
```

## API Decision Rule

Use this rule live and repeat it often:

```text
Hermes:
Use as the parameter console and workflow wrapper. The non-technical user fills out inputs; the workflow turns those inputs into API parameters.

Search API:
Use first. It discovers current source candidates and returns URLs, titles, snippets, metadata, and optional page content.

Search + livecrawl:
Use when you still want search discovery, but need full page Markdown or HTML on the returned results.

Contents:
Use when you already know the exact URLs and need clean page text.

Research:
Use when multi-source synthesis is worth the extra depth and latency.

MCP:
Use when You.com tools should be available inside Hermes or another agent workflow.
```

For the TypeScript demo, use this sequence:

```text
0. Set up Hermes and create the Release-impact brief workflow.
1. Set Hermes parameters.
2. Generate or inspect the Search API call for source candidates.
3. Use Search + livecrawl or Contents for official source text.
4. Use Research only if you want a cited synthesis pass.
5. Draft the trusted output.
6. Save the repeatable pattern in Hermes.
```

## Pre-Demo - Set Up Hermes And The Release-impact Brief

Purpose:

```text
Create the reusable Hermes workflow before asking attendees to run it.
```

Recommended path:

```text
Prompt Hermes to create the workflow first.
Then inspect and adjust the generated workflow using the checklist below.
Use the full workflow card template only as a fallback or audit reference.
```

Use this section before the workshop, or teach it live if the audience is hands-on and has Hermes access. The exact labels in Hermes may differ: workflow, skill, playbook, template, or card. The structure is the important part.

### Fast Path - Prompt Hermes To Create The Workflow

Use this if you want to avoid manual copy-paste.

Where to enter this:

```text
Open Hermes.
Start a new workflow creation chat, workflow builder, skill builder, playbook builder, or equivalent.
Paste the prompt from:
templates/hermes-release-impact-workflow-creator-prompt.md
```

What to say:

```text
Create this workflow for me. If any field, tool, permission, or review gate cannot be created automatically, list it clearly and ask me to confirm the missing setup.
```

After Hermes creates the workflow, inspect:

```text
Workflow name:
Release-impact brief

Inputs:
technology_or_release, audience, job_to_be_done, freshness_window, preferred_domains, blocked_domains, reviewer

Advanced/admin inputs:
api_path, search_query, result_count, source_mode, known_urls, content_formats, crawl_timeout, research_effort, output_schema

Allowed tools:
You.com Search, Contents, optional Research, Hermes drafting step

Blocked behavior:
No computer use, no browser control, no email send, no CRM writeback, no production action

Review gate:
Draft by default, Needs Review for weak sources or operational recommendations, Approved only after named human reviewer
```

Instructor script:

```text
The easiest way to teach this is to have Hermes scaffold the workflow from a structured prompt. The reusable template is still useful, but as a checklist, not as something every attendee has to copy by hand.
```

If Hermes cannot create workflow objects directly:

```text
Ask Hermes to generate the workflow spec instead.
Then paste or import that spec into the workflow builder.
Use the manual setup below only for the fields Hermes cannot create.
```

### 1. Create The Workspace Area

Where to click:

```text
Open Hermes.
Create or open a workspace/project for the workshop.
Name it:
You.com Source-Grounded Workflows
```

Create a folder or collection:

```text
Where:
Inside the Hermes workspace/project you just opened.
Look for the left sidebar, workflow library, collections area, or project assets area.

Folder:
Workshop workflows

Description:
Reusable, source-grounded workflows that use You.com for current web evidence and Hermes for parameters, review rules, and safe reuse.
```

If Hermes does not have folders or collections:

```text
Use a naming prefix instead:
[Workshop] Release-impact brief

Or add a tag/label:
workshop
source-grounded
you.com
```

Instructor script:

```text
I am starting by creating a place for workflows, not a one-off chat. This is what makes the pattern reusable after the demo.
```

### 2. Add The You.com Tool Connection

Recommended setup:

```text
Connection name:
You.com Source Tools

Credential:
YDC_API_KEY, stored as a secret or environment variable.

Allowed tool surface:
Search first.
Contents when selected URLs need clean page text.
Research only when multi-source synthesis is needed.
MCP only if Hermes supports MCP and the room benefits from seeing agent-native setup.
```

If Hermes supports HTTP/API tools, create these tool actions:

```text
Tool action:
youcom_search
Method:
GET or POST
Endpoint:
https://ydc-index.io/v1/search
Credential header:
X-API-Key: {{YDC_API_KEY}}

Tool action:
youcom_contents
Method:
POST
Endpoint:
https://ydc-index.io/v1/contents
Credential header:
X-API-Key: {{YDC_API_KEY}}

Tool action:
youcom_research_optional
Method:
POST
Endpoint:
https://api.you.com/v1/research
Credential header:
X-API-Key: {{YDC_API_KEY}}
```

If Hermes supports MCP servers, use this optional setup:

```text
MCP server name:
You.com MCP

Server URL:
https://api.you.com/mcp

Free Search trial profile, if appropriate:
https://api.you.com/mcp?profile=free

Expose only:
Search by default.
Contents or Research only if needed for the workflow.
```

Permission posture:

```text
Read-only source retrieval.
Draft-only output.
No email send.
No CRM writeback.
No browser or computer use.
No file or system changes.
Human review before customer, roadmap, support, or implementation action.
```

Instructor script:

```text
Hermes does not need broad computer-use access for this workshop. The safe default is a narrow source-tool connection, draft-only output, and a human review gate.
```

### 3. Create The Release-impact Brief Workflow

Where to click:

```text
In Hermes, choose New workflow, New skill, New playbook, or equivalent.
Name it:
Release-impact brief
```

Workflow description:

```text
Create a source-grounded brief for a major framework, vendor, API, or platform release. The workflow finds current source candidates with You.com, applies a source policy, reads official pages when needed, drafts a role-specific brief, and requires human review before external or operational use.
```

Trigger:

```text
Manual run by a PM, engineering lead, support lead, solutions engineer, founder, or admin.
Optional later: scheduled weekly monitoring for named vendors, frameworks, APIs, or competitors.
```

Audience:

```text
Primary:
Product managers and engineers.

Secondary:
Support, DevRel, solutions, founders, and AI workflow admins.
```

### 4. Add Workflow Inputs

Create these as visible user inputs:

```text
technology_or_release
Type: short text
Required: yes
Default: TypeScript 7.0
Help text: The release, vendor, product, framework, API, or market change to brief.

audience
Type: short text or dropdown
Required: yes
Default: Product managers and engineers
Help text: Who the output should be written for.

job_to_be_done
Type: long text
Required: yes
Default: Explain what changed, who is affected, and what each role should do next.
Help text: The decision or action this brief should support.

freshness_window
Type: dropdown
Required: yes
Default: year
Allowed values: day, week, month, year, custom date range
Help text: How recent sources should be.

preferred_domains
Type: comma-separated list
Required: no
Default: devblogs.microsoft.com, typescriptlang.org, github.com, npmjs.com
Help text: Domains to prefer or allow.

blocked_domains
Type: comma-separated list
Required: no
Default: low-quality SEO summaries, stale tutorials, unsourced social posts
Help text: Sources to reject or avoid.

reviewer
Type: person or short text
Required: yes
Default: Product or engineering owner
Help text: Human accountable for approving use.
```

Create these as advanced or admin inputs:

```text
api_path
Type: dropdown
Default: search_then_contents
Allowed values: search_only, search_with_livecrawl, search_then_contents, search_then_research

search_query
Type: long text
Default: TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact

result_count
Type: number
Default: 8
Minimum: 3
Maximum: 20 for the workshop

source_mode
Type: dropdown
Default: boost preferred domains
Allowed values: boost preferred domains, strict allowlist, exclude blocked domains

known_urls
Type: URL list
Default: blank until Search finds official URLs

content_formats
Type: multi-select
Default: markdown, metadata
Allowed values: markdown, html, metadata

crawl_timeout
Type: number
Default: 10
Allowed range: 1-60

research_effort
Type: dropdown
Default: standard
Allowed values: lite, standard, deep
Note: Do not use lite if using output_schema.

output_schema
Type: dropdown or hidden text
Default: release-impact brief
```

Instructor script:

```text
These fields are the difference between a prompt and a workflow. The user changes the topic and audience; the admin controls source policy, tool path, and review requirements.
```

### 5. Add The Workflow Steps

Create the workflow as a sequence of steps:

```text
Step 1:
Normalize inputs.
Output: resolved search query and source policy.

Step 2:
Call You.com Search.
Output: source candidates with title, URL, snippets, description, page_age, and domain.

Step 3:
Apply source policy.
Output: accepted sources, rejected sources, official-source coverage, and review triggers.

Step 4:
Fetch page content if needed.
Use Search + livecrawl when discovery and page text should happen together.
Use Contents when official URLs are already known.
Output: clean Markdown passages and metadata.

Step 5:
Optional Research synthesis.
Use only when the topic needs multi-source synthesis beyond the source bundle.
Output: cited synthesis and source list.

Step 6:
Draft the trusted output.
Output: release-impact brief in the required schema.

Step 7:
Score the output.
Output: answer-quality scorecard.

Step 8:
Gate the result.
Output: Draft, Needs Review, or Approved.

Step 9:
Save audit note.
Output: query, parameters, source list, rejected sources, final output, score, reviewer, and review status.
```

### 6. Paste The Core Hermes Instruction

Where to enter this:

```text
In the Hermes workflow instruction, system instruction, skill instruction, or playbook instruction field.
```

Instruction:

```text
You are running the Release-impact brief workflow.

Goal:
Create a source-grounded brief that explains what changed, who is affected, and what product managers and engineers should do next.

Workflow rules:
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
```

### 7. Configure Output Schema

Set the workflow output format to:

```text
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
```

### 8. Configure Review Gate

Use this gate:

```text
Default status:
Draft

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
```

### 9. Run A Setup Test

Before the live workshop, run this test in Hermes:

```text
technology_or_release:
TypeScript 7.0

audience:
Product managers and engineers

job_to_be_done:
Explain what changed, who is affected, and what each role should do next.

freshness_window:
year

source_mode:
boost preferred domains
```

Pass criteria:

```text
Search request is generated or visible.
At least one official TypeScript/Microsoft source appears.
Source worksheet can be filled from the response.
Official source can be read with Contents or livecrawl.
Final output follows the release-impact brief schema.
Review status remains Draft or Needs Review until human approval.
No writeback, browser, or computer-use permission is required.
```

If this test fails:

```text
No API key:
Use saved responses.

No official source:
Change source_mode to strict allowlist or add known_urls.

Too much noise:
Reduce result_count and use preferred_domains.

Output is too generic:
Add stronger job_to_be_done and require claims and sources.

Attendees are confused by API details:
Stay in Hermes and show only the generated query, source list, and output.
```

## Step 0 - Set Parameters In Hermes

Purpose:

```text
Make Hermes the no-code control panel for the workflow.
```

Use this step if you want the demo to feel easier for non-technical attendees. Instead of asking people to think in API parameters first, have them fill out workflow inputs in Hermes and then show how those inputs become You.com API parameters.

Where to enter this:

```text
In Hermes, create or open the Release-impact brief workflow.
Open the workflow inputs, parameter setup, skill config, or playbook variables area.
Enter the values below before running the workflow.
```

Hermes parameter set:

```text
workflow_name:
Release-impact brief

technology_or_release:
TypeScript 7.0

audience:
Product managers and engineers

job_to_be_done:
Explain what changed, who is affected, and what each role should do next.

api_path:
search_then_contents

search_query:
TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact

freshness_window:
year

result_count:
8

source_mode:
boost preferred domains

preferred_domains:
devblogs.microsoft.com, typescriptlang.org, github.com, npmjs.com

blocked_domains:
low-quality SEO summaries, stale tutorials, unsourced social posts

known_urls:
Leave blank until Search finds official URLs.

content_formats:
markdown, metadata

crawl_timeout:
10

research_effort:
standard, only if synthesis is needed

output_schema:
release-impact brief

reviewer:
Product or engineering owner

review_rule:
Human review required before roadmap, customer, support, or implementation action.
```

Parameter mapping:

```text
Hermes technology_or_release + job_to_be_done -> Search API query
Hermes freshness_window -> Search API freshness
Hermes result_count -> Search API count
Hermes preferred_domains + source_mode -> Search API boost_domains or include_domains
Hermes blocked_domains -> Search API exclude_domains or source rejection policy
Hermes known_urls -> Contents API urls
Hermes content_formats -> Contents API formats or Search livecrawl_formats
Hermes crawl_timeout -> Contents/Search crawl_timeout
Hermes research_effort -> Research API research_effort
Hermes output_schema -> final drafting prompt or Research API output_schema
Hermes reviewer + review_rule -> workflow review gate
```

Instructor script:

```text
Hermes is doing the friendly part: it lets a teammate set topic, source rules, freshness, and review requirements without remembering API parameter names. The You.com APIs still do the source work behind the scenes.
```

## Step 1 - Call Search API For Source Discovery

Purpose:

```text
Find the sources before asking the model to write the answer.
```

Where to enter the prompt:

```text
Recommended:
Enter the topic and search_query in Hermes, then show the generated Search API request.

API-client fallback:
Put the demo question or search query directly in the Search API query parameter.
```

Search query:

```text
TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact
```

Basic request:

```bash
curl -G "https://ydc-index.io/v1/search" \
  -H "X-API-Key: $YDC_API_KEY" \
  -d count=8 \
  -d freshness=year \
  --data-urlencode "boost_domains=devblogs.microsoft.com,typescriptlang.org,github.com,npmjs.com" \
  --data-urlencode "query=TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact"
```

What to show in the response:

- `results.web[].title`
- `results.web[].url`
- `results.web[].description`
- `results.web[].snippets`
- `results.web[].page_age`, when present
- `metadata.latency`, when present

Instructor script:

```text
I am starting with Search API because a governed workflow needs source candidates before it needs prose. The API is giving us inspectable evidence artifacts: URLs, snippets, metadata, and freshness signals.
```

Copy from the response into the source worksheet:

```text
Official source:
URL:
Snippet that supports the claim:
Freshness or page age:
Why this source is trusted:

Recent source:
URL:
Snippet that supports the claim:
Freshness or page age:
Why this source is useful:

Secondary source:
URL:
Snippet that supports the claim:
Why this source is useful or limited:

Rejected source:
URL:
Reason rejected:
```

Ask attendees:

```text
Which source here would you trust most, and why?
Which source would you reject before it reaches the final answer?
```

## Step 2 - Apply Source Policy Before Drafting

Purpose:

```text
Turn a source list into a governed source bundle.
```

Use this policy live:

```text
Preferred sources:
Official TypeScript announcement, TypeScript docs, changelog, GitHub or npm release metadata, reputable technical migration analysis.

Blocked sources:
Low-quality SEO summaries, stale tutorials, unsourced social posts.

Freshness:
Prefer sources from the relevant release window.

Minimum source count:
At least 3 sources, including 1 official source when available.

Human review triggers:
Migration risk, changed defaults, deprecated targets, editor/tooling compatibility, or production build changes.
```

Instructor script:

```text
This is where the workflow starts becoming governable. We are not just accepting whatever the model says. We are defining which sources count before the output exists.
```

If a strong official source is missing, say:

```text
The workflow should not pretend confidence. It should say official-source coverage is incomplete and mark the output for review.
```

## Step 3 - Add Page Depth With Search + Livecrawl

Purpose:

```text
Keep the Search API flow, but ask You.com to return full page content for the discovered results.
```

Use this when:

- Search snippets are promising but not enough to support the claims.
- You want discovery and page reading in one API call.
- You want Markdown for a downstream LLM prompt.

Where to enter the prompt:

```text
The prompt still goes in query.
Set livecrawl to web and livecrawl_formats to markdown.
```

Request:

```bash
curl -X POST "https://ydc-index.io/v1/search" \
  -H "X-API-Key: $YDC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact",
    "count": 5,
    "freshness": "year",
    "boost_domains": ["devblogs.microsoft.com", "typescriptlang.org", "github.com", "npmjs.com"],
    "livecrawl": "web",
    "livecrawl_formats": ["markdown"],
    "crawl_timeout": 10
  }'
```

What to show:

- The same search result fields from Step 1.
- `results.web[].contents.markdown`, when present.

Copy forward:

```text
Source title:
URL:
Markdown passage supporting claim 1:
Markdown passage supporting claim 2:
Passage that creates caveat or uncertainty:
```

Instructor script:

```text
This is the point where Search becomes more than a list of links. The workflow can keep discovery inspectable while also retrieving page text that can be fed into the next prompt.
```

## Step 4 - Use Contents For Known Official URLs

Purpose:

```text
Read a specific source when you already know the URL.
```

Use Contents instead of livecrawl when:

- You already selected the official announcement, docs page, changelog, or GitHub release page.
- You want to fetch up to 10 known URLs directly.
- You want clean Markdown without running another search query.

Where to enter the prompt:

```text
There is no question prompt in Contents.
Paste known URLs into the urls array.
Set formats to markdown and metadata for source attribution.
```

Request:

```bash
curl -X POST "https://ydc-index.io/v1/contents" \
  -H "X-API-Key: $YDC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "urls": [
      "https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/"
    ],
    "formats": ["markdown", "metadata"],
    "crawl_timeout": 10,
    "max_age": 86400
  }'
```

If that exact URL is not available from Search results, replace it with the official URL found during Step 1.

What to show:

- `title`
- `url`
- `markdown`
- `metadata.site_name`, when present

Copy forward:

```text
Known URL:
Title:
Publisher or site:
Key passage:
Claim supported:
Any caveat:
```

Instructor script:

```text
Contents is what I use after source selection. Search helped us discover candidates. Contents helps us read the known pages cleanly.
```

## Step 5 - Use Research For Cited Synthesis

Purpose:

```text
Ask You.com to synthesize across sources when the answer needs more than raw search results or selected page text.
```

Use Research when:

- The question spans multiple sources.
- You want a natural-language answer with source-backed claims.
- You want `source_control` for domains, recency, or geography.
- You want structured output for downstream workflow steps.

Where to enter the prompt:

```text
Put the synthesis instruction in input.
Put domain and freshness rules in source_control.
```

Request:

```bash
curl -X POST "https://api.you.com/v1/research" \
  -H "X-API-Key: $YDC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "input": "What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next? Prefer official sources and identify rollout caveats.",
    "research_effort": "standard",
    "source_control": {
      "boost_domains": ["devblogs.microsoft.com", "typescriptlang.org", "github.com", "npmjs.com"],
      "freshness": "year"
    }
  }'
```

What to show:

- `output.content`
- `output.sources`
- citations or source references
- latency or task behavior, if visible in your client

Copy forward:

```text
Synthesis claim:
Supporting source URL:
Citation or source reference:
Confidence:
Caveat:
Needs human review? yes/no
```

Instructor script:

```text
Research is the synthesis layer. I still want the source policy visible, but now I am asking the API to do more reading and reasoning before I draft the final workflow output.
```

Optional structured Research request:

```bash
curl -X POST "https://api.you.com/v1/research" \
  -H "X-API-Key: $YDC_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "input": "What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next? Prefer official sources and identify rollout caveats.",
    "research_effort": "standard",
    "source_control": {
      "boost_domains": ["devblogs.microsoft.com", "typescriptlang.org", "github.com", "npmjs.com"],
      "freshness": "year"
    },
    "output_schema": {
      "type": "object",
      "properties": {
        "short_answer": {"type": "string"},
        "what_changed": {"type": "array", "items": {"type": "string"}},
        "who_is_affected": {"type": "array", "items": {"type": "string"}},
        "pm_brief": {"type": "array", "items": {"type": "string"}},
        "engineering_checklist": {"type": "array", "items": {"type": "string"}},
        "claims_and_sources": {"type": "array", "items": {"type": "string"}},
        "compatibility_caveats": {"type": "array", "items": {"type": "string"}},
        "freshness_note": {"type": "string"},
        "uncertainty_note": {"type": "string"},
        "review_status": {"type": "string"}
      },
      "required": [
        "short_answer",
        "what_changed",
        "who_is_affected",
        "pm_brief",
        "engineering_checklist",
        "claims_and_sources",
        "compatibility_caveats",
        "freshness_note",
        "uncertainty_note",
        "review_status"
      ],
      "additionalProperties": false
    }
  }'
```

Teaching note:

```text
Do not use research_effort: "lite" with output_schema. Use standard or deeper.
```

## Step 6 - Build The Source Bundle

Purpose:

```text
Create the exact evidence block that the final drafting prompt will use.
```

Paste this into the source worksheet or drafting surface:

```text
SOURCE BUNDLE

Question:
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?

Source policy:
- Prefer official TypeScript, Microsoft, GitHub, npm, and reputable technical sources.
- Reject low-quality SEO summaries, stale tutorials, and unsourced posts.
- Prefer sources from the relevant release window.
- Require human review for migration risk, changed defaults, deprecated targets, editor/tooling compatibility, or production build changes.

Sources used:
1. [Title]
   URL:
   Date or freshness:
   Supporting snippets/passages:
   Claims supported:

2. [Title]
   URL:
   Date or freshness:
   Supporting snippets/passages:
   Claims supported:

3. [Title]
   URL:
   Date or freshness:
   Supporting snippets/passages:
   Claims supported:

Rejected sources:
1. [Title]
   URL:
   Reason rejected:
```

Instructor script:

```text
This source bundle is the handoff between retrieval and generation. If someone audits the workflow later, they can inspect what went in before they debate what came out.
```

## Step 7 - Enter The Final Drafting Prompt

Purpose:

```text
Turn the source bundle into a trusted output while preserving review rules.
```

Where to enter this:

```text
If using Hermes live:
Paste this into the workflow, skill, playbook, or agent instruction field that controls the final drafting step.

If using a chat model:
Paste this as the user message after the source bundle.

If using a doc:
Paste this below the source bundle and generate the response with your preferred model later.
```

Prompt:

```text
Use only the source bundle below. Do not use outside knowledge.

Task:
Create a release-impact brief for product managers and engineers.

Rules:
- Separate sourced facts from recommendations.
- Every factual claim must map to a source in the source bundle.
- If the source bundle is weak, stale, or missing an official source, say so.
- Do not recommend production changes without human review.
- Keep the answer concise enough to scan in 3 minutes.

Output exactly in this format:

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

Review status:
Draft. Human review required before external use or team action.
```

Instructor script:

```text
Notice that recommendations are separate from sourced facts. That separation is what makes the output safer to reuse.
```

## Step 8 - Compare Against An OpenAI-Only Path

Say:

```text
OpenAI can produce a strong cited answer with web search. The reason to add You.com here is that we want the source pipeline itself to be inspectable and governable: source candidates, source policy, domain controls, freshness controls, selected URL extraction, and a repeatable handoff into Hermes.
```

Example to hammer home:

```text
If the final paragraph looks good but came from stale blogs, the workflow fails.
If the source bundle is official, fresh, inspectable, and review-gated, a teammate can rerun it with more confidence.
```

Ask:

```text
Would you rather govern the final paragraph, or govern the source pipeline that creates the paragraph?
```

## Step 9 - Score The Output

Use:

`templates/answer-quality-scorecard.csv`

Score live from 1 to 5:

```text
Correctness:
Citation support:
Freshness:
Official-source coverage:
Latency:
Formatting:
Failure handling:
Human review fit:
```

Ask:

```text
What would need to improve before a teammate could rerun this without you watching?
```

If the score is below 4 on citation support, freshness, or official-source coverage, rerun Search with tighter parameters:

Hermes-first move:

```text
In Hermes, change source_mode from "boost preferred domains" to "strict allowlist".
Then rerun the workflow or inspect the new generated Search API request.
```

```bash
curl -G "https://ydc-index.io/v1/search" \
  -H "X-API-Key: $YDC_API_KEY" \
  -d count=8 \
  -d freshness=year \
  --data-urlencode "include_domains=devblogs.microsoft.com,typescriptlang.org,github.com,npmjs.com" \
  --data-urlencode "query=TypeScript 7.0 official migration compatibility"
```

Teaching note:

```text
Use include_domains when the workflow must stay inside a strict allowlist. Use boost_domains when you prefer trusted domains but still want discovery.
```

## Step 10 - Save The Workflow In Hermes

Purpose:

```text
Save the parameters, tool boundaries, output format, and review rules so a non-technical teammate can rerun the workflow.
```

Where to enter this:

```text
In Hermes, create a new skill, playbook, workflow, or workflow card depending on the workspace terminology.
Paste the fields below into the reusable workflow definition or parameter setup.
If Hermes supports tool permissions, expose only the You.com tools needed for this workflow.
```

Live example:

```text
Workflow name:
Release-impact brief

Owner:
Product or engineering lead

Human user:
PM, engineering lead, support lead, or solutions engineer

Trigger:
Major framework, vendor, API, or platform release

Inputs:
- technology_or_release
- audience
- job_to_be_done
- api_path
- search_query
- freshness_window
- result_count
- source_mode
- preferred_domains
- blocked_domains
- known_urls
- content_formats
- crawl_timeout
- research_effort
- output_schema
- reviewer

Default input values:
- audience: Product managers and engineers
- job_to_be_done: Explain what changed, who is affected, and what each role should do next.
- api_path: search_then_contents
- search_query: TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact
- freshness_window: year
- result_count: 8
- source_mode: boost preferred domains
- preferred_domains: devblogs.microsoft.com, typescriptlang.org, github.com, npmjs.com
- blocked_domains: low-quality SEO summaries, stale tutorials, unsourced social posts
- known_urls: blank until Search finds official URLs
- content_formats: markdown, metadata
- crawl_timeout: 10
- research_effort: standard, only if synthesis is needed
- output_schema: release-impact brief

You.com APIs used:
- Search API for source discovery
- Search + livecrawl when discovered results need page text
- Contents when official URLs are known
- Research when multi-source cited synthesis is needed

Allowed tools:
- You.com Search
- You.com Contents
- You.com Research, optional
- Hermes drafting step

Blocked behavior:
- No external customer messaging
- No production change recommendations
- No system writeback
- No browser or computer use unless separately approved

Source policy:
Prefer official docs, changelogs, release notes, GitHub/npm metadata, and reputable technical sources.

Output schema:
Short answer, what changed, who is affected, PM brief, engineering checklist, claims and sources, rejected sources, caveats, freshness, uncertainty, follow-up questions, review status.

Human review rule:
Product or engineering owner reviews before roadmap, customer, support, or implementation action.

Audit note:
Save query, source list, rejected sources, output, scorecard, and reviewer.

Saved parameter note:
Save source_mode, preferred_domains, blocked_domains, freshness_window, result_count, known_urls, content_formats, crawl_timeout, research_effort, and output_schema so the next run is repeatable.

Benchmark checks:
Correctness, citation support, freshness, official-source coverage, latency, formatting, failure handling, human review fit.

Two-week pilot metric:
Four successful reruns with average score of 4 or higher and at least one team decision supported.
```

Instructor script:

```text
Hermes is where this stops being a demo and starts becoming operational. The non-technical user only needs inputs. The admin gets tool boundaries, source rules, review rules, and an audit trail.
```

## Optional - Add You.com MCP Context Server

Use this only if it adds value for the room. Do not derail the core demo.

Purpose:

```text
Let Hermes or another agent surface call You.com tools through MCP instead of custom HTTP calls.
```

Teaching version:

```text
If Hermes supports MCP servers in your environment, add the You.com MCP server, expose only the tools needed for this workflow, and keep the workflow read-only or draft-only.
```

Configuration notes:

```text
MCP server:
https://api.you.com/mcp

Free Search trial profile, if appropriate for the demo:
https://api.you.com/mcp?profile=free

Tool exposure:
Start with Search.
Add Contents or Research only if the workflow needs them.
Avoid unrelated tools in the first pilot.
```

Instructor script:

```text
MCP is useful when the agent should have source-grounding tools available inside its normal workflow. It is not a reason to loosen permissions. The same source policy and review rules still apply.
```

## Step 11 - Map To Attendee Archetypes

Point to:

`workshop/archetype-demo-cards.md`

Say:

```text
The workflow pattern stays the same. The trigger, source policy, and output format change by role.
```

Ask attendees to choose:

```text
My archetype:
My first workflow:
My review rule:
My success metric:
```

Use examples:

```text
Product:
Release-impact brief for a dependency, vendor, or market change.

Engineering:
Technical readiness brief for a framework, API, SDK, or infrastructure update.

Support / DevRel:
Trusted answer brief for a recurring customer or developer question.

Sales / Founder:
Meeting-prep brief grounded in current company, product, and market signals.

AI Platform / Admin:
Governed workflow pilot with explicit tool permissions, source policy, and review gates.
```

## Fallback If Live Calls Fail

Use this script:

```text
The API call is not the workshop. The workflow is the workshop. We can still inspect a saved source bundle, define the source policy, score the output, and package the workflow in Hermes.
```

Then continue with:

1. A manually gathered source list.
2. The trusted output format.
3. The Hermes workflow card.
4. The quality scorecard.
5. The two-week pilot plan.

Do not spend more than 3 minutes debugging live API credentials in front of the room. If the key, network, or endpoint fails, switch to the saved response and keep teaching the workflow.

## Closing Prompt For Attendees

```text
Before you leave, write down one workflow you will run this week:

Workflow:
First input:
Preferred sources:
Blocked sources:
Human review rule:
Success metric:
```

Close with:

```text
The win is not one polished answer. The win is a source-grounded workflow that another person can run, inspect, govern, and improve.
```
