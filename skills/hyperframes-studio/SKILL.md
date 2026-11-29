---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวน/เล่าเรื่อง v9.0 Pro Engine (Adaptive Storytelling + ตอนจบคำถามปลายเปิดชวนคอมเมนต์ + Hybrid 3 แกน + ครบ 6 ระบบสตูดิโอใน v9_engine/: Broadcast Audio Mastering -14 LUFS/Shure SM7B EQ/Sidechain Auto-Ducking + คลัง SFX/BGM 4 มู้ด + Real Thailand Geo/Satellite Map + Editorial Article Highlight ไร้ Neon + 16mm Film Grain + Brand Identity Kit & Source Badge + Modular Component Engine 7 Templates + Auto-QA Gate + A/B Cover 3:4 Safe Zone + 5-Slide Carousel + Episode Analytics Tracker) • ล็อกเสียงหลักประจำช่อง Google AI Studio Gemini 3.8 Flash TTS (gemini-3.8-flash-tts • เสียง Puck 1-Pass • Pitch F0 ~106Hz & drift ≤ ±14Hz) + ซับ Karaoke TikTok Safe Zone (bottom: 410px) ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดีเล่าเรื่อง'
---
# HyperFrames Studio — Pro Documentary Engine (v9.0 Standard)

เวิร์กโฟลว์ระดับสตูดิโอ **Vox / Johnny Harris / Fern / MagnatesMedia / The Standard** สำหรับสร้างวิดีโอสารคดีสืบสวนและเรื่องลับไทย 9:16 / 16:9 **ความยาวกระชับ 1:00–1:35 นาที (`60–95 วินาที`, ห้ามเกิน `118 วินาที`)** ด้วย `heygen-com/hyperframes` + **HyperFrames v9.0 Pro Engine (`/home/antigravity/shc08032545/hyperframes-studio/v9_engine/`)** + เสียงพากย์ไทย 1-Pass **ล็อกเสียงหลักประจำช่อง: Google AI Studio `gemini-3.8-flash-tts` (`Puck` • Pure-Script Only • Verbatim Audio QC ≥ 9/10 • Broadcast Mastering `-14 LUFS`)**

## โครงสร้าง v9.0 Pro Engine (`/home/antigravity/shc08032545/hyperframes-studio/v9_engine/`)
1. **`build_sound_library.py` & `assets/sfx/` + `assets/bgm/`:** คลัง Foley SFX จริง (Mixkit + Studio Foley: `camera_shutter`, `paper_tear`, `stamp_hit`, `type_tick`, `tape_rip`, `marker_swipe`, `sub_boom`, `riser`, `whoosh_soft`, `brand_intro`) และ BGM 4 มู้ด 48kHz Stereo (`mystery`, `bartalk`, `tension`, `reveal`)
2. **`audio_master.py`:** ระบบมาสเตอร์เสียงระดับออกอากาศ + ด่านบังคับ **Verbatim Audio QC Gate (`verify_audio_qc`)**:
   - **🚨 กฎเหล็ก `gemini-3.8-flash-tts` (ห้ามละเมิดเด็ดขาด!):** โมเดล `gemini-3.8-*` อ่านข้อความทุกตัวอักษรที่อยู่ใน `contents` ออกเสียงทั้งหมด — **ห้ามใส่คำสั่ง style prompt นำหน้าบทพูดใน `contents` เด็ดขาด!** ให้ส่ง **เฉพาะบทพูดภาษาไทยล้วน (Pure Spoken Thai Script Only)** เท่านั้น + ตรวจ `RIFF` WAV อัตโนมัติ (สำรอง `gemini-3.8-flash-lite-tts` เฉพาะตอนติด 429)
   - **คุมวรรณยุกต์ไทยคมชัด:** ใช้ `atempo=1.12` + จูน Pitch นุ่มๆ จำกัดไว้ไม่เกิน `±7%` (`[0.93, 1.07]`) เพื่อไม่ให้เสียงเพี้ยนหรือบิดวรรณยุกต์ไทย (`drift ≤ 14.0 Hz`)
   - **Shure SM7B Warm Broadcast Voice Chain** + **Auto-Ducking BGM (`-19.5 dB` + `sidechaincompress`)** + **Foley SFX (`-10` ถึง `-12 dB`)** + **2-Pass EBU R128 (`-14 LUFS`, `-1.0 dBTP`)**
   - **🚨 Mandatory Verbatim Audio QC Gate (`verify_audio_qc`):** บังคับถอดเสียงจริงด้วย `gemini-3-flash-preview` ทั้งหลังเจนเสียงดิบ, หลังมาสเตอร์, และ **บนไฟล์ MP4 ตัวสุดท้ายก่อนส่งเข้า Telegram ทุกครั้ง!** ต้องผ่าน `prompt_leak_detected: false`, `starts_with_expected_opening: true`, `intelligibility_score >= 9/10`, และ `issues: []`!
