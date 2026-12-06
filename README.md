# HsiuStudio Agent Skills｜技能庫

以繁體中文為主的代理人技能庫。每個技能都有清楚的用途、安裝方式與本機範例。

[English](README.en.md)

## 音效（Audio）

| 技能 | 用途 |
| --- | --- |
| [text-to-wav](skills/audio/text-to-wav/SKILL.md) | 描述一個或多個短音效，生成個別 WAV。適合遊戲、介面操作音或原型。 |

## 加到 Codex

把整個 `skills/audio/text-to-wav/` 資料夾複製到專案的 `.agents/skills/`，或在個人家目錄的 `.agents/skills/` 安裝給所有專案使用。不只複製 `SKILL.md`，還要保留腳本和配方範例。若找不到技能，可開新會話。

> 用 $text-to-wav 幫我做三個音效：低沉的撞擊、清亮的確認音、短促的碎冰。分成三個 WAV。

Codex 先把文字轉成 JSON 配方，再由本機 Python 合成。合成這一步不用網路、API 金鑰、付費音效服務或第三方音檔。不是語音、擬真錄音或完整歌曲工具。

## 不透過 AI 也能跑範例

需要 Python 3.10 或更新版本，不用裝套件。從 repo 根目錄執行：

```powershell
py -3 skills/audio/text-to-wav/scripts/render_wav.py skills/audio/text-to-wav/references/examples.json --out-dir demo
```

macOS／Linux 把 `py -3` 換成 `python3`。輸出是單聲道、16-bit PCM WAV。可修改[配方](skills/audio/text-to-wav/references/recipe.md)控制聲音長度、音高、噪音與淡入淡出。

新增技能時，放在 `skills/<類別>/<技能名稱>/`，例如音效類是 `skills/audio/`。每個技能有自己的 `SKILL.md`，只在有實際技能時開新類別。

[MIT 授權](LICENSE)
