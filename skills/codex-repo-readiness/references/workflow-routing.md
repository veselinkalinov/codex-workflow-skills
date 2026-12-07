# Project workflows, skills, plugins, and agents

Use this reference to turn the repository or brief into concrete capability choices. Carry only the decisions that apply into the target project.

## Project evidence and milestones

When the user supplies authorized project notes or a knowledge vault, start with its index and the relevant project context. Search for stack, user journey, handoffs and likely failure modes. Follow links to decisions and prior verification. The target repository, brief, current documentation and live session establish the requirements and capabilities. Keep generated setup usable from a clean checkout.

For a small change with settled requirements, use the current session and a focused acceptance check. For a new app or substantial feature, choose the smallest valuable user journey crossing the relevant system boundary. Resolve consequential product and domain choices first. Use a prototype where usability or feasibility is uncertain. For work spanning sessions or teams, record the decisions, slice the work by dependency, and say what each slice delivers and how it will be checked through a normal entry point.

| Work and trigger | Candidate method | Evidence to ask for |
| --- | --- | --- |
| Requirements or domain terms are unresolved | Matt Pocock grilling, domain modeling, or a focused requirements interview | Agreed behavior, terms, constraints, open decisions, and examples that define acceptance |
| A draft spans several layers or changes an interface | Engineering review such as gstack, or focused architecture/codebase review | Concrete risks and tradeoffs, dependency and rollout effects, and changes needed before implementation |
| A bounded feature has settled behavior | Small vertical slice, behavioral TDD when appropriate, or a minimal-complete-change approach such as Ponytail | Integrated behavior through the existing entry point and the relevant regression checks |
| The outcome depends on visual usability | Stack-compatible frontend design and browser or device QA. Use real screens at the relevant viewports and interaction states | Screenshots or observations tied to acceptance criteria, including keyboard or accessibility checks where relevant |
| A bug or integration needs proof in the running system | P-Stack verification practices, a compatible runtime QA workflow, or the repo's existing harness | Reproduction or baseline, real request or user journey, observed result, and rerun after repair |
| A release has integration, migration, or rollout risk | Selected gstack or other lifecycle gates that match the release | CI results, migration or rollback rehearsal and rollout checks where the task authorizes them |

These are candidate families. For example, a SwiftUI-specific QA workflow can require an embedded native harness that an Expo app lacks. Select an Expo-compatible device flow when the mobile path matters. A web-only run covers only the web path. A frontend mock can establish layout and interactions. Real auth, persistence and payments require separate checks when in scope, such as refresh or relaunch, cross-account isolation, or test-mode fulfillment. A connector or model family alone cannot establish runtime success.

If the user requests a kickoff, carry product requirements and boundaries forward, with milestones, artifacts, acceptance evidence, and handoffs. For combined repo preparation and app kickoff, put the setup phase and the implementation brief in the same requested handoff with an explicit start condition. Drafting a kickoff does not authorize starting the build.

## Inventory and select

1. List the project workflows from the brief, existing commands and CI, and applicable project or vault evidence. Inventory the relevant candidates surfaced by the destination client, including user, project, built-in, and plugin-provided skills, plugins, and inherited MCP tools. Record the client, version and workspace that were inspected. If that surface is inaccessible, inspect known manifests or definitions and mark the runtime status unverified. A cached copy, marketplace listing, installed package, enabled skill, and authenticated connector provide different evidence.
2. Inspect each shortlisted definition, exact invocation name, source/version, trigger policy, referenced dependencies, required tools and supported platforms. Review scripts, hooks, connectors and data access before depending on them. Check name collisions and cross-machine or container prerequisites. Compare equivalent capabilities on stack fit, evidence produced, safety and maintenance burden. Pick one primary workflow per job. Keep an alternative only when its different trigger or fallback matters.
3. Choose how each selected capability will be available.

| Decision | Use when |
| --- | --- |
| Reuse an installed skill or plugin | The target session can use it and there is a supported setup path for anyone else who needs it. Reference its verified name and trigger, and document how to obtain it if needed. |
| Include a repo skill | Teammates, CI, or another session need a versioned shared workflow. Install or copy the approved upstream version only when copying is permitted. Preserve attribution and required resources, review executable dependencies, and check discovery from the intended directory. Record the upstream source/version and how updates are handled. |
| Adapt or write a repo skill | The reusable procedure depends on this project's commands, target, artifact, or acceptance contract. Use a short explicit workflow, example or supporting reference when it changes behavior. Keep derived instructions and redistributed material within their license and authorization. |
| Declare a plugin dependency or propose project integration | A required connector or distributable bundle fits the project. Document its marketplace ID and compatible client, connection/auth requirements, data and hook boundaries, and fallback. Add a repo marketplace entry or project config only for a supported, authorized distribution. |
| Defer or skip | The workflow is one-off, duplicated, incompatible, unavailable, unreviewed, or needs approval. Keep a built-in, repo command, or manual path wherever practical. |

