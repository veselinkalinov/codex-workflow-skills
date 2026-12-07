# Validation and report

## Contents
- What the validator checks
- What to check by hand
- Cold-start walk
- Status words
- Report template

## What the validator checks

`python scripts/validate_readiness.py <repo-path>` prints one line per check as `PASS`, `FAIL`, `WARN` or `NOT RUN`, and exits 1 when any check fails. It reads only; it changes nothing.

| Area | Check |
|---|---|
| Instructions | root `AGENTS.md` or active `AGENTS.override.md` and `README.md` exist; root instruction size against a byte budget (default 32768, set `--max-bytes` from the docs) |
| config.toml | parses; contains none of the keys project config ignores; no retired `untrusted` approval policy; warns on `danger-full-access` and `approval_policy = "never"` |
| Model names | no dated snapshot IDs in any agent file |
| Subagents | standalone agent TOML parses with required fields and unique names; flags attempted overrides of inherited session fields; checks existing `config_file` paths when present |
| Hooks | `hooks.json` parses; warns when both `hooks.json` and inline `[hooks]` exist; each referenced `.codex/hooks/` script exists and is executable |
| Skills | each `.agents/skills/*/SKILL.md` has frontmatter with `name` matching its folder and a non-empty `description`; warns on `.codex/skills/` |
| Repo marketplace | JSON and basic shape, repo-local plugin source paths and presence of a plugin manifest |
| Rules | each `.codex/rules/*.rules` is non-empty and uses `prefix_rule`; warns on `allow` decisions; runs `codex execpolicy check` when `codex` is installed |
| Paths | likely backticked and linked paths in root and nested `AGENTS.md` and `AGENTS.override.md` exist. Agent-config references require manual review where no dedicated check applies |
| Duplication | no substantive line repeated across instruction and skill files |
| Secrets | common key, token and private-key patterns in scanned files. Common assets are skipped. Inspect redistributed resources separately |
| Claims | warns on wording that implies automatic delegation |

Use validator output as a structural check. Record baseline findings outside scope and resolve failures introduced by the readiness change. Verify actual behavior and capability availability separately.

## What to check by hand

- Verify the project-local Obsidian configuration or the existing vault location when setup includes it. Report on-disk configuration, desktop registration and CLI verification separately. For an audit or dry run, confirm that the configuration was not created or edited.

- Rules and `AGENTS.md` do not contradict each other or repeat each other.
- Walk through the documentation as its intended reader. Trace requirements to milestones, commands and evidence. Confirm active instructions and their combined size at the root and a representative nested path. Check that links, names, operating boundaries, required inputs, and expected results are sufficient for the next session.
- Record which documented commands ran successfully and which came from file inspection alone. Keep command execution within the requested scope.
- Each hook does what its stated purpose says and has a timeout; the matcher names were confirmed in the docs or marked `unverified`.
- Verify model and effort pairs in the target client. Confirm that the role instructions, settings, and handoffs match the approved routing. Check actual inherited permissions and tool access.
- Inspect each selected skill's provenance, effective trigger, dependencies and availability in the target session. Verify plugin discovery, enabled status, required connectors, and auth independently. Inspect full marketplace and plugin schemas for formats the local validator cannot cover.
- Run a matching task and a nearby case that should skip the path, use a fallback, or stop at the requested boundary. When delegation is in scope, verify that the configured role's instructions took effect, the role accessed the expected skill, and the handoff contains the agreed artifact and evidence. A child thread alone proves only that delegation occurred. Prefer a non-mutating example or scratch repo. Record the exact scope and client, observed failures, and any unexecuted portions.
- Check the final diff or file inventory against the plan. Preserve existing unrelated changes and verify no unrelated paths were written.

## Cold-start walk

For a new or changed route or kickoff, give a fresh session the intended launch directory and one representative task. Leave the setup conversation, target paths and expected next step out of the prompt. Ask it to find the active instructions, procedure, required inputs, current state, next authorized action and the evidence that would show success. Aim to identify the route from the active entry point in two or fewer additional file reads. Then follow the procedure as far as the test scope allows.

Repeat in a scratch repo or read-only scenario with a required input missing. Verify that the session identifies the missing input and stops at the documented boundary or follows the documented fallback. Record the launch directory, files followed, result and evidence for each case. This checks navigation and handoff. Verify actual instruction loading, skill discovery and command execution independently. If a fresh session is unavailable, record the manual walkthrough and mark the fresh-session check `NOT RUN`. [ICM walk test](https://github.com/RinDig/icm-architect/blob/main/SKILL.md#the-walk-test).

## Status words

`PASS`, `FAIL`, `WARN`, `NOT RUN` (could not execute, say why), `UNVERIFIED` (could not confirm in official docs), `DEFERRED` (needs approval, a trusted project, or a tool that is not installed). Use them exactly; do not write "should work".

## Report template

Keep it compact. Omit empty sections.

1. **Files created or changed.** Tree or list, marking created, merged (what was added, what was preserved), and deferred.
2. **Assumptions.** One line each.
3. **Unverified items.** Each fact you could not confirm in the official docs, with the page you checked.
4. **Validation.** Validator output summary, manual checks, anything `NOT RUN`.
5. **Component risks.** One line per added component: hook latency, delegation token cost, context bloat, outside-sandbox execution, trust gating.
6. **What only you can do.** Trust the project so `.codex/` loads; review hooks with `/hooks`; copy profile templates to `~/.codex/`; set credentials for any deferred MCP server.
7. **First development session.** Give the launch directory, model and effort or intelligence control, skills and roles, one paste-ready prompt and the first observable acceptance result. For an idea without a repository, identify what to resolve before setup can run.
8. **Workflow routing.** Include selected capabilities and consequential deferrals. Use the same choices as the plan and avoid repeating details already recorded in the deliverable.

| Trigger and evidence | Owner | Skill or plugin ID and source | Availability and decision | Fallback and proof |
| --- | --- | --- | --- | --- |

For custom agents, add model/effort or inheritance, how to invoke the role, and the acceptance handoff. Label handoff tests separately from config, skill, and plugin discovery. Include manual activation steps only for components that need them.
