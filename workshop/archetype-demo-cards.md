# Archetype Demo Cards

## How To Use These

Run one flagship demo live, then let attendees choose one archetype card for their own hands-on build.

The flagship demo should remain the PM/engineer release-impact workflow. The other demos are short, actionable paths that show how the same You.com + Hermes pattern adapts to different users.

Each demo should produce:

- a source bundle,
- a cited answer or brief,
- a confidence and freshness note,
- a human review rule,
- and a Hermes workflow card.

## 1. Product Manager: Release-Impact Brief

Demo question:

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

Inputs:

```text
technology_or_product: TypeScript 7.0
audience: PM and engineering lead
freshness: latest stable release
preferred_sources: official docs, official blog, changelog, GitHub release notes
```

API path:

- Search API: discover official release notes, docs, changelogs, and recent technical analysis.
- Contents API: read the official release notes or upgrade guide.
- Research API: synthesize the impact if multiple sources need to be reconciled.
- MCP: expose the same retrieval path inside the Hermes workflow.

Output:

```text
Short answer:
What changed:
Who is affected:
PM brief:
Engineering checklist:
Claims and sources:
Freshness note:
Uncertainty note:
Review status: Draft
```

Hermes workflow card:

```text
Trigger: Major dependency, vendor, product, or platform release.
Review rule: Product or engineering owner reviews before roadmap or customer communication.
Pilot metric: Time saved per release-impact review and source quality score.
```

Conversion moment:

```text
This is the workflow every PM or technical lead wishes they had before a roadmap, migration, launch, or customer escalation.
```

## 2. Engineer / Solutions Builder: Vendor-Readiness Brief

Demo question:

```text
Is the latest version of [vendor/tool/framework] ready for our use case, and what implementation risks should we test first?
```

Inputs:

```text
vendor_or_tool:
use_case:
current_stack:
required_capabilities:
blocked_sources:
```

API path:

- Search API: find docs, changelogs, pricing pages, security notes, GitHub issues, and migration guides.
- Contents API: extract known docs and release notes into clean Markdown.
- Research API: synthesize tradeoffs, risks, and first tests.
- MCP: let an IDE or Hermes workflow call You.com while preserving source policy.

Output:

```text
Recommendation:
Readiness score:
Relevant capabilities:
Risks:
First tests:
Open questions:
Claims and sources:
Review status:
```

Hermes workflow card:

```text
Trigger: Before adopting or upgrading a vendor, framework, API, or integration.
Review rule: Engineering owner must approve any production recommendation.
Pilot metric: Fewer implementation surprises and faster vendor evaluation.
```

Conversion moment:

```text
Engineers do not need another generic answer. They need current docs, risk flags, and an implementation checklist they can trust.
```

## 3. Support / DevRel: Trusted Answer Brief

Demo question:

```text
What is the safest answer to this customer/developer question, and which sources support it?
```

Inputs:

```text
user_question:
product_area:
customer_context_allowed: yes/no
preferred_sources: docs, changelog, support article, public issue tracker
```

API path:

- Search API: find current docs, support pages, known issues, changelog entries, and forum threads.
- Contents API: read the official docs or support article.
- Research API: use only when the answer spans several documents or unresolved issues.
- MCP: package the source lookup as an agent-callable support workflow.

Output:

```text
Direct answer:
Supported steps:
Known limitations:
Escalation condition:
Sources:
Suggested reply draft:
Review status:
```

Hermes workflow card:

```text
Trigger: Recurring support, community, or developer question.
Review rule: Human review required before sending to a customer unless marked approved.
Pilot metric: Faster first draft, fewer unsupported answers, clearer escalation.
```

Conversion moment:

```text
This turns support quality into a repeatable workflow instead of relying on memory or stale docs.
```

## 4. Sales / AE: Account Action Brief

Demo question:

```text
What are the most important recent signals for [company], and what should an account team do before the next conversation?
```

Inputs:

```text
company:
website:
sales_motion: outbound/discovery/renewal/expansion
preferred_sources: company site, press releases, filings, credible news
```

API path:

- Search API: find company news, leadership changes, product announcements, partnerships, and market context.
- Contents API: read company pages, press releases, or relevant announcements.
- Research API: synthesize account context when sources are scattered.
- Finance Research API: use for public-company earnings, filings, and financial signals.

Output:

```text
Account snapshot:
Recent signals:
Likely priorities:
Relevant hooks:
Risks and unknowns:
Suggested next actions:
Claims and sources:
Review status:
```

Hermes workflow card:

```text
Trigger: Before outbound, discovery, renewal, or expansion.
Review rule: Rep reviews before external messaging.
Pilot metric: Better reply relevance and less prep time.
```

Conversion moment:

```text
Sales teams already do this research manually. The workshop shows how to make it consistent, sourced, and reusable.
```

## 5. Customer Success: Renewal Risk Brief

Demo question:

```text
What public signals suggest renewal risk or expansion opportunity for [customer], and what should the CSM review before the QBR?
```

Inputs:

```text
customer:
renewal_date:
account_goal:
public_sources_only: yes
```

