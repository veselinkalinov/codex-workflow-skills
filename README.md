# Codex Workflow Skills

I started writing these skills for work I repeated in Codex. This repository packages two of those procedures so you can inspect the instructions and try them on a sample project.

| Skill | Use it to | Example |
| --- | --- | --- |
| [codex-repo-readiness](skills/codex-repo-readiness/SKILL.md) | Audit a repository's Codex setup and recover a concrete next step. | [Passing fixture](examples/readiness/valid/), [broken reference](examples/readiness/broken/) |
| [prompt-optimize](skills/prompt-optimize/SKILL.md) | Rewrite a task prompt while preserving constraints and execution boundaries. | [Rewrite exercise](examples/prompt-optimize.md) |

## Use in Codex

Copy the desired directory from `skills/` into the target repository's `.agents/skills/` directory, keeping the skill folder name and contents together. Start a Codex session in that repository. Invoke `$codex-repo-readiness` or `$prompt-optimize` and give it a target. If you already have a skill of the same name, select the project copy or use a clean project to try this version. The readiness validator requires Python 3.11 or later.

## Run the validator demo

From a clean checkout, run:

```sh
python -I skills/codex-repo-readiness/scripts/validate_readiness.py examples/readiness/valid
python -I skills/codex-repo-readiness/scripts/validate_readiness.py examples/readiness/broken
```

The first command exits 0. The second exits 1 and reports a missing reference from `AGENTS.md`. These commands work without Codex or a network connection. `-I` runs Python in isolated mode.

To try the prompt skill, use the task in the [rewrite exercise](examples/prompt-optimize.md) and check the response against its checklist.

## License

[MIT](LICENSE). The skills and validator are based on workflows I created with Codex. The examples use synthetic data.
