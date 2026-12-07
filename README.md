# Codex Workflow Skills

I wrote these four skills with Codex for tasks I kept repeating. Each skill has its own instructions and supporting references. The examples use fictional data and show the result to look for.

| Skill | When to use it | Try it |
| --- | --- | --- |
| [prompt-optimize](skills/prompt-optimize/SKILL.md) | Rewrite a task prompt, preserve its constraints and recommend a suitable model and environment for a later run. | [Rewrite exercise](examples/prompt-optimize.md) |
| [codex-repo-readiness](skills/codex-repo-readiness/SKILL.md) | Audit a repository, set up authorized Codex components, or prepare a kickoff with a testable first task. | [Passing fixture](examples/readiness/valid/), [broken reference](examples/readiness/broken/) |
| [resume-work](skills/resume-work/SKILL.md) | Reconstruct an interrupted milestone from repository evidence, then continue the authorized work. | [Recovery exercise](examples/resume-work.md) |
| [tailor-cv](skills/tailor-cv/SKILL.md) | Map evidence to a vacancy, preserve a CV's layout and verify the exported local files. | [Fictional candidate and vacancy](examples/tailor-cv.md) |

## Install a skill in a Codex project

Copy the desired directory from `skills/` into the target repository's `.agents/skills/` directory, keeping the skill folder name and contents together. Start a Codex session in that repository and invoke the skill by name, such as `$codex-repo-readiness`. If you already have a skill of the same name, select the project copy or use a clean project to try this version. [Codex skill documentation](https://learn.chatgpt.com/docs/build-skills)

The readiness helpers use Python 3.11 or later. Optional checks may use Codex or a YAML parser. Vault setup is explicit and can run without Obsidian open. Opening or registering a vault requires the app. Document editing and PDF export for `tailor-cv` require a locally available Word-compatible editor and renderer. The text-only exercise runs without a renderer.

## Run the validator demo

From a clean checkout, run:

```sh
python -I skills/codex-repo-readiness/scripts/validate_readiness.py examples/readiness/valid
python -I skills/codex-repo-readiness/scripts/validate_readiness.py examples/readiness/broken
```

The first command exits 0. The second exits 1 and reports a missing reference from `AGENTS.md`. These two commands run offline and require no Codex model. `-I` runs Python in isolated mode.

To try the model-driven skills, use the sample for each skill and compare the output to the checklist. Discovery, activation and the quality of the resulting work are separate checks.

## License

[MIT](LICENSE). The skills and validator are based on workflows I created with Codex. The examples use synthetic data.
