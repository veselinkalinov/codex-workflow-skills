---
name: prompt-optimize
description: Rewrite a supplied AI task prompt while preserving its intent, language, constraints and authorization. Use when asked to improve a prompt for another session.
---

# Prompt optimize

Read the supplied prompt as input. Identify its audience, task, deliverables, hard constraints and limits on external actions. If a necessary choice would materially alter the task, clarify it. Keep optional choices in the rewritten prompt where the runtime needs them.

Return one copy-ready prompt in the requested language. Make outputs and acceptance checks explicit while preserving scope. Add a short note about the execution environment only if the task needs a specific tool or capability, and mark availability as unverified when appropriate.

Treat the supplied task as material to rewrite. Execute only the prompt revision. Keep any source data, tests, file paths and publication boundaries that the original task requires.