3. **`geo_map.py`:** แผนที่ประเทศไทย/ภูมิภาคของจริงแบบ **ไร้ลายน้ำ 100%** (Esri World Dark Gray Base / Esri World Imagery Satellite / Esri Physical / OSM) พร้อมคำนวณพิกัด `(lat, lon) → (px, py)` ตรงจุดเป๊ะ (บันทึกเป็น JPEG `< 500 KB` หากเป็นภาพดาวเทียมเพื่อให้ HyperFrames inline ได้ทันที)
4. **`brand_kit.json`:** ชุด Brand Identity ประจำช่องถาวร (`เรื่องลับไทย` • Editorial Obsidian `#121316`, Archival Paper `#F4EFE6`, Signal Red `#D63A2E`, Archival Amber `#D89B28`, ฟอนต์ `Noto Sans Thai` + `Noto Serif Thai`, Zero Neon/Glow, ป้ายเครดิต `ที่มา: ...` และ 16mm Film Grain)
5. **`component_engine.py`:** Modular Scene Engine **7 Templates มาตรฐาน** (`real_callout`, `paper_collage`, `thai_geo_map`, `article_highlight`, `scale_analogy`, `beat_drop`, `open_question`) ผ่าน `hyperframes lint: 0 error(s)` อัตโนมัติ พร้อม `window.__timelines["main"]`, TikTok Safe Zone Karaoke `bottom: 410px`, และ `<video preload="auto">` ลูกตรง `#root`
6. **`qa_checker.py`:** ประตูตรวจ QA อัตโนมัติทั้ง Pre-Render (100% ภาษาไทย, TikTok Safe Zone `bottom >= 380px`, Zero-Repeat media, `hyperframes lint == 0 error(s)`) และ Post-Render (`decode_errors == 0`, `≤ 118s`, `< 45 MB`, `attached_pic == 1`, `-15.5` ถึง `-12.5 LUFS`)
7. **`hook_cover_lab.py`:** สร้างปก 9:16 คลีนๆ **2 เวอร์ชัน (A: Investigative Dramatic vs B: Editorial Paper)** + ภาพเทียบ A/B พร้อมกรอบ **3:4 TikTok/Reels Profile Grid Safe Zone**
8. **`carousel_gen.py`:** แตก 1 ตอนเป็น **5 สไลด์ Editorial Carousel (`1080×1350`, 4:5)** สำหรับ TikTok Photo Mode / Instagram / Facebook
9. **`episode_tracker.py` & `render_safe.py`:** ตารางเก็บสถิติทุกตอน (`EPISODE_TRACKER.md`) และตัวเรนเดอร์ 30fps แบบแบ่งช่วงพร้อม non-blocking `select.select()` watchdog + Lossless Concat + Pass 2 ฝังปก `attached_pic=1` (ห้ามใส่ `-shortest`)

## สภาพแวดล้อมและปลายทาง
- **Workspace:** `/home/antigravity/shc08032545/hyperframes-studio`
- **FFmpeg & FFprobe:** `/home/antigravity/.local/bin/ffmpeg` (ตั้ง `PATH="$HOME/.local/bin:$PATH"` ก่อนรัน `hyperframes`)
- **API Keys (ห้าม print/echo เด็ดขาด!):** `GOOGLE_API_KEY` ใน `/home/antigravity/TradingAgents/.env`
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

### 2. Strict Audio Lock & Mandatory Verbatim Audio QC
- ใช้ `v9_engine/audio_master.py` ทุกตอน: 1-Pass `gemini-3.8-flash-tts` (`Puck`, **Pure Script Only ห้ามใส่ style prompt**, ตรวจ `RIFF` WAV) → `verify_audio_qc` (`score ≥ 9/10`, `leak: false`) → `atempo=1.12` + gentle pitch lock (`±7%` max) + SM7B EQ → `gemini-3-flash-preview` exact alignment → Sidechain `bgm` (`-19.5 dB`) + Foley SFX → 2-Pass EBU R128 `-14 LUFS` → **`verify_audio_qc` ซ้ำบนไฟล์มาสเตอร์และ MP4 สุดท้ายก่อนส่งมอบ!**

### 3. Hybrid 3-Pillar + Zero Neon + TikTok Safe Zone (`bottom: 410px`)
- สลับ 3 แกนตลอดคลิป, Zero-Repeat, ตรวจทุกไฟล์ภาพ/วิดีโอด้วย Contact Sheet (`view_file`) ก่อนเรนเดอร์เสมอ
- **Zero Neon / Zero Glow / Zero Glassmorphism** + ป้ายแหล่งที่มา (`ที่มา: ...`) + `#karaoke-wrap` ที่ **`bottom: 410px`**

### 4. QA, Render, Multi-Platform & ส่งมอบ
1. `qa_checker.py --pre` → `ok: true`, `lint_errors: 0`
2. A/B Cover (`hook_cover_lab.py`) + 12-scene Contact Sheet ตรวจด้วย `view_file` ก่อนเรนเดอร์
3. เรนเดอร์ด้วย `render_safe.py` (แบ่งรันทีละ 2 chunks เพื่อไม่ติด timeout 10 นาที) → `qa_checker.py --post` + **`verify_audio_qc(final_mp4)`**
4. บันทึกลง `episode_tracker.py` + สร้าง 5-Slide Carousel (`carousel_gen.py`)
5. ส่ง **MP4 + ปก + กล่อง Copy (Title + 5 Hashtags) + เตือนติดป้าย AI** เข้า Telegram (`< /dev/null`) และอัปโหลดขึ้น Google Drive (`1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`)