When the catalog is large, start from capabilities relevant to the specific outcome and failure mode. Record the candidates inspected, what the destination client exposed and what changed your choice. Resolve name collisions by source path or namespace. Prefer repository evidence over a pack’s default sequence.

Use the plugin's supported installation and distribution route. Treat plugin caches as evidence for inspection and use the supported source to distribute it. Avoid machine-local paths and duplicate full packs in a shared repo. A short stable instruction belongs in `AGENTS.md`. An enforceable invariant belongs in an existing check, hook, or CI when in scope. A recurring multi-step procedure belongs in a skill. External capabilities belong in a suitable plugin or MCP server.

Put the shortlist in the plan and report. Use one row per consequential workflow with **trigger and repo evidence**, **owner**, **exact skill or tool ID and source/version**, **reuse/include/adapt/defer decision**, **target availability and prerequisites**, and **fallback and expected proof**. Include the competing option only when the choice materially affected the plan. Persist the small set of stable routing instructions in the repo. Put agent-specific invocation guidance in the corresponding role instructions.

## Choose and brief agents

Assess these options in order of overhead: current session, built-in role for a bounded independent assignment, custom role when stable instructions or model settings are needed repeatedly. Use multiple roles where the project has distinct recurring work or an independent evidence check. Where roles share a write surface, sequence the work or isolate scopes and integrate through one owner.

Candidates include an explorer to map an unfamiliar subsystem, a domain or architecture reviewer for recurring cross-layer decisions, an implementer for a bounded slice, a UI reviewer for an actual flow, and a verifier for acceptance evidence. Use whichever roles solve a real job. Keep unrelated role prompts, arbitrary role quotas, and duplicated review duties out of the plan.

For each proposed custom role specify:

- Trigger, objective, inputs, out-of-scope actions, and allowed editing scope. Describe the actual inherited permissions and any confirmed capability reductions separately from the written role boundaries.
- Exact applicable skill, when and how to invoke it, required tools, and a fallback. Skills inherit from the parent. If needed, use documented per-agent disable controls for inherited skills or features. Add a missing skill through its supported discovery or installation path before relying on it.
- Expected artifact or findings, a concrete acceptance check, who receives it, and when to stop or escalate. When a verifier checks an implementer's work, preserve their evidence and let the coordinator reconcile findings.
- Model and reasoning effort, or intentional inheritance, with a reason and an available fallback. Reuse the parent when suitable. Use a fast model for narrow repeatable work, a balanced coding model for routine changes, and deeper effort or a more capable model for consequential ambiguity, hard debugging, and difficult review. Verify the exact model/effort pair against the supported client and account. UI intelligence labels can map differently to configuration and orchestration. Follow live model-specific guidance.

## Recommend the starting model and intelligence

Use the live model picker or destination model catalog and current [OpenAI model guidance](https://learn.chatgpt.com/docs/models). For everyday coding, try an available GPT-6.2 Sol at the client default (or Medium when the slice needs planning). For demanding cross-system work or a hard unresolved defect, consider GPT-6.2 Astra and raise effort when the added depth matters. These are dated examples, so verify and substitute the closest supported settings. Prefer inheritance for child agents initially, especially with GPT-6.2. Use a faster supported model or lighter effort for a bounded scan when the outcome is easy to check. Verify model-specific advice before setting effort on a different family.

Report the actual UI choice, model ID, configuration value when applicable, expected use and fallback. On current desktop builds use Advanced if needed to pin the model and effort. Verify the mapping on the particular client. Keep a single session for the default start. Consider Max for exceptional depth on one task, and Ultra only for useful authorized parallel jobs when the selected surface and model expose that mode. Keep service tier, reasoning effort, and orchestration separate.

Set `model` and `model_reasoning_effort` together when overriding both. Use target-confirmed undated model IDs. Write a delegation trigger only for a case the user wants delegated, and verify how the destination client honors applicable `AGENTS.md` or skill instructions. When delegation is unavailable or unnecessary, run the same roles sequentially in one session. Use optional user-level profile templates only when requested or justified by a recurring manual switching need.

## Evidence to retain

Run a realistic project task plus a boundary case when adopting a recurring capability. Check the actual output and scope, including what happened when a dependency was missing or the trigger did not apply. For a model or skill revision, compare the prior workflow on the observed failure and use a separate example to check generalization. Account for review time and rework. Promote a change when the evidence improves the target outcome. Follow the vault's existing workflow for recording reusable lessons.

Vault sources for these methods include the AI Engineering Map sections on app development and kickoff, OpenAI Skills and Plugins, Working with OpenAI Agents, OpenAI Model Selection, the Matt Pocock CLI and thumbnail editor examples, the P-Stack and skill-pack comparisons, the receipt scanner and portfolio app demonstrations, and the self-improving agent and Codex workspace notes. These sources explain the decision methods. Use the destination client and official docs to verify runtime behavior.
