import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import wave

SKILL = Path(__file__).resolve().parents[1] / "skills" / "audio" / "text-to-wav"
SCRIPT = SKILL / "scripts" / "render_wav.py"
EXAMPLES = SKILL / "references" / "examples.json"


class TextToWavTest(unittest.TestCase):
    def run_cli(self, recipe, out):
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(recipe), "--out-dir", str(out)],
            capture_output=True, text=True, timeout=20,
        )

    def test_batch_pcm_and_repeatability(self):
        with tempfile.TemporaryDirectory() as root:
            a, b = Path(root) / "a", Path(root) / "b"
            r = self.run_cli(EXAMPLES, a)
            self.assertEqual(r.returncode, 0, r.stderr)
            again = self.run_cli(EXAMPLES, b)
            self.assertEqual(again.returncode, 0, again.stderr)
            report = json.loads(r.stdout)
            self.assertEqual([x["file"] for x in report["files"]],
                             ["heavy-impact.wav", "bright-chime.wav", "ice-crackle.wav"])
            for obj in report["files"]:
                name = obj["file"]
                with wave.open(str(a / name), "rb") as sound:
                    self.assertEqual((sound.getnchannels(), sound.getsampwidth(), sound.getframerate()),
                                     (1, 2, 44100))
                    self.assertEqual(sound.getnframes(), obj["frames"])
                    self.assertTrue(any(sound.readframes(sound.getnframes())))
                self.assertLess(obj["peak_dbfs"], -1)
                self.assertEqual(hashlib.sha256((a / name).read_bytes()).digest(),
                                 hashlib.sha256((b / name).read_bytes()).digest())
            before = (a / "heavy-impact.wav").read_bytes()
            denied = self.run_cli(EXAMPLES, a)
            self.assertNotEqual(denied.returncode, 0)
            self.assertIn("would overwrite", denied.stderr)
            self.assertEqual((a / "heavy-impact.wav").read_bytes(), before)

    def test_single_cue_48k(self):
        with tempfile.TemporaryDirectory() as root:
            d = Path(root)
            cue = {"id": "blip", "duration_ms": 80, "layers": [{"wave": "sine", "duration_ms": 75}]}
            recipe = d / "single.json"
            recipe.write_text(json.dumps({"version": 1, "sample_rate": 48000, "cues": [cue]}))
            r = self.run_cli(recipe, d / "out")
            self.assertEqual(r.returncode, 0, r.stderr)
            with wave.open(str(d / "out" / "blip.wav"), "rb") as sound:
                self.assertEqual((sound.getnframes(), sound.getframerate()), (3840, 48000))

    def test_rejects_invalid_and_silent_without_outputs(self):
        with tempfile.TemporaryDirectory() as root:
            d = Path(root)
            for cue, error in [
                ({"id": "../escape", "duration_ms": 20, "layers": []}, "ASCII slugs"),
                ({"id": "mute", "duration_ms": 20, "layers":
                    [{"wave": "sine", "duration_ms": 20, "gain": 0}]}, "silent result"),
            ]:
                with self.subTest(cue=cue["id"]):
                    recipe = d / "cue.json"
                    recipe.write_text(json.dumps({"version": 1, "cues": [cue]}))
                    r = self.run_cli(recipe, d / "out")
                    self.assertNotEqual(r.returncode, 0)
                    self.assertIn(error, r.stderr)
                    self.assertEqual(list((d / "out").glob("*.wav")), [])


if __name__ == "__main__":
    unittest.main()
