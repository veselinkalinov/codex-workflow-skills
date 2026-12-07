# Verification and reporting

## Evidence applicability

A prior pass is reusable only if its command, successful outcome, checked implementation, dependencies/configuration, environment, and acceptance scope are identifiable and still applicable. Evidence may include trustworthy logs tied to content/revision or CI records for the actual content. HEAD alone is insufficient when the working tree changed. A timestamp, checkbox, assistant claim, or command start alone is insufficient.

Changed relevant source, shared dependencies, lockfiles, configuration, environment, or tests can invalidate a pass. Rerun affected checks when applicability is uncertain. Failed/interrupted commands remain failed/unverified until successfully resolved; distinguish infrastructure from product failures.

Choose the smallest sufficient affected tests, integration checks, type checks, lint/build checks, smoke tests, contract validation, and artifact inspection. Always include mandatory project checks and milestone acceptance criteria. `minimal` never bypasses them. `targeted` does not omit mandatory full suites. `thorough` broadens relevant checks, not unrelated projects.

Broaden for shared dependencies, architectural/configuration changes, unexpected failures, stale evidence, uncertain regressions, or mandatory contracts. Do not rerun expensive historical validation solely because the chat restarted. Avoid repeating passes unless new changes/uncertainty justify it. Never fix failure by weakening acceptance criteria or deleting tests.

## Completion

Inspect the final diff/status against the baseline. Confirm implementation/dependencies are complete, acceptance criteria satisfied, mandatory checks passed, unrelated work/index state preserved, scope respected, and gates honored. Report missing/blocked checks; documenting a limitation does not make unmet mandatory acceptance complete.

In `verify-only`, status describes the existing milestone: Completed if demonstrably satisfied; Partially completed or Blocked otherwise, explicitly saying no feature changes were made. `recover-only` uses Recovery only. An already verified milestone needs no new implementation or still-valid checks.

Before another interruption, use existing permitted handoff records only when conventions allow; record concrete work, actual checks, and next dependency. Never claim completion because time/context/usage ended.

## Exact final execution report

Use these four headings and fields, concisely. This is the runtime resume-work report, not the installation report.

### 1. Recovered State

**Repository:** [Observed project/root]

**Active milestone:** [Evidence-backed milestone, or explicit uncertainty]

**Last verified completed work:** [Supported by applicable evidence; unknown if unavailable]

**Interrupted/incomplete work:** [Observed partial/unverified/remaining work]

**Resume point:** [Earliest unfinished dependency, or none if complete]

### 2. Work Completed

[Actually implemented/fixed this session, with relevant files; none for inspection-only execution. No chronological transcript.]

### 3. Verification

[Commands/checks with outcomes: Passed, Failed, Not run, Blocked, or Previously verified and still applicable. Identify reused evidence and applicability; meaningful limitations. Never imply an unexecuted check passed.]

### 4. Final Status

Choose one:

- **Completed:** Authorized milestone requirements satisfied.
- **Partially completed:** Specific remaining tasks; exact next dependency.
- **Blocked:** Concrete condition preventing safe continuation; exact next dependency and minimum needed decision/access.
- **Recovery only:** Explicit recovery without execution; next dependency if any.

Do not present unsupported reconstruction or private reasoning as evidence.
