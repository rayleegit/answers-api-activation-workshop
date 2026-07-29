# Slide-By-Slide Instructor Notes

Use with:

`outputs/youcom-hermes-workshop-outline.pptx`

The deck now has 13 slides and is designed to work as a walkthrough, not just a high-level outline. These notes are also embedded in the PowerPoint.

## Slide 1 - You.com + Hermes Workflow Studio

Purpose:

- Set the workshop as a hands-on build session.
- Establish the outcome: one source policy, one trusted output, one Hermes workflow card, one review rule, and one pilot metric.

Talk track:

```text
Today we are not trying to get one impressive AI answer. We are building a workflow a teammate can rerun, an admin can govern, and a team can pilot.
```

## Slide 2 - The Job Is Trust Plus Reuse

Purpose:

- Explain why one-off answers are not enough for repeated work.
- Prompt attendees to identify a recurring source-sensitive workflow.

Checkpoint:

```text
What recurring question do you or your team keep answering from memory even though the facts change?
```

## Slide 3 - Run The TypeScript 7.0 Impact Workflow

Purpose:

- Introduce the flagship demo.
- Show why TypeScript 7.0 creates a real source-grounding and governance exercise.

Teaching points:

- It has official sources.
- It has concrete performance claims.
- It has compatibility and rollout caveats.
- PMs and engineers need different outputs from the same source bundle.

[Sources]

- TypeScript 7.0 announcement: https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/
- React releases for latest patch context: https://github.com/react/react/releases

## Slide 4 - Search API Anchors The Source Layer

Purpose:

- Teach the API decision rule.
- Keep Search API central while explaining when deeper APIs matter.

Decision rule:

```text
Search for discovery.
livecrawl or Contents for page text.
Research for synthesis.
Finance for financial evidence.
MCP for Hermes access.
```

[Sources]

- You.com Search API: https://you.com/docs/guides/search
- You.com Contents API: https://you.com/docs/guides/contents
- You.com Research API: https://you.com/docs/guides/research
- You.com Finance Research API: https://you.com/docs/guides/finance-research
- You.com MCP server: https://you.com/docs/build-with-agents/mcp-server

## Slide 5 - Show Source Discovery Before Synthesis

Purpose:

- Make the source bundle visible before generating the answer.
- Show the difference between source candidates and final prose.

Live demo:

```text
TypeScript 7.0 official blog native compiler upgrade compatibility product engineering impact
```

Checkpoint:

```text
Which source would you trust most, and why?
```

## Slide 6 - Turn Source Choices Into Policy

Purpose:

- Convert source inspection into workflow rules.
- Show attendees how governance starts before the answer is written.

Call out:

- Preferred sources.
- Blocked sources.
- Freshness rule.
- Minimum evidence.
- Review triggers.
- Fail-safe behavior.

## Slide 7 - Produce A Trusted Output Contract

Purpose:

- Show the stable output schema.
- Separate sourced facts from recommendations.

Emphasize:

- PM lens: customer impact, roadmap implication, decision needed.
- Engineering lens: migration risk, systems to inspect, tests to run.
- Trust move: include claims, sources, freshness, uncertainty, and Draft status.

## Slide 8 - Use You.com When The Source Layer Must Be Explicit

Purpose:

- Handle the OpenAI comparison accurately.
- Avoid claiming domain filtering is unique to You.com.

Talk track:

```text
OpenAI is excellent for reasoning and final answer UX. You.com is useful when the source pipeline itself needs to be inspectable, controllable, and reusable as workflow policy.
```

[Sources]

- OpenAI web search docs: https://developers.openai.com/api/docs/guides/tools-web-search
- You.com Search API: https://you.com/docs/guides/search

## Slide 9 - Fill The Workflow Card Live

Purpose:

- Turn the demo from output into implementation.
- Make the workflow operational.

Minimum viable Hermes card:

- Owner.
- Trigger.
- Inputs.
- Source policy.
- Output format.
- Review rule.
- Pilot metric.

Checkpoint:

```text
Would you let a teammate rerun this workflow without you watching? If not, add the missing rule.
```

## Slide 10 - Avoid Broad Computer-Use Access

Purpose:

- Address work-laptop skepticism directly.
- Make clear computer use is not required for the workshop.

Safety position:

```text
Use APIs, sandbox accounts, draft-only outputs, and human review first.
```

Stay at permission levels 0-3 during the workshop.

## Slide 11 - Pick An Archetype Path

Purpose:

- Help each attendee choose a relevant first workflow.
- Show that the flagship pattern adapts across roles.

Prompt:

```text
Pick the row closest to your job and name one real workflow you will run this week.
```

## Slide 12 - Score The Source Layer Before Shipping

Purpose:

- Give attendees a practical trust gate.
- Score evidence quality instead of only judging prose.

Score:

- Correctness.
- Citation support.
- Freshness.
- Preferred domains.
- Failure handling.
- Human review fit.

## Slide 13 - Leave With One First Run

Purpose:

- Close with a concrete action.
- Route post-workshop help to Discord.

Final prompt:

```text
This week I will run:
My review rule is:
My success metric is:
I will review results on:
```

CTA:

```text
Join the Discord for setup help:
https://discord.gg/2C4WgryxSD?utm_source=luma
```
