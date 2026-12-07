---
name: codex-repo-readiness
description: Audit a repository's Codex instructions, skills and configuration. Use for repo readiness reviews and preparation of the next local development session.
---

# Codex repository readiness

1. Confirm the repository root, target Codex client, Git status and requested scope. Read the root instructions, README and the nearest instructions for the target work.
2. Run `python -I <skill-dir>/scripts/validate_readiness.py <repository-root>`. Resolve the script relative to this skill's directory. It reports structural findings, including missing instruction references and malformed local configuration.
3. For each finding, explain its consequence and the smallest correction. When asked for an audit, inspect only. For an authorized setup, preserve existing instructions and show the proposed changes before applying them.
4. Check a representative launch location and identify the first verifiable task. Report structure, client discovery and runtime behavior based on the checks actually performed.
