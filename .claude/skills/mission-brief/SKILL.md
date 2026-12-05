---
name: mission-brief
description: Plan and deliver a small, evidence-backed change to the NASA Mission Control briefing. Use for any feature or fix in this project.
disable-model-invocation: true
---
# Mission brief workflow

1. Restate the user-visible outcome and list observable acceptance checks.
2. Read `CLAUDE.md` and the relevant files. If unfamiliar, delegate architecture mapping and external-source verification as separate reports.
3. Write a short plan before editing. Ask before expanding scope or adding dependencies.
4. Implement one coherent unit and preserve NASA attribution and safe text rendering.
5. Run `npm run check`, start the app, and inspect the affected state in a browser. Check the console.
6. Compare the result against each acceptance check. If it misses, make at most three focused correction rounds.
7. Summarize evidence, remaining limits, and a conventional atomic commit suggestion. Never push or change repository visibility without explicit user instruction.
