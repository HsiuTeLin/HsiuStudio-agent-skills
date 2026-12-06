# HsiuStudio Agent Skills

A collection of small skills that give coding agents repeatable, local workflows.

## Audio

| Skill | What it does | Requirements |
| --- | --- | --- |
| [text-to-wav](skills/audio/text-to-wav/SKILL.md) | Turns one or more sound descriptions into separate synthesized WAV sound effects. | An agent such as Codex to write the recipe; Python 3.10+ to render it. |

## Install in Codex

Copy the whole `skills/audio/text-to-wav/` folder, not just `SKILL.md`, to `.agents/skills/` in your project or `~/.agents/skills/` for all projects. On Windows, `~` is your user home directory. If the skill does not appear, start a new session. See [OpenAI's installation reference](https://developers.openai.com/api/reference/cli) for the directory conventions.

Example request:

> Use $text-to-wav to create three separate WAVs: a low thud, a bright UI confirmation, and a short ice crack.

The agent turns the description into a JSON recipe. The local Python renderer synthesizes audio from that recipe. It doesn't interpret plain text directly, use recordings, or require a sound-generation API, samples, internet access, or an API key. This is for short sound effects, not speech, realistic recordings, or songs.

## Run locally without an agent

From the repository directory:

```sh
python3 skills/audio/text-to-wav/scripts/render_wav.py skills/audio/text-to-wav/references/examples.json --out-dir demo
```

On Windows, use `py -3` instead of `python3` if needed. The demo produces three mono, 16-bit PCM WAVs. The renderer refuses to overwrite existing files: choose a new output folder to render again. See the [recipe reference](skills/audio/text-to-wav/references/recipe.md) for options.

Run the tests with `python3 -m unittest discover -s tests -v`. No Python dependencies need to be installed.

## Add another skill

Put it under `skills/<category>/<skill-name>/` with a `SKILL.md`; keep required scripts and examples in that folder. Add a row to the catalog and a repeatable test when appropriate.

[繁體中文](README.zh-TW.md) · [MIT License](LICENSE)
