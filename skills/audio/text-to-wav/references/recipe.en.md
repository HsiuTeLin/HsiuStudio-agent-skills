# Recipe format, version 1

UTF-8 JSON: root keys `version` (=1), optional `sample_rate` (44100 default, or 48000), and `cues` (1–32 objects). Each cue: `id` (unique lowercase ASCII slug up to 48 characters), `duration_ms` (20–12000), optional `peak_dbfs` (−3 default, −30 to −1), optional integer `seed` (0–4294967295, default 0), and `layers` (1–12).

Each layer requires `wave`: `sine`, `triangle`, `square`, `saw`, or `noise`; and `duration_ms`. Optional fields:

- `start_ms` (default 0) and `gain` (default 0.65, between 0 and 1). Layer end must fit within cue.
- `freq_hz` (440 default, 20–9000) and `end_hz` (defaults to start frequency). Logarithmic pitch sweep, phase continuous. Do not supply pitch fields on noise layers; use a filter instead.
- `attack_ms`, `release_ms` (auto short ramps by default; 0 is allowed for an intentional hard cut); `decay` (0–12, 0 default; applies exponential decay).
- `filter`: optional object with `type` = `lowpass` or `highpass` and `hz` (30–16000); one-pole, static frequency.

Gain is relative per layer; the renderer peak-normalizes the mix per cue, so use different `peak_dbfs` values to make one cue quieter than another. Peak dBFS is not perceived loudness. Read the resulting PCM report and check the intent by ear when possible. To make a sound heavier, try a falling sub tone plus short band-shaped impact noise. For a brighter confirmation, try two short offset pitched layers. A swoosh can use filtered noise and a brief rising sine. Change timing, pitch and density before simply turning a cue up.

See [examples](examples.json) for one batch. Use `python scripts/render_wav.py references/examples.json --out-dir demo` from the skill directory to render it. Files are mono 16-bit little-endian PCM. This is procedural SFX synthesis, not naturalistic or sampled audio.

[繁體中文](recipe.md)
