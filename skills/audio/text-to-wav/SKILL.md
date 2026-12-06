---
name: text-to-wav
description: 把一段或多段自然語言描述合成個別 WAV 音效（procedural sound effects）。適合遊戲、介面操作音和短提示，不適用於語音、擬真錄音、音訊擷取或完整歌曲。
---

# 從文字做 WAV 音效

1. 每個要求的音效各做一個 WAV。同一段音效若由多層組成，例如揮動聲接撞擊聲，除非使用者要求拆開，否則混成一檔。批次維持使用者指定順序，用不重複的小寫英數檔名。
2. 先讀[配方規格](references/recipe.md)和[範例](references/examples.json)。把描述換成 JSON 配方，指定時長、音高變化、波形、噪音、濾波與淡入淡出。由代理人撰寫 JSON；本機渲染程式不直接解析自然語言。不用雲端 API、金鑰或外部音檔。
3. 把配方存到本次工作目錄。從技能目錄執行一次渲染所有音效：

   ```sh
   python3 scripts/render_wav.py recipe.json --out-dir generated-sfx
   ```

   Windows 可把 `python3` 換成 `py -3`。如果輸出檔已存在，改用新資料夾，避免覆寫。
4. 依 JSON 回報核對檔名、數量、長度，確認沒有靜音或削波。能試聽就試聽再調整；沒聽過不要聲稱聽過。通常逐一交付 WAV，批次較大時可加 ZIP 和檔名對照。除非使用者要求，不修改遊戲專案、不推送素材、不安裝其他工具。
