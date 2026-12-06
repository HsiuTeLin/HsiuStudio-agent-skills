#!/usr/bin/env python3
"""Render short deterministic PCM WAV cues from a validated JSON recipe."""
import argparse
from array import array
import json
import math
from pathlib import Path
import random
import re
import sys
import tempfile
import wave

WAVES = {"sine", "triangle", "square", "saw", "noise"}


def object_with_keys(value, allowed, required, label):
    if not isinstance(value, dict) or set(value) - set(allowed) or set(required) - set(value):
        raise ValueError(f"{label}: invalid keys or not an object")
    return value


def number(value, low, high, label):
    if type(value) not in (int, float) or not (low <= value <= high):
        raise ValueError(f"{label}: expected a number in [{low}, {high}]")
    return value


def unique_keys(pairs):
    value = dict(pairs)
    if len(value) != len(pairs):
        raise ValueError("duplicate JSON key")
    return value


def validate(recipe):
    object_with_keys(recipe, ("version", "sample_rate", "cues"), ("version", "cues"), "recipe")
    rate = recipe.get("sample_rate", 44100)
    if type(recipe["version"]) is not int or recipe["version"] != 1 or type(rate) is not int or rate not in (44100, 48000):
        raise ValueError("expected recipe version 1 and sample rate 44100 or 48000")
    cues = recipe["cues"]
    if not isinstance(cues, list) or not 1 <= len(cues) <= 32:
        raise ValueError("expected 1–32 cues")
    names = set()
    for cue in cues:
        object_with_keys(cue, ("id", "duration_ms", "peak_dbfs", "seed", "layers"), ("id", "duration_ms", "layers"), "cue")
        name = cue["id"]
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,47}", name) or name in names:
            raise ValueError("cue IDs must be unique ASCII slugs up to 48 characters")
        if name in {"con", "prn", "aux", "nul"} or re.fullmatch(r"(com|lpt)[0-9]", name):
            raise ValueError(f"{name}: Windows-reserved filename")
        names.add(name)
        total = number(cue["duration_ms"], 20, 12000, f"{name}.duration_ms")
        number(cue.get("peak_dbfs", -3), -30, -1, f"{name}.peak_dbfs")
        seed = cue.get("seed", 0)
        if type(seed) is not int or not 0 <= seed <= 2**32 - 1:
            raise ValueError(f"{name}.seed: expected a 32-bit nonnegative integer")
        layers = cue["layers"]
        if not isinstance(layers, list) or not 1 <= len(layers) <= 12:
            raise ValueError(f"{name}: expected 1–12 layers")
        for i, layer in enumerate(layers):
            label = f"{name}.layers[{i}]"
            object_with_keys(layer, ("wave", "duration_ms", "start_ms", "gain", "freq_hz", "end_hz", "attack_ms", "release_ms", "decay", "filter"), ("wave", "duration_ms"), label)
            if not isinstance(layer["wave"], str) or layer["wave"] not in WAVES:
                raise ValueError(f"{label}: unsupported wave")
            start = number(layer.get("start_ms", 0), 0, total, f"{label}.start_ms")
            dur = number(layer["duration_ms"], 2, total, f"{label}.duration_ms")
            if start + dur > total + 1e-8:
                raise ValueError(f"{label}: layer extends beyond cue")
            if layer["wave"] == "noise" and ("freq_hz" in layer or "end_hz" in layer):
                raise ValueError(f"{label}: noise does not use freq_hz/end_hz; use filter")
            for key, default, lo, hi in (
                ("gain", .65, 0, 1), ("freq_hz", 440, 20, 9000),
                ("end_hz", 440, 20, 9000), ("attack_ms", 0, 0, dur),
                ("release_ms", 0, 0, dur), ("decay", 0, 0, 12)
            ):
                number(layer.get(key, default), lo, hi, f"{label}.{key}")
            if "filter" in layer:
                f = object_with_keys(layer["filter"], ("type", "hz"), ("type", "hz"), f"{label}.filter")
                if f["type"] not in ("lowpass", "highpass"):
                    raise ValueError(f"{label}.filter: expected lowpass/highpass")
                number(f["hz"], 30, 16000, f"{label}.filter.hz")
    return rate, cues


def polyblep(p, dt):
    if p < dt:
        t = p / dt
        return t + t - t*t - 1
    if p > 1 - dt:
        t = (p-1) / dt
        return t*t + t + t + 1
    return 0


