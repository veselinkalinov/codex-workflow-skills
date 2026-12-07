# Codex docs map

Read this before planning files. Follow redirects from the Codex docs or search the official documentation by title if a page has moved. The doc index is `https://learn.chatgpt.com/llms.txt`.

## Contents
- Pages to fetch per component
- Facts to confirm for each component
- Observations to re-verify
- If the docs and these notes disagree

## Pages to fetch per component

| Component | Page (search for the title if the URL has moved) |
|---|---|
| AGENTS.md | [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| Customization overview | [Customization](https://learn.chatgpt.com/docs/customization/overview) |
| config.toml keys | [Configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference) |
| Subagents and custom agents | [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) |
| Hooks | [Hooks](https://learn.chatgpt.com/docs/hooks) |
| Skills | [Build skills](https://learn.chatgpt.com/docs/build-skills) |
| Rules | [Command policy rules](https://learn.chatgpt.com/docs/agent-configuration/rules) |
| MCP | [Model Context Protocol](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) |
| Sandbox, approvals, permission profiles | [Agent approvals](https://learn.chatgpt.com/docs/agent-approvals-security), [Permissions](https://learn.chatgpt.com/docs/permissions), [Sandbox](https://learn.chatgpt.com/docs/sandboxing) |
| Models and effort | [Models](https://learn.chatgpt.com/docs/models), [Model selection](https://learn.chatgpt.com/docs/model-selection) |
| Plugins | [Package your plugin](https://developers.openai.com/plugins/build/plugins) |
| Runtime discovery | [Codex App Server](https://learn.chatgpt.com/docs/app-server) for supported list methods, or the destination client's pickers |

Prefer the official pages over blog posts and community write-ups. Third-party pages often show older syntax; use them only to find the official page.

## Facts to confirm for each component

For every component you plan to write, fetch its page and confirm these before writing:

- AGENTS.md: discovery order and filenames per directory, the byte limit (`project_doc_max_bytes`), fallback filename behavior, how nested files combine.
- config.toml: project-scoped location and merge order, the list of keys project config ignores, what requires project trust, current approval policy values (some have been retired), current sandbox modes.
- Subagents: standalone file scope, role schema, inherited settings, supported feature and skill reductions, model/effort precedence, concurrency limits, explicit delegation triggers and client behavior.
- Hooks: file locations, accepted events, matcher syntax and the tool names to match for file edits and shell commands, input and output contract, how to block or continue, timeout unit, trust and review requirements, supported handler types.
- Skills: scan locations and catalog discovery, required frontmatter, optional `agents/openai.yaml` fields, invocation policy, description budget, inheritance, and supported disable controls.
- Plugins: marketplace distribution and supported source types, manifest/schema, install versus enable state, client/workspace controls, hooks, authentication, and project trust.
- Rules: file location and extension, `prefix_rule` fields, decision semantics, how to test.
- MCP: config table name and fields, how credentials are referenced, enable and disable keys.
- Models: current model names, which are available to the user's plan, effort values.

## Observations to re-verify

Use these as search starting points. Subagents, skills, plugins, instruction limits, model availability, and config observations were checked again on 2026-11-22. Re-verify other components before writing files for them.

- Instructions: Codex reads `AGENTS.md` before work; per directory it checks `AGENTS.override.md`, `AGENTS.md`, then configured fallback names. Other filenames are ignored. Keys: `project_doc_max_bytes`, `project_doc_fallback_filenames`. Global file is `~/.codex/AGENTS.md`.
- Project config: `<repo>/.codex/config.toml` layers from project root to cwd, closest wins, and loads only for trusted projects. Untrusted projects also lose project-local hooks and rules.
- Keys ignored in project-local config (warned at startup): `openai_base_url`, `chatgpt_base_url`, `apps_mcp_product_sku`, `model_provider`, `model_providers`, `notify`, `profile`, `profiles`, `experimental_realtime_ws_base_url`, `otel`.
- Profiles: user-level files `~/.codex/<name>.config.toml`, selected with `--profile <name>` (Codex 0.134.0 and later). The old `[profiles.<name>]` table and top-level `profile =` selector are no longer read. A repo cannot ship a working profile; ship a template.
- Approvals: `approval_policy` is `on-request`, `never`, or a granular table; `untrusted` is retired. `sandbox_mode` is separate: `read-only`, `workspace-write`, `danger-full-access`. In workspace-write some environments keep `.git/`, `.agents/`, `.codex/` read-only.
- Shell environment: `[shell_environment_policy]` with `inherit`, `set`, and `filters` (`"exclude"` patterns) controls which environment variables spawned commands see. By default names containing KEY, SECRET or TOKEN are not removed unless `ignore_default_excludes = false`.
- Subagents: standalone TOML under `.codex/agents/` or `~/.codex/agents/` with `name`, `description`, and `developer_instructions`. Custom roles can override model and effort and disable supported features or individual inherited skills. They inherit the parent's sandbox, approvals, provider, service tier and MCP servers. The current key is `agents.max_concurrent_threads_per_session` and `agents.max_threads` is a legacy alias. Built-in roles include `default`, `worker` and `explorer`. Current local releases can delegate when directly asked or when applicable project or skill instructions request it.
- Hooks: `hooks.json` or inline `[hooks]` in `config.toml`, at `~/.codex/` or `<repo>/.codex/`. Events include `PreToolUse`, `PermissionRequest`, `PostToolUse`, `UserPromptSubmit`, `SubagentStop`, `Stop`, `SessionStart`, `SessionEnd`. Handlers: `command` and `mcp_tool`. Commands run in the session cwd, so resolve paths from the Git root, for example `"$(git rev-parse --show-toplevel)/.codex/hooks/x.py"`. New or changed hooks need review and trust through `/hooks`. Use one representation per layer.
- Skills: repo location `.agents/skills/<name>/SKILL.md`, scanned from cwd up to the repo root. `SKILL.md` needs `name` and `description`; optional `scripts/`, `references/`, `assets/`, `agents/openai.yaml` (UI metadata, invocation policy, tool dependencies). Invoke with `$name` or `/skills`.
- Plugins: a supported repo marketplace uses `.agents/plugins/marketplace.json`. Local source paths start with `./` and resolve from the marketplace root. Trusted project `.codex/config.toml` can control enablement for supported local-marketplace plugins. Verify client support, actual installation, enabled state and auth separately. Workspace-managed plugins follow their workspace policy.
- Discovery: use the destination client's skill and plugin pickers where available. An accessible app server can enumerate skills for the actual directory with `skills/list` and `forceReload`. Keep evidence from discovery separate from a successful workflow or external action.
- Rules: `.rules` files in a `rules/` folder next to an active config layer (for example `<repo>/.codex/rules/default.rules`). `prefix_rule(pattern=[...], decision="allow"|"prompt"|"forbidden", justification=..., match=[...], not_match=[...])`; the strictest decision wins; `allow` runs the command outside the sandbox without asking. Test with `codex execpolicy check --pretty --rules <file> -- <command>`.
- MCP: `[mcp_servers.<name>]` tables in `config.toml`, with `url` or `command` and `args`.

## If the docs and these notes disagree

Use the current supported format in the generated file and record the difference with a source and client version. Defer components whose schema or required behavior remains unverified.
