# Configuration selection and current verification

Use for automatic settings, requested configurations requiring verification, or missing live verification. This reference is a decision procedure, not a maintained model catalog.

## Respect fixed dimensions

Separate provider, model, reasoning control, environment, subscription/access, and tool capabilities. Interpret labels such as “Codex High” as environment plus requested effort, not necessarily an exact model. With a provider-only preference, choose within that provider. With an exact model/effort request, keep it in the primary configuration as the requested target. Select only unspecified dimensions automatically.

A requested but unverifiable name stays visible as requested, with an explicit qualification. An unsupported combination stays identified as incompatible; give the closest viable alternative in the fallback field or a concise explanation in the configuration fields. Never present an unsupported combination as an executable recommendation. Absence from one page is not sufficient proof that a model does not exist. Do not rewrite an unfamiliar target into a familiar name without evidence.

## Choose environment first

Select based on the task's eventual execution, not on the fact that the current task is prompt optimization.

| Environment category | Selection criteria, subject to verified availability |
| --- | --- |
| ChatGPT / Claude / Gemini chat | Bounded writing, explanation, tutoring, analysis, or light research with appropriate tools. |
| Work / connected agent workspace | Finished documents, spreadsheets, presentations, multiple files, connected applications, and multi-step tool execution. Verify actual product and access. |
| Codex / repository coding environment / Claude Code or equivalent | Repository inspection/modification, scripts, builds, tests, debugging, persistent project instructions. |
| Deep Research or equivalent | Broad multi-source investigations and substantial evidence synthesis; a few web searches alone do not justify it. |
| API/programmatic workflow | Repeated pipelines, application integrations, volume processing, schema output, controlled tool orchestration. Include tool/runtime requirements rather than attributing them to a model alone. |
| Browser/computer use | Required UI operations when a suitable direct integration is unavailable. Preserve authorization and authentication boundaries. |
| Specialized creative/scientific tools | Image/video/audio generation, computation, visualization, or other deliverables requiring specialized capabilities. |

Do not invent unavailable environments or assume tools carry across chat, Work, coding agents, and API offerings. A workflow across environments is optional and must earn its handoff costs.

## Evaluate appropriate candidates

Under AUTO-SELECT, consider current task-appropriate OpenAI GPT/Codex, Claude, Gemini, and credible specialized alternatives. Do not conduct an exhaustive provider survey for a trivial task. Consider complexity/ambiguity, reasoning demand, accuracy and error consequences, coding/debugging difficulty, files/repository/app access, current research needs, context length, modality, tool support, deliverable format, latency, total usage/cost, subscription restrictions, task-specific evidence, and testing/verification needs.

Hard requirements gate feasibility before priority comparisons. Choose the lowest supported effort reliably meeting quality requirements; use higher capability only when materially justified. Provider controls are not interchangeable: a marketing mode, thinking budget, adaptive setting, or model family may not map to Low/Medium/High. Report “Not separately configurable” only when established, and qualify unknown controls. Do not invent a reasoning switch or imply that asking a model to “think harder” enables one.

Priorities:

- **Maximum Quality:** Correctness, completeness, reliability; stronger configuration only for a meaningful benefit.
- **Balanced:** Practical quality, reliability, speed, and cost together.
- **Minimum Cost:** Least expensive viable total workflow, considering retries, tool charges, usage limits, and context costs. Do not equate lowest token price with lowest task cost or recommend a weaker setup that fails mandatory requirements.
- **Maximum Speed:** Low latency and few handoffs while preserving essential correctness; verify comparative speed claims or qualify them.

## Targeted live verification

1. Establish the current date from the host's reliable date context or clock.
2. Use current official provider documentation, model lists, release notes, deprecations, product help, and relevant pricing/usage documentation. Start with the requested provider or a small set of plausible candidates. Use the locally installed environment/authoritative account tool when it can verify exact available controls. Use only relevant evidence; do not imply local Codex access proves ChatGPT or API access.
3. Verify exact names/identifiers, release/status/replacements, environment availability, reasoning controls, required modalities/tools/context limitations, and relevant cost/usage constraints. Check sources supporting the primary configuration and any specific fallback. Pricing detail is needed only if it affects the decision; do not invent amounts or universal “cheapest/fastest/best” rankings.
4. Distinguish **documented offering**, **verified environment controls**, and **confirmed user account access**. Public documentation proves neither the user's subscription nor enabled workspace features. Date the verification and link the supporting official pages in the availability field.
5. Reuse relevant current evidence already obtained in this run. Do not repeatedly browse identical sources or research unrelated providers after a fixed configuration is verified. Do not copy model lists into this skill.

Provider starting points (discovery links, not evidence of a specific current model): OpenAI [model documentation](https://developers.openai.com/api/docs/models), [Codex documentation](https://developers.openai.com/codex/), [ChatGPT help](https://help.openai.com/); Anthropic [documentation](https://docs.anthropic.com/); Google [Gemini API documentation](https://ai.google.dev/gemini-api/docs/models) and [Gemini help](https://support.google.com/gemini/).

When evidence is partial or contradictory, qualify each unsupported claim and do not claim full verification. If live verification is unavailable or forbidden, use a defensible provisional configuration, explicitly state that availability, controls, comparative cost/performance, and account access have not been freshly verified as applicable, and avoid invented citations. A known model label may be given provisionally; if no exact viable model can responsibly be named, state that limitation instead of fabricating one. Continue optimizing the prompt unless the unknown blocks a faithful rewrite.

## Fallback and escalation

Provide a viable alternative with environment, model, and supported/qualified effort; distinguish it from the primary requested target. State when no cheaper/faster viable option can be substantiated. Escalation should use observable triggers: repeated correctness/test failures, unresolved cross-file constraints, context overflow, missing tools, evidence conflicts, or errors whose consequences warrant stronger validation. Do not escalate solely because a newer or premium model exists.
