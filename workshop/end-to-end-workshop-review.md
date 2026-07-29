# End-To-End Workshop Review

## Clean Positioning

This workshop is intentionally focused:

```text
You.com grounds the workflow.
Hermes packages and governs the workflow.
Attendees leave with a reusable workflow card and an archetype-specific first run.
```

The earlier partner and integration menu has been removed from the main story. That makes the workshop easier to pitch, easier to run, and easier for attendees to understand.

## Workshop Promise

Build a governed, source-grounded workflow that a teammate can run repeatedly.

Attendees leave with:

- a recurring use case,
- a source policy,
- a You.com-backed output shape,
- a quality scorecard,
- a Hermes workflow card,
- a safety/review rule,
- an archetype-specific demo path and first run,
- and a two-week pilot plan.

## Flagship Demo

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

This demo works because it shows:

- why current source discovery matters,
- how official and reputable sources change trust,
- how the same source bundle can produce different role-specific outputs,
- why review rules are necessary,
- and how Hermes turns a successful prompt into a reusable workflow.

## Narrative Arc

1. Start with a recurring question.
2. Use You.com Search API to discover sources.
3. Use Search with livecrawl when discovery and full page content should happen together.
4. Use Contents for known URLs that need clean extraction.
5. Use Research for cited synthesis and structured output when depth matters.
6. Use Finance Research for finance-heavy archetypes.
7. Use MCP when You.com tools should be available inside Hermes or another agent surface.
8. Produce a concise cited answer or brief.
9. Format it for the target user.
10. Score the output.
11. Package the pattern as a Hermes workflow.
12. Define the review rule and two-week pilot.

## Why Use You.com If OpenAI Also Has Web Search

Use a complementary framing:

```text
OpenAI is the model and answer layer.
You.com is the source API layer.
Hermes is the governed workflow layer.
```

The workshop should not claim that OpenAI cannot search or cite sources. Instead, show where You.com adds workflow value:

- source candidates can be inspected before the final answer,
- domain and freshness policy can be treated as workflow configuration,
- known URLs can be extracted cleanly through Contents,
- finance-heavy use cases can route to Finance Research,
- agent workflows can access You.com through MCP,
- and Hermes can preserve these source rules for repeated team use.

Use `workshop/youcom-vs-openai-demo-examples.md` for two concrete examples:

- Product / engineering release-impact workflow.
- Sales / CS / founder finance-heavy meeting brief.

## Archetype Layer

After the live demo, keep the actionable use-case paths:

- Product: release-impact or market/customer signal brief.
- Engineering / solutions: technical change or vendor-readiness brief.
- Support / DevRel: trusted answer brief.
- Sales / GTM: account action brief.
- Customer Success: renewal or expansion risk brief.
- Founder: investor, partner, or target-customer brief.
- RevOps: standardized account research workflow.
- Partnerships: partner fit brief.
- AI Platform / Admin: governed workflow pilot.

Use `workshop/archetype-demo-cards.md` to make these actionable. Each card includes the demo question, inputs, You.com API path, output format, Hermes review rule, pilot metric, and conversion moment.

## What To Remove From The Live Version

Do not include these as main-track content:

- broad integration menus,
- unrelated automation paths,
- extra build/deployment tracks,
- research sidebars.

These can be handled as ad hoc follow-up if an attendee explicitly asks, but they should not appear in the main deck, event page, agenda, or tutorial.

## Hermes Capability To Showcase

The workshop should do justice to Hermes by showing governance, not just execution.

Emphasize:

- reusable workflow cards,
- owner and trigger,
- input schema,
- source policy,
- allowed and blocked behavior,
- output schema,
- review rules,
- audit notes,
- benchmark checks,
- pilot metrics,
- and safe permission design.

## Computer-Use Safety

Recommended attendee-facing line:

```text
You do not need to grant broad computer-use access on a work laptop today. We will start with APIs, sandbox accounts, read-only or draft-only outputs, and explicit human review.
```

Permission ladder:

1. Read-only source retrieval.
2. Draft-only output.
3. Human-approved write.
4. Narrow sandbox automation.
5. Computer use only when no safer API or workflow path exists.

## Canonical Agenda

1. Frame the trust job.
2. Map the You.com source layer.
3. Build the trusted output.
4. Map the workflow to archetype use cases.
5. Score quality and failure handling.
6. Fill the Hermes workflow card.
7. Design the two-week pilot.

## Canonical Supporting Docs

- `workshop/run-of-show.md`
- `workshop/hands-on-tutorial.md`
- `workshop/demo-flow.md`
- `workshop/archetype-use-cases.md`
- `workshop/archetype-demo-cards.md`
- `workshop/youcom-api-value-add.md`
- `workshop/youcom-vs-openai-demo-examples.md`
- `workshop/hermes-integration-playbook.md`
- `workshop/hermes-computer-use-safety-guide.md`
- `workshop/benchmark-demo-script.md`
- `templates/hermes-workflow-card-template.md`
- `templates/answer-quality-scorecard.csv`
