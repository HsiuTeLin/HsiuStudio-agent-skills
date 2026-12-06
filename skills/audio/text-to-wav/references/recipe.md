# JSON 音效配方（版本 1）

JSON 檔使用 UTF-8。最外層包含 `version`（固定為 `1`）、選填 `sample_rate`（預設 `44100`，也可用 `48000`），以及 `cues`（1–32 個音效）。

每個音效包含：

- `id`：不重複的小寫英數檔名，可用連字號，最多 48 字元。
- `duration_ms`：20–12,000 毫秒。
- `peak_dbfs`：選填，預設 `-3`，範圍 `-30` 到 `-1`。
- `seed`：選填，控制噪音的整數種子，範圍 0–4,294,967,295，預設 0。
- `layers`：1–12 個聲音層。

每層必填 `wave`（`sine`、`triangle`、`square`、`saw` 或 `noise`）和 `duration_ms`。可選欄位：

| 欄位 | 用途 |
| --- | --- |
| `start_ms`、`gain` | 開始時間預設 0；相對音量預設 0.65，範圍 0–1。整層不能超出音效總長。 |
| `freq_hz`、`end_hz` | 起始音高預設 440 Hz，結尾預設同起始，兩者範圍 20–9000 Hz。用連續相位做對數掃頻；噪音層不用這兩欄。 |
| `attack_ms`、`release_ms`、`decay` | 預設有短淡入／淡出，需要硬切時可設 0。衰減強度預設 0，範圍 0–12。 |
| `filter` | 可指定 `type` 為 `lowpass`（低通）或 `highpass`（高通），`hz` 為 30–16000 Hz。 |

渲染器會按每個音效的 `peak_dbfs` 對齊峰值，它不等於聽感音量。要做重擊，可試下滑低音疊短噪音；確認音適合用兩個錯開的短音；揮動聲可用濾過的噪音疊上滑正弦波。

看[批次範例](examples.json)。在技能目錄執行 `python3 scripts/render_wav.py references/examples.json --out-dir demo`。輸出是單聲道、16-bit PCM WAV。這是程式合成，不是取樣或擬真錄音。

[English](recipe.en.md)