API path:

- Search API: discover customer news, hiring, layoffs, launches, funding, leadership changes, and market pressure.
- Contents API: read relevant announcements or customer pages.
- Research API: synthesize risks and expansion hypotheses.
- Finance Research API: use for public-company financial signals when relevant.

Output:

```text
Customer context:
Risk signals:
Expansion signals:
QBR questions:
Recommended follow-up:
Claims and sources:
Review status:
```

Hermes workflow card:

```text
Trigger: Before QBR, renewal review, or escalation.
Review rule: CSM validates against internal account context before action.
Pilot metric: Fewer QBR blind spots and better prep consistency.
```

Conversion moment:

```text
The workflow gives CS a current outside-in view before they combine it with internal account context.
```

## 6. Founder: Investor Or Partner Prep

Demo question:

```text
What should I know before meeting [investor/partner/customer], and what angle is most relevant to them right now?
```

Inputs:

```text
person_or_company:
meeting_goal:
industry:
stage:
preferred_sources:
```

API path:

- Search API: find recent posts, investments, announcements, podcasts, company updates, and market context.
- Contents API: read specific pages the founder already cares about.
- Research API: synthesize meeting angles and open questions.
- Finance Research API: use when the target is a public company, fund, or market-heavy discussion.

Output:

```text
Meeting brief:
Recent signals:
Likely priorities:
Best angle:
Questions to ask:
Risks or unknowns:
Sources:
Review status:
```

Hermes workflow card:

```text
Trigger: Before investor, partner, or target-customer meetings.
Review rule: Founder reviews tone and claims before use.
Pilot metric: Less prep time and more relevant first conversations.
```

Conversion moment:

```text
Founders feel the value immediately because it saves prep time before high-leverage meetings.
```

## 7. RevOps / GTM Ops: Standardized Research Workflow

Demo question:

```text
How should our team consistently research accounts before weekly pipeline review?
```

Inputs:

```text
account_list:
sales_stage:
required_fields:
approved_sources:
blocked_sources:
```

API path:

- Search API: retrieve consistent company and news source candidates.
- Contents API: fetch known company pages or press releases.
- Research API: use for complex account summaries or market context.
- MCP: let Hermes expose only approved You.com tools and source policies to the team.

Output:

```text
Standardized account fields:
Recent signals:
Source links:
Missing evidence:
Review status:
```

Hermes workflow card:

```text
Trigger: Weekly pipeline review or account planning.
Review rule: Draft-only output; no CRM writeback until approved.
Pilot metric: More complete account notes and fewer unsupported claims.
```

Conversion moment:

```text
This is where individual research habits become a governed team workflow.
```

## 8. Partnerships: Partner Fit Brief

Demo question:

```text
Is [company] a strong partner candidate, and what integration or co-sell path is most plausible?
```

Inputs:

```text
partner_company:
partnership_goal:
target_customer:
preferred_sources:
```

API path:

- Search API: discover partner announcements, integration pages, customer segments, marketplace listings, and ecosystem signals.
- Contents API: read integration docs, partner pages, or API docs.
- Research API: synthesize fit, gaps, and next questions.
- MCP: package as a reusable partner-screening workflow.

Output:

```text
Partner fit:
Shared customer:
Integration surface:
Co-sell angle:
Risks:
Next questions:
Sources:
Review status:
```

Hermes workflow card:

```text
Trigger: Before partner outreach or ecosystem review.
Review rule: Partnerships owner reviews before external contact.
Pilot metric: Faster partner qualification.
```

Conversion moment:

```text
Partnerships teams get a practical screen before spending relationship capital.
```

## 9. AI Platform / Admin: Governed Workflow Pilot

Demo question:

```text
Is this source-grounded workflow safe enough for a two-week team pilot?
```

Inputs:

```text
workflow_name:
team:
data_allowed:
tools_allowed:
blocked_behavior:
review_owner:
```

API path:

- Search API: source discovery only from approved public or allowed domains.
- Contents API: known approved URLs only.
- Research API: allowed only when output requires cited synthesis and review.
- MCP: configure which tools are visible to Hermes or the agent surface.

Output:

```text
Pilot decision:
Allowed tools:
Blocked tools:
Source policy:
Human review rule:
Audit note:
Failure behavior:
Pilot metric:
```

Hermes workflow card:

```text
Trigger: Before approving a new team workflow.
Review rule: Admin or workflow owner approves before pilot.
Pilot metric: Safe reruns, low unsupported-claim rate, and clear user trust score.
```

Conversion moment:

```text
Admins see that this is not uncontrolled computer use. It is a narrow, inspectable, reviewable workflow.
```

## Demo Selection Guidance

For the live workshop:

```text
Primary live demo:
Product Manager release-impact brief.

Fast attendee adaptation:
Each attendee chooses one archetype card and fills the Hermes workflow card.

Follow-up office hours:
Help attendees run their chosen demo against their own company, product, customer, or workflow.
```

Do not run every demo live. The workshop converts when attendees can see their own first workflow clearly enough to try it after the event.
