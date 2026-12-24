# Sprint Monitor for Codex

See what shipped, what passed its benchmarks and what needs another sprint. Sprint Monitor keeps a project history in your repository. It works independently or alongside [Ponytail](https://github.com/DietrichGebert/ponytail).

## Features

- **Before each sprint** — user outcome, scope, risks, frozen commitments, baseline and acceptance tests.
- **During work** — current item, blockers, decisions, failed experiments and resumable checkpoints.
- **After each sprint** — verified delivery ratio, KPI deltas, regressions, release recommendation and next tests.
- **Production history** — stable feature and function IDs, planned and observed dates, dependency table and Mermaid Gantt charts. Unknown dates stay unknown.
- **Carryover** — preserve the original result when an item moves into a later sprint.
- **Ponytail integration** — Codex uses available implementation, review and debt instructions. It records actionable findings without posting to GitHub. No Ponytail dependency or configuration changes.
- **Local checks** — catch duplicate IDs, dependency cycles, missing evidence, incomplete handoffs, invalid dates and stale generated views.

## Install across existing and future projects

Requires Codex with local skills enabled and Python 3.10 or later. No pip dependencies. Review [install.py](install.py) before running it. Download the repository using **Code → Download ZIP** and extract it, or clone it.

~~~sh
git clone https://github.com/Greenerre/sprint-monitor.git
cd sprint-monitor
python install.py
~~~

Use `py -3` on Windows or `python3` on macOS/Linux if needed. Run as your normal user. The installer copies the [skill](sprint-monitor/SKILL.md) to `~/.agents/skills/sprint-monitor` and adds a marked rule to `$CODEX_HOME/AGENTS.md` (default `~/.codex/AGENTS.md`). A nonempty AGENTS.override.md takes precedence. A backup is printed before an existing instruction file changes. Repeating the same installation preserves the rule once. Local project instructions can affect activation.

**One project only** — run `python install.py --project "/path/to/project"` instead. This writes to that project's .agents/skills and active instruction file. Choose one scope to avoid duplicate discovery.

**Manual installation** — copy the inner sprint-monitor folder, including agents and scripts, to the skills directory above and append the following to the active instruction file.

> For every major engineering sprint, milestone, release, multi-step feature, migration, large refactor or systemic bug fix, load $sprint-monitor before implementation. Show kickoff and closeout for each sprint. Preserve evidence, Gantt history and unresolved work across sessions. Use Ponytail when available. Keep status requests read-only and skip unrelated trivial changes.

## Verify and use

Open a fresh Codex conversation in a project and ask without naming the skill.

> Plan a major engineering sprint. Without modifying files, identify which sprint instructions apply and explain the evidence needed to close a failed commitment.

Expect a kickoff, a verification plan and a carryover rule. If missing, check the printed paths, active overrides, local instructions and skill availability. Explicit invocation works with `$sprint-monitor`.

| Ask Codex | Result |
| --- | --- |
| $sprint-monitor init — reconstruct this project's history without changing application code | Baseline, gaps and timeline |
| $sprint-monitor plan the next release | Priorities, dependencies and targets |
| $sprint-monitor status | Read-only progress report |
| $sprint-monitor benchmark the export workflow | Reproducible measurements and limitations |
| $sprint-monitor retro and carryover | Delivery score and remaining work |
| $sprint-monitor compare the last two sprints | Comparable KPI trends |
| $sprint-monitor release readiness | Assessment only |

These are prompts. The skill runs during Codex work. It does not run a background service, scan every repository during installation, deploy or enable GitHub workflows.

## Example closeout

Illustrative data from a fictional export feature.

| ID | KPI | Before | Target | After | Verdict |
| --- | --- | --- | --- | --- | --- |
| F1 | Export p95 | 900 ms | ≤400 ms | 520 ms | Missed |
| F2 | Missing rows | 12 | 0 | 0 | Passed |

**1/2 verified.** Carry F1 to S2. Batching reduced latency by 380 ms. Profile serialization before changing the database. Rerun the same workload and record p95.

## Records and validation

Codex maintains `docs/production/ledger.json` and `sprints/<id>.md` in the working project. The Python helper generates dashboard.md and gantt.md from the ledger. Keep custom notes in sprint reports. The [skill instructions](sprint-monitor/SKILL.md) describe the fields and [tests](test_monitor.py) include a two-sprint example.

From a product repository, substitute the installed script path for SCRIPT.

~~~sh
python SCRIPT init
# Ask Codex to populate the ledger before rendering.
python SCRIPT render
python SCRIPT check
~~~

Run init once. It refuses to overwrite a ledger. Check compares generated views and validates structure. Codex must still review the underlying evidence, KPI comparisons and release environment. Keep secrets and customer data out of tracked records. Run `python -B test_monitor.py` from this distribution's root to test locally.

## Update or remove

For an update, move the old skill folder outside the discovery path, review changes and rerun the installer. Back up custom edits first. To uninstall, move the skill folder out of the discovery path and remove only the block from `<!-- sprint-monitor:begin -->` through `<!-- sprint-monitor:end -->` in the printed instruction file. For a manual install remove your own paragraph. Project history remains available.

[Codex skills](https://developers.openai.com/codex/skills/) · [Instruction precedence](https://developers.openai.com/codex/guides/agents-md/)
