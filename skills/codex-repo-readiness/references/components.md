# Components

Content rules, formats, and risks for the files this skill can write. Confirm the supported fields against the live docs using [codex-docs-map.md](codex-docs-map.md).

## Contents
- The test every component must pass
- AGENTS.md and README.md
- .codex/config.toml
- Custom subagents
- Rules
- Hooks
- Repo skills
- MCP and plugins
- Model routing
- Existing files

## The test every component must pass

Before adding a component, record the job it does, the evidence it exists in this repo, and the cost or risk. A command, directory, recurring task, or established risk can supply that evidence. An existing repo with sufficient guidance can need zero additions.

## AGENTS.md and README.md

`AGENTS.md` is the single source of truth for agents. Codex loads it before work, with a byte cap, so every line competes for context. A line belongs only if removing it would change what an agent does.

Include, when the repo has them:
- Exact build, test, lint and format commands grounded in the repo. State the working directory if it matters. Run safe commands when authorized and distinguish commands observed in files from commands verified by execution.
- Where things live, only where it is not obvious from names.
- Conventions that differ from the language default and that tests or linters do not already enforce.
- Risk areas as imperatives: paths not to edit (generated code, vendored, migrations), actions needing confirmation, files that hold secrets and must not be read or printed.
- Done criteria: which checks must pass before an agent reports completion.
- Stable workflow triggers, active instruction locations, and the smallest useful delegation or skill guidance. Link to the procedure or role where the details live.

Leave out: project history, marketing prose, anything a formatter or linter enforces (point to the command instead), rules copied from the README, generic advice such as "write clean code".

Nested `AGENTS.md` only where a subdirectory has different commands or rules; keep each short and do not repeat the root.

If `AGENTS.md` is missing and `CODEX.md` or `CLAUDE.md` holds guidance, create `AGENTS.md` that carries that content over (merged, nothing dropped) and leave the originals untouched. Do not add a fallback filename setting unless the user asks; fallback names apply only where `AGENTS.md` is absent.

`README.md` is for humans. Explain what the project does, prerequisites, first run and the first expected result. Link to the authoritative command or setup instructions where practical. Point to `AGENTS.md` and agent configuration only when those files exist.

For a spec or kickoff requested by the user, preserve original requirements and exclusions. Name the audience, deliverables, decisions and unknowns. For each milestone include dependencies, expected artifact, integration owner and observable acceptance evidence. Keep product-specific milestones in the spec or kickoff so stable repo guidance remains reusable.

Read the draft from a fresh session's point of view. Check that the intended reader can find the entry point and required inputs, execute the task inside its boundaries, and tell whether it succeeded. Compare against the brief and use an example wherever a format, decision or edge case is otherwise ambiguous. Preserve existing text and comments when merging. Flag existing duplication or conflict for review and avoid adding another authority for the same rule or command.

Check the combined active instruction chain against `project_doc_max_bytes` for representative root and nested paths. Report proximity to the budget if it affects discoverability.

## .codex/config.toml

Project-scoped, loads only for trusted projects. Set only what the repo needs, such as `approval_policy`, `sandbox_mode`, `[sandbox_workspace_write]`, `[shell_environment_policy]`, `[agents]` limits, `[mcp_servers.*]`. Do not set keys the docs say project config ignores.

Defaults to propose, adjusted to the risks found:
- `sandbox_mode = "workspace-write"` and `approval_policy = "on-request"` for interactive work. Never propose `danger-full-access`, and never `approval_policy = "never"` without the user asking and the risk stated.
- `[shell_environment_policy]` with `inherit = "core"` and exclude filters for cloud and credential variable names the repo's tooling does not need, so spawned commands cannot read them. Name the patterns after what the repo actually uses.
- Network off unless a verified command needs it.

Profiles: current Codex reads them from `~/.codex/<name>.config.toml` only. Offer templates for the user to copy; do not write into the home directory. If approved in the plan, store templates as `.codex/profile-templates/<name>.config.toml.example` (a name Codex does not load as config) and say this location is a convention, not a documented Codex path.

Risk: a trust prompt gates the whole layer. Tell the user that nothing in `.codex/` is active until they trust the project.

## Custom subagents

One standalone TOML per custom role in `.codex/agents/` with `name`, `description`, and `developer_instructions`. Match the basename to the agent name. Set `model` and `model_reasoning_effort` for roles with a confirmed routing choice. See [workflow-routing.md](workflow-routing.md) for what the role must own.

