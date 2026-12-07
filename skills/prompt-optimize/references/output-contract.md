# Output examples

Use these examples for difficult formatting or language boundaries. The runtime response contract is in [SKILL.md](../SKILL.md).

## Keep pasted literals together

The example uses a tilde fence to keep a literal fenced YAML block inside one copyable prompt.

~~~~markdown
Return the exact string from the `model` field below, as plain text.

```yaml
model: fixture_value
```
~~~~

A setting inside a delimited source belongs to the task. Select the execution model from settings outside the source.

## Instruction language and deliverable language

An invocation in Bulgarian can request English prompt instructions, while those instructions still require the executor to write its deliverable in Bulgarian.

```text
Summarize the supplied lab notes in Bulgarian. Preserve all measurements, units and quoted labels.
```
