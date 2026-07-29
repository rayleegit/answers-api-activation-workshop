# Demo Topic Selection

## Recommendation

Use TypeScript 7.0 as the flagship software-update demo.

## Why Not Use The Latest React Patch

As of July 29, 2026, the latest React release listed on GitHub is React 19.2.8, published July 21, 2026. It is useful context, but it is not the strongest teaching demo for this workshop because the release note is narrow: React Server Components decoding performance improvements. Fresh, yes. Rich enough for a PM/engineer workflow demo, not really.

React 19.2 is more feature-rich, with Activity, useEffectEvent, cacheSignal, Performance Tracks, and Partial Pre-rendering, but it shipped October 1, 2025, so it is not the latest React update. Use React as an optional alternate topic only if the room is mostly frontend engineers.

## Why TypeScript 7.0 Works Better

TypeScript 7.0 is a better default because it is:

- recent and substantial,
- released July 8, 2026,
- easy to explain to both PMs and engineers,
- source-rich, with official announcements and docs,
- benchmarkable through build and editor-latency claims,
- operationally useful, because teams must evaluate compatibility, defaults, deprecations, CI impact, editor impact, and rollout timing.

The official TypeScript announcement describes TypeScript 7 as a native Go port with typical full-build speedups between 8x and 12x, plus editor and memory improvements on large projects. It also gives attendees the right kind of skepticism to practice: the release has staged API support, side-by-side TypeScript 6 guidance, new defaults, hard errors for deprecated behavior, and parallelization controls that teams need to evaluate before rollout.

## Demo Question

```text
What changed in TypeScript 7.0, who is affected, and what should product managers and engineers each do next?
```

## Source Policy

Preferred sources:

- official TypeScript announcement and release notes,
- TypeScript docs and migration guidance,
- TypeScript GitHub or npm release metadata,
- reputable technical migration analysis.

Blocked sources:

- stale tutorials,
- SEO summaries without source links,
- unsupported performance claims,
- social posts that do not link to primary evidence.

Freshness:

- prefer sources from the TypeScript 7.0 release window,
- include older docs only when they explain compatibility or migration background.

## Workshop Moment

Ask attendees:

```text
Would this source bundle be enough to brief a PM on user impact and an engineering lead on migration risk?
```

Then show that You.com Search API can find the source candidates, Contents can read the official pages, Research can synthesize when needed, and Hermes can preserve the source policy, output schema, review rule, and pilot metric.

## Source Links

- React releases: https://github.com/react/react/releases
- React 19.2 announcement: https://react.dev/blog/2025/10/01/react-19-2
- TypeScript 7.0 announcement: https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/
