---
name: text-to-wav
description: Turn one or more natural-language descriptions into separate original synthesized WAV sound effects using a local recipe renderer. Use for game, UI, and short sound cues, including requests in Chinese. Not for speech, realistic field recordings, audio extraction, or full songs.
---

# Text to WAV

1. Infer one cue per requested sound. If a description names multiple layers of one sound (e.g. attack swoosh followed by impact), keep those layers in one WAV unless separate files are requested. For a batch, preserve user order and use descriptive unique lowercase ASCII filenames. Ask only if an ambiguity would materially change the result.
2. Read [recipe reference](references/recipe.md). Translate each description into a short JSON recipe: timing, pitch movement, waveform, noise/filter and envelope as appropriate. The agent writes JSON; the renderer does not interpret natural language. No API, browser, samples, or third-party audio is needed.
3. Write the recipe alongside or separately from the requested output in an authorized working directory. Render all cues in one call to the bundled script, using `python`, `python3`, or `py -3`:

   ```sh
   python path/to/text-to-wav/scripts/render_wav.py recipe.json --out-dir generated-sfx
   ```

4. Use the JSON report to verify every requested cue was written, has the expected duration, and is not silent or clipped. If listening is available, listen and refine; if not, don't say you listened. Deliver WAV files separately; provide a ZIP plus a name-to-description list when a large batch is easier to download as one package. Keep the recipe available for revision when useful. Do not alter game projects, push assets, or install anything beyond the user's request.
