---
name: sprint-monitor
description: Apply automatically across projects for every major engineering sprint, milestone, multi-step feature, migration, release, large refactor or systemic bug fix, including resumed work and autonomous batches. Manage sprint planning, Gantt history, benchmarks, Ponytail reviews, status, retrospectives and carryover. Skip unrelated questions and standalone trivial edits.
---

# Sprint Monitor

Use one workflow per project. Read local instructions and existing trackers first. Reuse equivalent records. Keep status, history, comparison and release queries read-only. For a small fix in an active sprint update the affected item only. Do not deploy, post, spend, change CI or expand scope merely because monitoring is active.

## Before implementation

1. On first use, reconstruct accessible history from branches, tags, commits, PRs, issues, changelogs, code, tests, jobs and flags. Group work by outcome. Link each feature to functions and symbols with stable IDs, parent and source paths. Include partial, reverted and retired work. Document coverage, unavailable evidence, inferred groups and resume point. A commit proves activity only. Leave unknown dates empty. Separate observed milestones from estimates.
2. Reconcile open work with the current revision. Preserve original IDs, prior failed attempts, aging and reasons for deferral. Rank by user impact, urgency, risk, dependencies and effort. Keep release versions separate from sprint IDs.
3. **Show and save a kickoff before writing product code** for each sprint, including consecutive autonomous sprints. Give the user outcome, baseline revision, committed IDs, exclusions, dependencies, risks, carryover decisions and first action. For each criterion specify baseline, unit, direction, target, required status, test, environment and measurement window. Prefer existing targets. Label proposed thresholds and justify them. Do not move goalposts. Separate business KPIs requiring live data.
4. Continue authorized execution without waiting for routine approval. For planning-only requests stop after the brief.

## Execution and Ponytail

- When available use Ponytail for the smallest complete implementation, respecting its active mode. Trace all affected callers. Preserve required tests, safety, accessibility and monitoring. Use ponytail-review on substantial changes and ponytail-debt for relevant shortcut comments. Include both shortcut: and legacy ponytail: markers. Use ponytail-audit for authorized repository audits. Convert material findings into linked items with evidence, owner if known and next test. Deduplicate by cause. Never use ponytail-gain as product evidence or invoke task-to-pr automatically.
- If unavailable, state that once and perform equivalent scope, regression and debt checks directly. Never claim a tool ran without results.
- Update records at meaningful changes. Report current ID, result, uncertainty and next step. Checkpoint last command, result and next safe step before pausing. Reconcile concurrent changes on resume.
- For each defect record reproduction, expected vs actual, impact, environment, severity and suspected vs proven cause. Compare plausible fixes by impact, effort, reversibility, risk and distinguishing test. Log each attempted fix and result. Avoid repeating disproven approaches. Reproduce again and add regression coverage. Continue independent work if blocked.
- Benchmark comparable revisions, fixtures, loads, sample sizes and runs. Capture commands, environment, variation, evidence paths and revision or diff identifiers. Redact secrets. Report failures, skips, flaky tests and incomparable runs explicitly. Missing data is unknown. Invalidate affected evidence when code changes.

## Records and tools

Default to docs/production/ in the project. Use the bundled scripts/monitor.py with Python 3.10+ from the project root. Resolve the script relative to this skill. Run init once, edit ledger.json, run render after changes and check before close. Use --dir PATH before the action for another directory. Inspect existing files before writing. If scripts are unavailable or the tracker differs, maintain equivalent Markdown tables and validate manually. Keep one source of truth.

- Use {"sprints":[],"items":[]} and ISO dates. Each sprint has id, state (planned, active, closed), committed (frozen item IDs), results (per-ID snapshots at close). Each result has verdict (passed, failed, blocked, untested, partial), evidence (list of references), and for unmet work next (destination sprint ID or backlog), reason and test. Keep prior snapshots intact.
- Each item has id, title, sprint (current ID or backlog), build (planned, active, partial, implemented, removed), verification (untested, passed, failed, inconclusive), release, evidence (list), depends (IDs) and optional start, end, planned_start, planned_end, parent, blocker, owner, priority, history and next_action. Keep original sprint in history. Append state changes. Single observations use start only. Keep forecasts separate.
- Store metrics on items under kpis as a list of objects with name, baseline, target, actual, unit, required (boolean), verdict and evidence. Copy metrics into closeout snapshots. Require current passing evidence for every mandatory criterion. Distinguish merged, deployed and production-observed by direct evidence.
- Keep sprints/<id>.md with frozen kickoff, dated scope changes, benchmark table, checkpoints and final evaluation. Append corrections. Link dashboard.md, gantt.md and evidence. Inspect dates, evidence freshness and references manually even when check succeeds.

## Close each sprint

Show and save the evaluation before moving on. Report met, partially met, missed or inconclusive, user-visible capabilities, limitations and release recommendation. Give verified original IDs / original commitments (N/A if empty), additions and removals separately. Include KPI | baseline | target | actual | delta | verdict | evidence, test counts, regressions, confidence and lessons. Use percentage points for rates. Compare prior sprints only when comparable.

For every unmet commitment preserve ID, age, severity, attempts, next proposed fix, validation test, owner if known and destination or reason for backlog. Reopen regressions. Recheck destinations at next kickoff. Treat interruptions as checkpoints. Never claim background monitoring.

Recognize init, plan, start, status, gantt, benchmark, audit, retro, carryover, compare, resume and release as natural-language intents following $sprint-monitor. Release means assess readiness only.
