# Mission Control Lab

## Goal
Build a small, reviewable mission briefing that shows NASA's Astronomy Picture of the Day (APOD) and published Perseverance raw images, while teaching a team to use Claude Code deliberately: plan first, delegate bounded research, connect a source, and verify the result.

## Working agreements
- Keep one user-visible change per task and keep the current chat focused on that task.
- Read the relevant files before editing; prefer small changes with a clear reason.
- For unfamiliar code, ask the `codebase-guide` and `source-researcher` agents for separate, evidence-backed reports.
- Use `implementation-partner` for a bounded implementation only after the plan is agreed.
- Never invent NASA data. Keep attribution, source links, and the observation date visible.
- Treat remote API responses as untrusted data. Render text safely; do not inject response HTML into the page.
- Preserve the no-build, no-runtime-dependency design unless a change clearly needs a dependency.
- Run `npm run check` after code changes. Inspect the browser result and console before calling a visual change done.
- Do not push, publish, or change repository visibility unless the user explicitly asks.

## Commands
- `npm start` serves the app at http://localhost:4173.
- `npm run check` checks JavaScript syntax and runs the focused unit tests.
- `/mission-brief` guides an evidence-backed change from plan to verification.

## Data source
The local server uses NASA's current APOD WordPress endpoint and caches the response for one hour. The browser calls only `/api/apod`. Do not use the archived `/planetary/apod` endpoint. The Mars gallery uses NASA's public Perseverance raw-image feed through a fixed server-side proxy at `/api/mars-images`; validate media URLs to `mars.nasa.gov`, display capture and receipt dates separately, and label the gallery as delayed/public images rather than a live stream. Cache image metadata to avoid excessive requests. The project MCP Fetch server is restricted to NASA hosts and is separate from app data requests.

## Ready-to-ship checklist
- Requested behavior works at desktop and mobile widths.
- Loading, empty, malformed-response, and network-error states are understandable.
- `npm run check` passes.
- NASA content links to its source and attribution is retained.
- The diff is focused and the commit message describes the user-visible unit.
