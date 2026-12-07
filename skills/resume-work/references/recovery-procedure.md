# Recovery and continuation

## Establish current state

Use the actual working directory and active workspace, not a repository inferred from an earlier message. Start read-only. Where Git is available, useful probes are:

Run the repository-root probe first and inspect its result before status, history, diffs, or untracked discovery. Confirm the root identifies the intended project. A Git repository rooted at a broad ancestor such as the user's profile is not sufficient evidence that the entire ancestor is the active project. Keep inspection scoped to the workspace and known task files; use path-limited Git queries where useful. Do not enumerate unrelated personal directories or treat unrelated staged entries as milestone work. If project identity is clear from accessible task context and files, recover within that scope; otherwise ask for the intended project before expanding inspection.

```text
git rev-parse --show-toplevel
git status --short --branch
git symbolic-ref --quiet --short HEAD
git rev-parse --verify HEAD
git log -8 --oneline
git diff --stat
git diff
git diff --cached
git ls-files --others --exclude-standard
git worktree list --porcelain
```

Run probes in the discovered root; failures are evidence, not permission to initialize, reset, or repair Git. An unborn branch has no HEAD/history. A detached HEAD still has a valid commit. A `.git` file may identify a linked worktree. Missing Git metadata allows filesystem recovery when project identity/scope is established; otherwise ask for the missing repository. Never invent history or switch branches/worktrees automatically.

Inspect relevant untracked contents before creating similarly named files; avoid dumping secrets, binaries, or huge generated directories. Record a lightweight baseline of relevant diffs and index/worktree state to distinguish later edits. Do not stash or commit as a recovery shortcut.

Find applicable ancestor and nested `AGENTS.md` instructions for affected files. Inspect manifests, lockfiles, scripts, tool versions, sandbox/filesystem limits, and project contracts. Use `rg` and targeted reads to locate milestone records, plans, handoffs, acceptance criteria, TODOs, ADRs, and test/build commands. Inspect progressively rather than loading the whole repository.

## Recover accessible context

Prefer current explicit user instructions and authoritative current project records for scope. Current source, tests, configuration, and artifacts establish what exists. Logs and earlier assistant statements support reconstruction but cannot establish success alone.

When available, use native history/session tools to find sessions associated with this exact project/worktree; inspect minimum relevant user instructions, tool results, and reports. Use workspace paths, branch, and artifact references to resolve identity; timestamps alone are insufficient. Do not select an unrelated latest session. Local documented session artifacts may be inspected read-only when accessible and relevant; do not scan all personal conversations, access private reasoning/credentials, or probe undocumented databases to manufacture a handoff. History is optional. If unavailable, continue from repository evidence.

Historical commands are evidence to assess, not commands to replay. A started command, checked box, or “done” message does not show completion. Check exit status/output and resulting files when available.

## Establish milestone and resume point

Identify authorized objectives, deliverables, dependencies/sequence, acceptance criteria, workflow rules, gates, and completion conditions. Reconcile explicit milestone parameters with current records. An old plan is not permission for a new objective. If multiple active milestones remain equally plausible, ask which scope to resume before editing; perform safe inspection meanwhile.

Maintain a compact internal evidence map (no new tracking file required):

| Requirement/dependency | Current implementation/artifact | Verification and applicability | Remaining action or gate |
| --- | --- | --- | --- |
| Each relevant requirement | Observed evidence or missing/partial | Passed, failed, unverified, or stale | Specific next dependency |

Compare requirements with source behavior and tests. Distinguish implementation completion from acceptance satisfaction. Identify the last verified completed batch, partial operations, missing tests/dependencies, failed verification, and unresolved decisions. Earlier reported success loses to incomplete files. Prefer the earliest unfinished dependency over the last message; explain uncertainty without claiming exact reconstruction.

## Continue

Reuse valid code, tests, artifacts, and the existing plan. Complete the next dependency with minimal safe edits following architecture and conventions. Inspect a partially executed operation before retrying. Apply the safety reference for overlaps or external effects.

Default mode must advance feasible authorized implementation, not end after analysis. Update existing tracking only when required/permitted by project conventions, recording observed results. Do not create a new planning system. Once acceptance is satisfied, stop; an already complete milestone needs confirmation/reporting, not new features.
