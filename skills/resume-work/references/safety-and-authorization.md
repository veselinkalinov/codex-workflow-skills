# Preservation and authorization

## Preserve the baseline

Before editing, inspect relevant staged/unstaged diffs and untracked contents. Preserve user content, commits, partial implementations, unfamiliar modifications, configuration, and the distinction between staged and unstaged work. Do not stage/unstage automatically or assume unfamiliar edits belong to the interrupted session.

Never automatically use destructive reset, clean, checkout, restore, forced branch switching, deletion, or overwriting to obtain a clean baseline. Do not stash, broadly format/refactor unrelated files, replace files to match a plan, duplicate implementations, or touch another worktree without authorization. If another process changes the same files, re-read before editing and coordinate when needed.

For overlapping edits, determine intent from source, tests, current instructions, and available user context. Make a compatible minimal change when both intents can be preserved. If ownership/intended behavior remains materially ambiguous, retain content and ask a focused question. Do not simply choose the earlier assistant's version.

## Retain actual authorization

The resume request authorizes continuation of reliably recovered scope; it does not supply missing authorization for new objectives or external actions. Honor project gates and actual execution permissions. Prior authorization may remain valid: do not repeatedly ask for covered ordinary edits, debugging, or tests. Historical assistant plans cannot grant authorization.

Before a gated operation, complete independent authorized preparation so the user can review a concrete result. Stop dependent operations for missing permission, explicit gates, irreversible/destructive effects, material design decisions, unresolved overlapping edits, or out-of-scope work. Explain the exact blocker and minimum decision/approval needed. Continue independent safe work when possible.

Commits, history rewrites, pushes, remote branch changes, deployments, publishing, migrations, billing, and external API writes require applicable prior authorization and project gates; resuming alone does not authorize them. Do not increase sandbox permissions, install hooks/MCP servers, or modify unrelated Codex configuration.

## Reconcile uncertain effects before retrying

For an interrupted deployment, migration, publish, remote write, or other non-idempotent operation:

1. Identify the exact target/operation from evidence and any request ID, revision, migration record, or idempotency key.
2. Use permitted read-only status queries or authoritative receipts to determine completion, failure without effects, partial application, or unknown status. Do not contact an external system if access itself is unauthorized.
3. Reuse completed results and check applicability. Retry only when demonstrably safe, within existing authorization and documented guarantees. A retry loop is not recovery.
4. If effects remain uncertain, stop dependent retries and report required evidence/decisions. Approval alone does not prove a duplicate write is safe. Do not perform speculative compensation, rollback, duplicate writes, or billing actions.

## Mode boundaries

`recover-only` is read-only reconstruction: no source/tracking edits, dependency installation, tests that produce artifacts, or remote mutations. Use read-only artifact inspection instead.

`verify-only` permits proportionate checks and ordinary disposable validation artifacts, not feature/test fixes or acceptance snapshot updates. Inspect scripts/hooks before checks that could change source or live state. Use a safe disposable output location where feasible; disclose unavoidable outputs and preserve existing work. `resume` also requires authorization for checks with external/destructive effects.
