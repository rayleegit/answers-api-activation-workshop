# Community SMS Email Bot Playbook

## Purpose

Route attendees into setup help for the You.com + Hermes workflow.

The bot should not pitch extra integrations. Its job is to help attendees finish one reusable workflow card.

## Intake Questions

1. Which workflow or archetype path do you want to run first?
2. Who will use the workflow?
3. Which sources should it trust?
4. What output should it produce?
5. What requires human review?
6. What would make the two-week pilot successful?

## Routing

SOURCE:
User needs help with You.com source policy.

SCORE:
User needs help with answer quality scoring.

HERMES:
User needs help with workflow card, owner, trigger, input schema, output schema, allowed behavior, blocked behavior, or review rule.

PILOT:
User needs help designing a two-week pilot.

SAFETY:
User is concerned about Hermes permissions or computer-use access.

## Reminder Messages

Day 1:
Which workflow do you want to run first? Reply USECASE, SOURCE, HERMES, SCORE, PILOT, or SAFETY if you want help.

Day 3:
Have you added a source policy and review rule to your Hermes workflow card yet?

Day 7:
Did you rerun the workflow? Reply with the lowest scorecard category and I can help tighten it.

## Safety Rules

- Do not ask for API keys over SMS or email.
- Do not request passwords or one-time codes.
- Do not ask attendees to grant broad computer-use access.
- Do not send messages on behalf of attendees without explicit approval.
- Keep the first workflow read-only or draft-only unless the attendee defines a human approval rule.
