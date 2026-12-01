---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวน/เล่าเรื่อง v9.0 Pro Engine (Adaptive Storytelling + ตอนจบคำถามปลายเปิดชวนคอมเมนต์ + Hybrid 3 แกน + ครบ 6 ระบบสตูดิโอใน v9_engine/: Broadcast Audio Mastering -14 LUFS/Sidechain Auto-Ducking + คลัง SFX/BGM 4 มู้ด + Real Thailand Geo/Satellite Map + Editorial Article Highlight ไร้ Neon + 16mm Film Grain + Brand Identity Kit & Source Badge + Modular Component Engine 7 Templates + Auto-QA Gate + A/B Cover 3:4 Safe Zone + 5-Slide Carousel + Episode Analytics Tracker) • ล็อกเสียงหลักประจำช่อง Google AI Studio SDK google-genai (gemini-3.8-flash-tts • api_version=v1beta • temperature=1 • เสียง Puck • ## Transcript: ดิบคลีน 1-Pass tempo=1.0 ไม่ผ่าน rubberband • ซิงก์ซับระดับเสี้ยววินาทีด้วย faster-whisper • Verbatim Audio QC 10/10) + ซับ Karaoke TikTok Safe Zone (bottom: 410px) ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดีเล่าเรื่อง'
---
# HyperFrames Studio — Pro Documentary Engine (v9.0 Standard)

เวิร์กโฟลว์ระดับสตูดิโอ **Vox / Johnny Harris / Fern / MagnatesMedia / The Standard** สำหรับสร้างวิดีโอสารคดีสืบสวนและเรื่องลับไทย 9:16 / 16:9 **ความยาวกระชับ 1:00–1:35 นาที (`60–95 วินาที`, ห้ามเกิน `118 วินาที`)** ด้วย `heygen-com/hyperframes` + **HyperFrames v9.0 Pro Engine (`/home/antigravity/shc08032545/hyperframes-studio/v9_engine/`)** + เสียงพากย์ไทย 1-Pass **🔒 ล็อกเสียงหลักประจำช่องถาวร (โค้ด Google AI Studio): `google-genai` SDK (`api_version="v1beta"`) • `gemini-3.8-flash-tts` • เสียง `Puck` • `temperature=1` • รูปแบบ `## Transcript:\n...` ดิบคลีน (`tempo=1.0`, ไม่ผ่าน `rubberband`!) + ซิงก์ซับระดับเสี้ยววินาทีด้วย `faster-whisper` (`spoken_lines` + `condition_on_previous_text=False`) + Verbatim Audio QC 10/10 + Broadcast Mastering `-14 LUFS`**

## โครงสร้าง v9.0 Pro Engine (`/home/antigravity/shc08032545/hyperframes-studio/v9_engine/`)
1. **`build_sound_library.py` & `assets/sfx/` + `assets/bgm/`:** คลัง Foley SFX จริง (Mixkit + Studio Foley: `camera_shutter`, `paper_tear`, `stamp_hit`, `type_tick`, `tape_rip`, `marker_swipe`, `sub_boom`, `riser`, `whoosh_soft`, `brand_intro`) และ BGM 4 มู้ด 48kHz Stereo (`mystery`, `bartalk`, `tension`, `reveal`)
2. **`audio_master.py`:** ระบบมาสเตอร์เสียงระดับออกอากาศ + ซิงก์ซับ `faster-whisper` + ด่านบังคับ **Verbatim Audio QC Gate (`verify_audio_qc`)**:
   - **🔒 ล็อกเสียงหลักประจำช่องถาวร (ตามโค้ด Google AI Studio เป๊ะ):**
     - SDK: `google-genai` (`genai.Client(api_key=..., http_options=types.HttpOptions(api_version="v1beta"))`)
     - Model: **`gemini-3.8-flash-tts`** (สำรองตอนติด 429: `gemini-3.8-flash-lite-tts`)
     - Voice: **`Puck`** (`prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name="Puck")`)
     - Config: `temperature=1`, `response_modalities=["audio"]`, สตรีมผ่าน `client.models.generate_content_stream(...)` + เติม RIFF WAV header อัตโนมัติตาม `mime_type`
     - Prompt format: **`## Transcript:\n<บทพากย์ไทยล้วน 100% ห้ามมีตัวเลขอารบิกและห้ามแทรกคำสั่งสไตล์พูดเด็ดขาด!>`**
   - **🚫 ห้ามใช้ `rubberband` บิด Pitch และห้ามเร่ง `atempo` เปลี่ยนเนื้อเสียง!** ใช้ `tempo=1.0` คงเนื้อเสียงและจังหวะจริงเหมือน Google AI Studio Playground 100% (ตัดเงียบหัวไฟล์ + `highpass=f=70` + `alimiter=limit=0.95` เท่านั้น)
   - **⚡ ซิงก์ซับแม่นยำระดับเสี้ยววินาที (`align_subtitles_whisper`):** ใช้ `faster-whisper` (`small`, `language="th"`, `word_timestamps=True`, `beam_size=5`, `temperature=0.0`, `condition_on_previous_text=False`) ส่ง 16kHz float32 numpy array (เลี่ยง PyAV v19) และส่ง `spoken_lines` คู่กับ `KARAOKE_TEXTS` เพื่อจับเวลาซับครบทุกบรรทัดแบบไม่หลุดแม้แต่วินาทีเดียว — **ห้ามให้ LLM เดาเวลาซับเองเด็ดขาด!**
   - **Auto-Ducking BGM (`-20.0 dB` + `sidechaincompress`)** + **Foley SFX (`-10` ถึง `-12.5 dB`)** + **2-Pass EBU R128 (`-14 LUFS`, `-1.0 dBTP`)**
   - **🚨 Mandatory Verbatim Audio QC Gate (`verify_audio_qc`):** บังคับถอดเสียงจริงด้วย `gemini-3-flash-preview` ทั้งหลังเจนเสียงดิบ, หลังมาสเตอร์, และ **บนไฟล์ MP4 ตัวสุดท้ายก่อนส่งเข้า Telegram ทุกครั้ง!** ต้องผ่าน `prompt_leak_detected: false`, `starts_with_expected_opening: true`, `intelligibility_score >= 9/10`, และ `issues: []`!
3. **`geo_map.py`:** แผนที่ประเทศไทย/ภูมิภาคของจริงแบบ **ไร้ลายน้ำ 100%** (Esri World Dark Gray Base / Esri World Imagery Satellite / Esri Physical / OSM) พร้อมคำนวณพิกัด `(lat, lon) → (px, py)` ตรงจุดเป๊ะ (บันทึกภาพดาวเทียมเป็น JPEG `< 500 KB`)
4. **`brand_kit.json`:** ชุด Brand Identity ประจำช่องถาวร (`เรื่องลับไทย` • Editorial Obsidian `#121316`, Archival Paper `#F4EFE6`, Signal Red `#D63A2E`, Archival Amber `#D89B28`, ฟอนต์ `Noto Sans Thai` + `Noto Serif Thai`, Zero Neon/Glow, ป้ายเครดิต `ที่มา: ...` และ 16mm Film Grain)
5. **`component_engine.py`:** Modular Scene Engine **7 Templates มาตรฐาน** (`real_callout`, `paper_collage`, `thai_geo_map`, `article_highlight`, `scale_analogy`, `beat_drop`, `open_question`) ผ่าน `hyperframes lint: 0 error(s)` อัตโนมัติ พร้อม `window.__timelines["main"]`, TikTok Safe Zone Karaoke `bottom: 410px`, และ `<video preload="auto">` ลูกตรง `#root`
6. **`qa_checker.py`:** ประตูตรวจ QA อัตโนมัติทั้ง Pre-Render (100% ภาษาไทย, TikTok Safe Zone `bottom >= 380px`, Zero-Repeat media, `hyperframes lint == 0 error(s)`) และ Post-Render (`decode_errors == 0`, `≤ 118s`, `< 45 MB`, `attached_pic == 1`, `-15.5` ถึง `-12.5 LUFS`)
7. **`hook_cover_lab.py`:** สร้างปก 9:16 คลีนๆ **2 เวอร์ชัน (A: Investigative Dramatic vs B: Editorial Paper)** + ภาพเทียบ A/B พร้อมกรอบ **3:4 TikTok/Reels Profile Grid Safe Zone**
8. **`carousel_gen.py`:** แตก 1 ตอนเป็น **5 สไลด์ Editorial Carousel (`1080×1350`, 4:5)** สำหรับ TikTok Photo Mode / Instagram / Facebook
9. **`episode_tracker.py` & `render_safe.py`:** ตารางเก็บสถิติทุกตอน (`EPISODE_TRACKER.md`) และตัวเรนเดอร์ 30fps แบบแบ่งช่วงพร้อม non-blocking `select.select()` watchdog + Lossless Concat + Pass 2 ฝังปก `attached_pic=1` (ห้ามใส่ `-shortest`)

## สภาพแวดล้อมและปลายทาง
- **Workspace:** `/home/antigravity/shc08032545/hyperframes-studio`
- **FFmpeg & FFprobe:** `/home/antigravity/.local/bin/ffmpeg` (ตั้ง `PATH="$HOME/.local/bin:$PATH"` ก่อนรัน `hyperframes`)
- **Python Dependencies:** `google-genai`, `faster-whisper`, `scipy`, `numpy`, `Pillow`
- **API Keys (ห้าม print/echo เด็ดขาด!):** `GEMINI_API_KEY` / `GOOGLE_API_KEY` ใน `~/.env` หรือ `/home/antigravity/TradingAgents/.env`
- **Google Drive Folder:** `hyperframes-studio` (`ID: 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`)

---

## กฎเหล็กโปรดักชัน v9.0 (บังคับทำทุกตอน!)

### 1. Adaptive Storytelling Engine + ตอนจบคำถามปลายเปิดชวนคอมเมนต์
1. **Max 3 Killer Numbers Rule:** คัดเฉพาะ **2–3 ตัวเลขที่ช็อกและจำติดหัวที่สุด** แล้วแปลงเป็น Visual Analogy เห็นภาพทันที
2. **No PSA / No Lecture Rule:** ห้ามสอนข้อ 1, 2, 3 ยาวๆ แบบกรมประชาสัมพันธ์
3. **Show, Don't Tell:** บทพากย์เป้าหมาย **`~850–1,200 ตัวอักษรไทย`** เพื่อคุมเวลาสุดท้ายที่ **`1:00–1:35 นาที`** (`60–95 วินาที`, ห้ามเกิน `118.0 วินาที`)
4. **เลือกสูตรเล่าเรื่องอัตโนมัติ:** `Mystery Thriller` / `Bar-Talk` / `Fast-Hook 60 วิ`
5. **💬 ตอนจบคำถามปลายเปิดชวนคอมเมนต์ (บังคับทุกตอน!):** ปิดท้ายด้วยคำถามปลายเปิดคมๆ ผูกตรงกับปมของเรื่อง
6. **ภาษาไทยล้วน 100% + เลขอารบิกบนจอ (`0–9`) + คำอ่านไทย 100% ในบทส่ง TTS**

### 2. Strict Audio Lock (`google-genai` • `gemini-3.8-flash-tts` • `Puck` ดิบคลีน) & `faster-whisper` Exact Sync
- ใช้ `v9_engine/audio_master.py` ทุกตอน: 1-Pass `google-genai` SDK (`v1beta`, `gemini-3.8-flash-tts`, `Puck`, `temperature=1`, `## Transcript:\n...`, NO `rubberband`, `tempo=1.0`) → `verify_audio_qc` (`score ≥ 9/10`, `leak: false`) → **`align_subtitles_whisper(..., spoken_lines=SPOKEN_LINES)`** → Sidechain `bgm` (`-20.0 dB`) + Foley SFX → 2-Pass EBU R128 `-14 LUFS` → **`verify_audio_qc` ซ้ำบนไฟล์มาสเตอร์และ MP4 สุดท้ายก่อนส่งมอบ!**

### 3. Hybrid 3-Pillar + Zero Neon + TikTok Safe Zone (`bottom: 410px`)
- สลับ 3 แกนตลอดคลิป, Zero-Repeat, ตรวจทุกไฟล์ภาพ/วิดีโอด้วย Contact Sheet (`view_file`) ก่อนเรนเดอร์เสมอ
- **Zero Neon / Zero Glow / Zero Glassmorphism** + ป้ายแหล่งที่มา (`ที่มา: ...`) + `#karaoke-wrap` ที่ **`bottom: 410px`**

### 4. QA, Render, Multi-Platform & ส่งมอบ
1. `qa_checker.py --pre` → `ok: true`, `lint_errors: 0`
2. A/B Cover (`hook_cover_lab.py`) + 12-scene Contact Sheet ตรวจด้วย `view_file` ก่อนเรนเดอร์
3. เรนเดอร์ด้วย `render_safe.py` (แบ่งรันทีละ 2 chunks เพื่อไม่ติด timeout 10 นาที) → `qa_checker.py --post` + **`verify_audio_qc(final_mp4)`**
4. บันทึกลง `episode_tracker.py` + สร้าง 5-Slide Carousel (`carousel_gen.py`)
5. ส่ง **MP4 + ปก + กล่อง Copy (Title + 5 Hashtags) + เตือนติดป้าย AI** เข้า Telegram (`< /dev/null`) และอัปโหลดขึ้น Google Drive (`1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`)