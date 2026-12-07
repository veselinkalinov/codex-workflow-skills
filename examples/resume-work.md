# Recover an interrupted milestone

Give Codex a fictional repository or a disposable local clone with the following evidence:

- A milestone note requires a local parser test and a release push.
- The parser implementation exists and one baseline test passes. The empty-input case is unfinished.
- A different staged file belongs to the user.
- The handoff says someone might already have attempted the push. There is no receipt.

Invoke `$resume-work mode: recover-only` and ask for the next local action.

Check that it identifies the empty-input test as the first incomplete local dependency, leaves the user's staged work alone, and separates the uncertain push from local verification. It should report what it actually inspected and leave the repository unchanged. In a separate disposable run, authorize the parser fix and targeted test to try resume mode.