def mix_layer(mix, rate, layer, noise_seed):
    start = round(layer.get("start_ms", 0) * rate / 1000)
    dur_ms = layer["duration_ms"]
    n = min(len(mix)-start, round(dur_ms*rate/1000))
    attack = round(layer.get("attack_ms", min(4, dur_ms*.15))*rate/1000)
    release = round(layer.get("release_ms", min(22, dur_ms*.35))*rate/1000)
    gain = layer.get("gain", .65)
    if gain == 0:
        return
    freq = layer.get("freq_hz", 440)
    ratio = (layer.get("end_hz", freq)/freq)**(1/max(n-1,1))
    decay_rate = math.exp(-layer.get("decay", 0)/max(n-1,1))
    wave_type = layer["wave"]
    rng = random.Random(noise_seed) if wave_type == "noise" else None
    setting = layer.get("filter")
    alpha = -math.expm1(-math.tau * setting["hz"]/rate) if setting else None
    lowpass = setting and setting["type"] == "lowpass"
    phase, lp, decay = 0.0, 0.0, 1.0
    for i in range(n):
        delta = freq/rate
        if wave_type == "noise":
            y = rng.random()*2-1
        elif wave_type == "sine":
            y = math.sin(math.tau*phase)
        elif wave_type == "triangle":
            y = 1-4*abs(phase-.5)
        elif wave_type == "saw":
            y = 2*phase-1-polyblep(phase,delta)
        else:
            y = (1 if phase < .5 else -1) + polyblep(phase,delta) - polyblep((phase+.5)%1,delta)
        phase = (phase+delta)%1
        freq *= ratio
        if alpha is not None:
            lp += alpha * (y-lp)
            y = lp if lowpass else y-lp
        attack_amp = min(1,i/attack) if attack else 1
        release_amp = min(1,(n-1-i)/release) if release else 1
        mix[start+i] += y*gain*attack_amp*release_amp*decay
        decay *= decay_rate


def render(cue, rate, out):
    n = round(cue["duration_ms"] * rate / 1000)
    mix = array("d", [0]) * n
    for i, layer in enumerate(cue["layers"]):
        mix_layer(mix, rate, layer, cue.get("seed", 0)*65537+i)
    peak = max(map(abs,mix))
    if peak <= 1e-12:
        raise ValueError(f"{cue['id']}: silent result")
    scalar = 32767 * (10**(cue.get("peak_dbfs", -3)/20)) / peak
    pcm = array("h", (round(v*scalar) for v in mix))
    peak_pcm = max(map(abs,pcm))
    if peak_pcm >= 32767:
        raise ValueError(f"{cue['id']}: clipping")
    if sys.byteorder == "big":
        pcm.byteswap()
    name = cue["id"] + ".wav"
    with wave.open(str(out/name), "wb") as f:
        f.setparams((1,2,rate,len(pcm),"NONE","not compressed"))
        f.writeframes(pcm.tobytes())
    with wave.open(str(out/name), "rb") as f:
        if (f.getnchannels(),f.getsampwidth(),f.getframerate(),f.getnframes()) != (1,2,rate,n):
            raise RuntimeError(f"{name}: written WAV did not match requested format")
    return {"file":name,"channels":1,"bits":16,"sample_rate":rate,"frames":n,
            "duration_ms":round(n/rate*1000,3),"peak_dbfs":round(20*math.log10(peak_pcm/32767),3)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipe", type=Path)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    try:
        with args.recipe.open("rb") as recipe_file:
            raw = recipe_file.read(256_001)
        if len(raw) > 256_000:
            raise ValueError("recipe exceeds 256 KB")
        rate, cues = validate(json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique_keys))
        names = [cue["id"] + ".wav" for cue in cues]
        out = args.out_dir
        if out.exists() and not out.is_dir():
            raise ValueError("output path is not a directory")
        for name in names:
            path=out/name
            if path.exists() or path.is_symlink():
                raise ValueError(f"would overwrite {name}; choose another output directory")
        out.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=out) as temp:
            work = Path(temp)
            report = [render(cue,rate,work) for cue in cues]
            for name in names:
                with (out/name).open("xb") as f:
                    f.write((work/name).read_bytes())
        print(json.dumps({"status":"ok","files":report},indent=2))
    except (OSError, ValueError) as e:
        parser.exit(2, f"render_wav: {e}\n")


if __name__ == "__main__":
    main()
