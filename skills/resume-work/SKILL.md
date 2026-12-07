---
name: resume-work
description: Recover interrupted Codex development after usage limits, context loss, or handoffs, reconstruct unfinished milestone work from repository evidence, and continue previously authorized implementation to completion. Use for requests to resume where Codex stopped; not for starting unrelated features.
---

# Resume Work

Recover enough evidence to continue the existing implementation, then finish the authorized milestone. A recovery summary alone does not satisfy default resume mode.

## Invocation and defaults

Native invocation: `$resume-work`. Recognize natural language such as “Continue from where Codex stopped” or “Recover the previous work and finish the milestone.” `/resume-work` is only an alias on interfaces that demonstrably expose skills as slash commands; it is not required. Do not install command shims or change Codex configuration.

Accept optional natural-language parameters in any order, with or without commas:

| Parameter | Default | Meaning |
| --- | --- | --- |
| repository | Current workspace repository | Use a supplied external path only when explicitly authorized. |
| milestone | Auto-detect | Explicit selection takes priority within binding project instructions. |
| context | Auto-recover | Supplied hints help locate evidence; they do not prove execution. |
| focus | Existing milestone | Narrow remaining authorized work; do not expand its scope. |
| mode | `resume` | `recover-only`: inspect/report without repository mutations. `verify-only`: inspect/validate existing implementation without feature edits. |
| verify | `targeted` | `thorough`: justified broader checks. `minimal`: smallest sufficient checks, including all mandatory checks. |

Examples: `$resume-work`; `$resume-work milestone: M3, context: API integration was partially completed, verify: targeted`; `$resume-work mode: recover-only`.

## Recover, continue, complete

1. Read [recovery-procedure.md](references/recovery-procedure.md) during recovery. Establish repository root, branch/HEAD, changes, worktrees, tooling, permissions, applicable `AGENTS.md`, and current milestone contracts. Recover only genuinely accessible session artifacts; fall back to repository evidence when history is unavailable.
2. Compare plans and reported progress with actual files and applicable verification. Distinguish planned, reported, implemented, partial, unverified, verified, remaining, and blocked work. Choose the earliest demonstrably unfinished dependency; do not invent an exact interruption point.
3. Before editing or retrying an operation, apply [safety-and-authorization.md](references/safety-and-authorization.md). Preserve staged, unstaged, untracked, unrelated, and unfamiliar work. Never automatically discard changes, switch branches/worktrees, overwrite unrelated content, or recreate completed implementations. Reconcile uncertain external effects before retrying.
4. In `resume` mode, continue ordinary authorized edits, debugging, and required tests immediately once scope and dependencies are established. Reuse implementation/artifacts. Finish dependent tasks within the existing architecture. Ask only for consequential missing scope, an unresolved overlap/decision, or an actual permission or approval gate. Do useful independent authorized work while blocked dependencies remain.
5. In `recover-only`, stop after read-only reconstruction. In `verify-only`, run permitted validation and report needed fixes without implementing them. Check commands for generated files, snapshots, hooks, or external effects; neither mode authorizes feature changes, destructive checks, or live writes.
6. Read [verification-and-reporting.md](references/verification-and-reporting.md) when choosing checks and reporting. Reuse only trustworthy applicable evidence, run sufficient affected checks, inspect the final diff, and compare acceptance criteria with final state. Stop at the authorized milestone boundary unless existing instructions explicitly authorize progression.

## Completion contract

Continue until the milestone is complete or a concrete blocker prevents safe progress. Time/context exhaustion is not completion. Do not create commits, push, deploy, publish, migrate live systems, or expand scope merely because work resumed; retain actual prior authorization and project gates.

Use the exact four-part final report in the verification reference: **1. Recovered State**, **2. Work Completed**, **3. Verification**, **4. Final Status**. Report evidence, limitations, and the next dependency concisely. Never fabricate session access, execution results, or successful checks.
