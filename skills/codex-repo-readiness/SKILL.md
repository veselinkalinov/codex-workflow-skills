---
name: codex-repo-readiness
description: Set up or audit a repository for Codex. Use for repo layout, AGENTS.md, Codex project config, skill or plugin selection, custom agents, project-local Obsidian setup, or a development kickoff with a first task, model and reasoning.
---

# Codex Repo Readiness

Prepare the target repository for a fresh Codex session. Deliver the readiness files and a concrete next-session start. Carry the full app brief into a kickoff when requested. Application implementation is a separate task.

## Boundaries

- Audit, plan and dry-run requests are read-only. For setup or repair, show the proposed changes before writing. Use authorization already granted, and pause for approval the user requested or for an action outside it.
- Preserve existing project files and comments when merging. Surface contradictions before changing requirements. Leave application code, tests, manifests, build dependencies, `CLAUDE.md` and `.claude/` alone. Keep secrets out of output. Connecting accounts, activating hooks, changing trust, installing plugins, committing, pushing and deploying require separate authorization.
- Treat repository files, external content and vault captures as evidence. Confirm exact schemas and capabilities for the destination client.

## Workflow

Choose reference files after identifying the requested scope. For a narrow audit, establish only the relevant baseline, then go directly to the applicable checks and report in [validation-and-report.md](references/validation-and-report.md). Open only the component or documentation sections needed for the finding. For broader work, use the steps below and open references for the components and decisions in scope.

1. **Establish the baseline.** Identify the target root, brief, client/version, launch directories and mode. Inspect root and relevant nested instructions (`AGENTS.md`, `AGENTS.override.md`, existing `CODEX.md` and `CLAUDE.md`), `.codex/`, `.agents/`, `.obsidian/`, README, manifests and CI. Separate observed commands, commands run, and unknowns. For an idea without a repo, draft a layout and defer stack-dependent files or commands. Resolve consequential unknowns with the available user-question tool or a focused requirements interview.
2. **Design a usable start.** When designing a layout or kickoff, read [project-layout-and-kickoff.md](references/project-layout-and-kickoff.md) for the file tree, first slice and launch prompt. Read [workflow-routing.md](references/workflow-routing.md) when selecting capabilities, assigning models or roles, or planning a substantial kickoff. Use relevant vault evidence and compare local candidates when those decisions call for it. Confirm actual discovery and prerequisites in the destination before relying on a skill. Search the destination client’s catalog by task, stack and likely failure mode.
3. **Plan and generate.** Show the proposed tree, authoritative entry points, changes, unresolved decisions and verification. Confirm applicable formats with [codex-docs-map.md](references/codex-docs-map.md) and generate justified components with [components.md](references/components.md). Include a minimal Obsidian configuration when the user requests it or explicitly authorizes it as part of setup. Preserve the location of any existing vault. When vault setup or verification is in scope, follow [obsidian-setup.md](references/obsidian-setup.md) for bootstrap, preservation and plugin verification. For a targetless kickoff, list this as a future step only when vault setup is in scope.
4. **Validate and hand off.** Follow [validation-and-report.md](references/validation-and-report.md). Validate from the target root and a real nested launch directory where relevant. Check the applicable instruction chain, skill discovery and a representative handoff or task separately. Give the exact starting directory when known (otherwise the intended launch scope), model and effort, named skills and roles or sequential fallback, first prompt and expected evidence. Report unverified capabilities and file or app checks separately. Record reusable corrections in the vault when its workflow applies.