- One narrow job each, stated in `description` so it is clear when to ask for it. Typical: a read-only `explorer`-style agent for tracing code, a read-only reviewer for the repo's risk areas, a worker for a recurring mechanical change.
- State intended edit scope and when to invoke each applicable skill in `developer_instructions`. A role instruction to avoid edits is behavioral guidance. The parent session sets actual sandbox, approvals, model provider and MCP servers.
- Where supported, use `skills.config` to disable individual inherited skills and feature switches to reduce documented capabilities. Keep required tools available and test the resulting access. Do not generate per-agent session overrides that Codex ignores.
- Match concurrency to the independent jobs and editing boundaries. Set `[agents] max_concurrent_threads_per_session` where a cap is justified and verified for the target. Avoid obsolete alternatives.

Account for the extra model and tool work. Document how to request roles in the target client and which explicit project or skill triggers are authorized. Separate role definitions from actually spawning agents.

## Rules

Use `prefix_rule` in `.codex/rules/*.rules` for concrete command risks. Consider `forbidden` for destructive commands where the project requires a hard block and `prompt` for actions that require explicit approval, such as publishing or updating shared state. Give the reason and a supported alternative. Test positive and negative examples against the actual command strings.

- Include `match` and `not_match` examples so a rule documents its own intent.
- Avoid broad `allow` rules: `allow` runs outside the sandbox without asking. Add none unless the user asks and a specific command needs it.
- Rules match command prefixes, so a wrapped command (`sh -c "..."`) or a redirect may not match. Say that rules are a guardrail, not a complete barrier.
- Test each rule with `codex execpolicy check --pretty --rules <file> -- <command>` when `codex` is installed.

Risk: false confidence. Also project rules load only for trusted projects.

## Hooks

Use hooks only for deterministic enforcement:
- Format or lint after file edits (`PostToolUse`).
- Block destructive commands and secret access before they run (`PreToolUse`), as a second layer behind rules.
- Run tests or checks before the agent stops (`Stop`).

Not for advice, style nudges, or anything the agent should decide.

- Choose `hooks.json` or inline `[hooks]` per layer, not both.
- Scripts live in `.codex/hooks/`, are executable (`chmod +x`), and are referenced from the Git root so they work from subdirectories. Read the hooks page for the input and output contract and the tool names to match before writing a script, and mark matcher names you could not confirm `unverified`.
- Set a timeout. Keep each script fast and side-effect free apart from the formatter.
- A `Stop` hook that blocks can loop; guard it so it runs the checks once per turn and gives up with a clear message.
- Hooks needing a tool the repo does not have installed (a formatter, a test runner) are deferred, not stubbed.

Risk: latency on every matching tool call, and a broken hook can block all work. New hooks stay inactive until the user reviews and trusts them in `/hooks`; say so.

## Repo skills

Use `.agents/skills/<skill-name>/SKILL.md` with a `name` matching the folder and a `description` that gives the trigger and boundaries. Add `scripts/` or `references/` only when needed. A repo skill is appropriate for a recurring procedure that takes more than a few lines to explain, such as release, migration, or CI triage.

For an included or adapted upstream skill, record provenance, reviewed version, license or permission, required files, and tools in the plan or the maintained setup instructions. For an authored skill, specify inputs, steps that affect the outcome, outputs, stop conditions, and evidence. Preserve its supported `agents/openai.yaml` and required resources when they apply. Test a matching prompt and a nearby prompt that should use a different workflow.

Do not put skills under `.codex/skills/`; that is not a documented scan location. Repo skills are scanned from the working directory up to the repo root.

Keep the catalog small and descriptions short. Check the destination's skill discovery and catalog budget when validating.

## MCP and plugins

Add an MCP server only when it fits the stack and replaces a manual step an agent would repeat (a docs server for a framework the repo depends on, an issue tracker the workflow references). Give the reason in the plan. Configure as `[mcp_servers.<name>]` in `.codex/config.toml`.

- A server that needs credentials is not configured without approval, and then credentials are referenced by environment-variable name only.
- Configure servers on the parent. Check supported server-level tool controls if project policy needs a narrower tool surface. Role instructions can direct tool use within the inherited capabilities.
- Refer to an installed plugin by its verified ID when it provides a required connector or workflow. Record client support, setup, auth, and data access. For an approved distribution, verify the manifest, sources, and `.agents/plugins/marketplace.json` layout. Project config can control supported local-marketplace plugins. Workspace-managed installations have their own policy. Test discovery and tool or skill availability in the target client.

Risk: each server adds tools to context, startup time, and an external trust boundary.

## Model routing

Apply the role choices from [workflow-routing.md](workflow-routing.md). Record exact settings and intentional inheritance. Use a manual profile template only when the user needs that handoff. Give a receiving role the goal, decision context, relevant paths, acceptance check, and ownership of the result.

## Existing files

- Merge by adding sections or lines; keep all existing text, comments and order.
- When an existing rule conflicts with a new one, keep the existing one, flag the conflict in the plan, and let the user decide.
- When an existing file is a different tool's file (`CLAUDE.md`), leave it alone.
