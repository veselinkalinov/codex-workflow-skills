# Project layout and first development session

## Map the repository

Use existing framework and team conventions first. Inspect the tree, runnable entry point, test and CI configuration, dependency boundaries, generated paths and current owners. Propose a short tree showing existing, created and proposed paths. Show proposed application paths in the kickoff when application construction is out of scope. Put every maintained artifact in one authoritative location and link to it from the nearest entry point.

| Project shape | File and workflow decisions |
| --- | --- |
| Existing app or service | Preserve its source and test layout. Put stable conventions and verified commands in root `AGENTS.md`. Use nested instructions only for a genuine change in command, ownership or constraint. Use the existing location for decisions, specs and runbooks. |
| New small app, CLI or library | Name the first source entry point, its behavioral tests and exact first-run route in the proposal. Follow the chosen ecosystem's conventions. Add directories as inputs, outputs, code or ownership justify them. |
| Web/mobile/backend monorepo | Keep deployable or runnable units under the repo's convention, commonly `apps/` or `services/`. Add a shared package only for a real shared contract. Show launch directory and acceptance per unit and the integration owner for cross-unit changes. |
| File-based agent workspace | Use a short root map. For each real workflow, identify the authoritative input, output, evidence, who moves it forward and what to do when a required input is absent. Prefer a Markdown spec or runbook plus a repeatable skill where needed. |
| App that runs agents | Start with the runnable entry point, required role and actual tool modules. Put shared state, orchestration, adapters or observability in their own modules when they have a real responsibility. Keep runtime capability and execution checks in app code and tests. |

Use `.agents/skills/<name>/` for a recurring repo-specific procedure and `.codex/agents/<role>.toml` for recurring delegated ownership. Use `docs/` only if there is a maintained artifact to put there. When Obsidian setup is in scope, preserve any existing vault root. For a new vault, place its configuration at the agreed vault root and retain project notes in their authoritative locations. Do not create a second wiki, templates, logs, empty source trees or speculative app scaffolding during readiness. In a multi-repo workspace, show where each repository is opened and which instructions and assets are shared.

## Route recurring work

In the active `AGENTS.md`, add a short trigger and relative link when a recurring task's procedure is hard to discover. Keep the details in the existing runbook, skill or workflow entry. Name the required input paths, where output or current status is recorded, the acceptance check, and when to stop or use a fallback. Link to authoritative rules and status rather than copying them.

Keep the repo's layout. Use numbered stages only for a recurring file-based workflow with a real sequence of inputs, outputs and checks. Reuse an existing procedure when it already carries the work. See the [ICM design method](https://github.com/RinDig/icm-architect/blob/main/SKILL.md) for the routing and workflow ideas.

## Deliver the first development session

When giving a start recommendation, name the first decision or smallest useful end-to-end slice, launch directory, input files, exact available model plus reasoning/desktop control, skills and their activation triggers, and the observable finish. Give one paste-ready prompt. For an audit without a build brief, use the highest-priority readiness repair as the first step. For an unknown stack, start with the unresolved decision and its acceptance criteria.

For larger work, order only stages that change the outcome: resolve domain decisions, establish the runnable baseline, prototype the uncertain interaction if needed, implement a vertical slice, verify the real boundary, then apply relevant release gates. Give each stage a prerequisite, owner, artifact, acceptance check and stop condition. An independent reviewer owns evidence only when separation is useful and delegation is authorized. Specify a sequential fallback.

A first-session prompt should tell the executor which paths to read, what behavior to deliver, where to work, which decisions are settled, how to verify the change and which actions require approval. Name a verified skill explicitly when an intended workflow depends on it. Hand off only requirements and files available to the execution workspace. In a combined kickoff, state where preparation ends and separately state when the executor is authorized to start implementation. Preserve requirements and exclusions from the original brief.

For a routed workspace, test one normal task and a missing-input case. Verify the actual files read, write destination and stop or fallback. For a changed skill, compare the prior instructions on an observed failure and a separate case, using accepted artifacts, rework and elapsed time where evidence is available.
