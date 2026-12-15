# HsiuStudio Agent Skills

A collection of small skills that give coding agents repeatable, local workflows.

## Art

[direct-illustration](skills/art/direct-illustration/SKILL.md) guides illustration and game art critiques, edits and prompts while preserving the requested style. Rendering requires an image tool.

> Use $direct-illustration to critique the terrain in this game scene. Preserve the route and grid positions.

## Design

[mobile-game-ui-ux](skills/design/mobile-game-ui-ux/SKILL.md) guides mobile game UI/UX for HUDs, touch controls, menus and flows, game feel, and store/FTUE constraints. Engine-agnostic.

> Use $mobile-game-ui-ux to review this combat HUD for portrait one-thumb play. Call out touch-target and hierarchy issues.

## Audio

| Skill | What it does | Requirements |
| --- | --- | --- |
| [text-to-wav](skills/audio/text-to-wav/SKILL.md) | Turns one or more sound descriptions into separate synthesized WAV sound effects. | An agent such as Codex to write the recipe; Python 3.10+ to render it. |

## Workflow

These four [Agent Skills](https://agentskills.io/specification) modes are standalone. Pick one per task.

- [Self-review](skills/workflow/autonomous-self-review/SKILL.md): one agent executes, reviews evidence, and continues.
- [Independent review](skills/workflow/autonomous-independent-review/SKILL.md): a separate reviewer checks each batch.
- [Hybrid](skills/workflow/autonomous-hybrid/SKILL.md): self-review for routine work; independent reviews for high-risk work and milestones.
- [Supervised](skills/workflow/autonomous-supervised/SKILL.md): wait for explicit approval before each new batch.

Each folder includes Traditional Chinese prompts for starting and resuming. These instructions do not create background jobs or grant additional permissions.

## Install in Codex

Copy the whole skill folder (for example, `skills/workflow/autonomous-hybrid/` or `skills/audio/text-to-wav/`), not just `SKILL.md`, to `.agents/skills/` in your project or `~/.agents/skills/` for all projects. On Windows, `~` is your user home directory. If the skill does not appear, start a new session. See [OpenAI's installation reference](https://developers.openai.com/api/reference/cli) for the directory conventions.

Example request:

> Use $text-to-wav to create three separate WAVs: a low thud, a bright UI confirmation, and a short ice crack.

The agent turns the description into a JSON recipe. The local Python renderer synthesizes audio from that recipe. It doesn't interpret plain text directly, use recordings, or require a sound-generation API, samples, internet access, or an API key. This is for short sound effects, not speech, realistic recordings, or songs.

## Run locally without an agent

From the repository directory:

```sh
python3 skills/audio/text-to-wav/scripts/render_wav.py skills/audio/text-to-wav/references/examples.json --out-dir demo
```

On Windows, use `py -3` instead of `python3` if needed. The demo produces three mono, 16-bit PCM WAVs. The renderer refuses to overwrite existing files: choose a new output folder to render again. See the [recipe reference](skills/audio/text-to-wav/references/recipe.en.md) for options.

Run the tests with `python3 -m unittest discover -s tests -v`. No Python dependencies need to be installed.

## Add another skill

Put it under `skills/<category>/<skill-name>/` with a `SKILL.md`; keep required scripts and examples in that folder. Add a row to the catalog and a repeatable test when appropriate.

[繁體中文](README.md) · [MIT License](LICENSE)

## Batch execution optimization

- [batch-execution-optimizer](skills/workflow/batch-execution-optimizer/SKILL.md): General-purpose batching, fixture reuse, throughput measurement and quality control (V1.0.0).
