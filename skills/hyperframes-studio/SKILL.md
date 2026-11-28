---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวน/เล่าเรื่อง v9.0 Pro Engine (Adaptive Storytelling + ตอนจบคำถามปลายเปิดชวนคอมเมนต์ + Hybrid 3 แกน + ครบ 6 ระบบสตูดิโอใน v9_engine/: Broadcast Audio Mastering -14 LUFS/Shure SM7B EQ/Sidechain Auto-Ducking + คลัง SFX/BGM 4 มู้ด + Real Thailand Geo/Satellite Map + Editorial Article Highlight ไร้ Neon + 16mm Film Grain + Brand Identity Kit & Source Badge + Modular Component Engine 7 Templates + Auto-QA Gate + A/B Cover 3:4 Safe Zone + 5-Slide Carousel + Episode Analytics Tracker) • ล็อกเสียงหลักประจำช่อง Google AI Studio Gemini 3.8 Flash TTS (gemini-3.8-flash-tts • เสียง Puck 1-Pass • Pitch F0 ~106Hz & drift ≤ ±14Hz) + ซับ Karaoke TikTok Safe Zone (bottom: 410px) ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดีเล่าเรื่อง'
---
# HyperFrames Studio — Pro Documentary Engine (v9.0 Standard)

เวิร์กโฟลว์ระดับสตูดิโอ **Vox / Johnny Harris / Fern / MagnatesMedia / The Standard** สำหรับสร้างวิดีโอสารคดีสืบสวนและเรื่องลับไทย 9:16 / 16:9 **ความยาวกระชับ 1:00–1:35 นาที (`60–95 วินาที`, ห้ามเกิน `118 วินาที`)** ด้วย `heygen-com/hyperframes` + **HyperFrames v9.0 Pro Engine (`/home/antigravity/shc08032545/hyperframes-studio/v9_engine/`)** + เสียงพากย์ไทย 1-Pass **ล็อกเสียงหลักประจำช่อง: Google AI Studio `gemini-3.8-flash-tts` (`Puck` • Pitch F0 `~106 Hz` • `drift ≤ ±14 Hz` • Broadcast Mastering `-14 LUFS`)**

## โครงสร้าง v9.0 Pro Engine (`/home/antigravity/shc08032545/hyperframes-studio/v9_engine/`)
1. **`build_sound_library.py` & `assets/sfx/` + `assets/bgm/`:** คลัง Foley SFX จริง (Mixkit + Studio Foley: `camera_shutter`, `paper_tear`, `stamp_hit`, `type_tick`, `tape_rip`, `marker_swipe`, `sub_boom`, `riser`, `whoosh_soft`, `brand_intro`) และ BGM 4 มู้ด 48kHz Stereo (`mystery`, `bartalk`, `tension`, `reveal`)
2. **`audio_master.py`:** ระบบมาสเตอร์เสียงระดับออกอากาศ:
   - ล็อก `gemini-3.8-flash-tts` (`Puck`, 1-Pass, ตรวจ `RIFF` WAV อัตโนมัติ, สำรอง `gemini-3.8-flash-lite-tts` เฉพาะตอนติด 429)
   - ล็อก Pitch F0 `~106.0 Hz` (`drift ≤ 14.0 Hz`) ด้วย `rubberband=pitch=<106.0/median>:formant=preserved`
   - **Shure SM7B Warm Broadcast Voice Chain** (Highpass 75Hz + Warm Body 185Hz + Nasal Cut 420Hz + Presence 3.4kHz + Air 9.5kHz + Vocal Comp)
   - **Auto-Ducking BGM** ด้วย FFmpeg `sidechaincompress` + **Frame-Accurate SFX Cue Mixer** + **0.8s Channel Signature Intro**
   - **2-Pass EBU R128 Broadcast Loudness Mastering (`-14 LUFS`, True Peak `-1.0 dBTP`)**
3. **`geo_map.py`:** แผนที่ประเทศไทย/ภูมิภาคของจริงแบบ **ไร้ลายน้ำ 100%** (Esri World Dark Gray Base / Esri World Imagery Satellite / Esri Physical / OSM) พร้อมฟังก์ชันคำนวณพิกัด `(lat, lon) → (px, py)` ตรงจุดเป๊ะสำหรับวาดเส้นทางวิ่งและหมุดปัก
4. **`brand_kit.json`:** ชุด Brand Identity ประจำช่องถาวร (`เรื่องลับไทย` • Editorial Obsidian `#121316`, Archival Paper `#F4EFE6`, Signal Red `#D63A2E`, Archival Amber `#D89B28`, ฟอนต์ `Noto Sans Thai` + `Noto Serif Thai`, Zero Neon/Glow, ป้ายเครดิต `ที่มา: ...` และ 16mm Film Grain)
5. **`component_engine.py`:** Modular Scene Engine **7 Templates มาตรฐาน** (ผ่าน `hyperframes lint: 0 error(s)` อัตโนมัติ พร้อม `window.__timelines["main"]`, TikTok Safe Zone Karaoke `bottom: 410px`, และ `<video preload="auto">` ลูกตรง `#root`):
   - `real_callout` — ฟุตเทจจริง/ภาพข่าว HD + Callout + Source Badge
   - `paper_collage` — ภาพตัดแปะขอบกระดาษฉีก + เทปกาว + Stop-motion 2.5D wobble
   - `thai_geo_map` — แผนที่ Esri จริง + เส้นทาง SVG วิ่ง + กล้อง 2.5D Pan/Zoom
   - `article_highlight` — หน้าข่าว/เอกสารทางการบนกระดาษครีม + ปากกาไฮไลต์ปาดหลังตัวหนังสือทีละวลี (`isolation: isolate`, ห้าม Neon)
   - `scale_analogy` — ตัวเลขวิ่ง `tabular-nums` + เทียบสเกลเห็นภาพ + กราฟแท่งเปรียบเทียบ
   - `beat_drop` — จังหวะเงียบ `0.34s` + คำสำคัญ/ตัวเลขยักษ์กระแทกจอ
   - `open_question` — การ์ดปิดท้ายคำถามปลายเปิดชวนคิดและชวนคอมเมนต์
6. **`qa_checker.py`:** ประตูตรวจ QA อัตโนมัติทั้ง Pre-Render (100% ภาษาไทย, TikTok Safe Zone `bottom >= 380px`, Zero-Repeat media, ห้าม `backdrop-filter`/`transition`, `hyperframes lint == 0 error(s)`) และ Post-Render (`decode_errors == 0`, `≤ 118s`, `< 45 MB`, `attached_pic == 1`, `-15.5` ถึง `-12.5 LUFS`)
7. **`hook_cover_lab.py`:** สร้างปก 9:16 คลีนๆ **2 เวอร์ชัน (A: Investigative Dramatic vs B: Editorial Paper)** + ภาพเทียบ A/B พร้อมกรอบ **3:4 TikTok/Reels Profile Grid Safe Zone** กันหัวข้อโดนตัด
8. **`carousel_gen.py`:** แตก 1 ตอนเป็น **5 สไลด์ Editorial Carousel (`1080×1350`, 4:5)** พร้อมภาพ Contact Strip สำหรับลง TikTok Photo Mode / Instagram / Facebook
9. **`episode_tracker.py` & `render_safe.py`:** ตารางเก็บสถิติทุกตอน (`EPISODE_TRACKER.md` + `episode_tracker.json`) เพื่อวิเคราะห์ว่าสูตรไหน/ปกแบบไหนยอดวิวสูงสุด และตัวเรนเดอร์ 30fps แบบแบ่งช่วง ~20 วิ (`--low-memory-mode --experimental-fast-capture=false`, watchdog 60 วิ, Lossless Concat + Pass 2 ฝังปก `attached_pic=1` ห้ามใส่ `-shortest`)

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
4. **เลือกสูตรเล่าเรื่องอัตโนมัติ:** `Mystery Thriller` / `Bar-Talk` / `Fast-Hook 60 วิ` พร้อมระบุเหตุผลในแผน
5. **💬 ตอนจบคำถามปลายเปิดชวนคอมเมนต์ (บังคับทุกตอน!):** ปิดท้ายด้วยคำถามปลายเปิดคมๆ ผูกตรงกับปมของเรื่อง
6. **ภาษาไทยล้วน 100% + เลขอารบิกบนจอ (`0–9`) + คำอ่านไทย 100% ในบทส่ง TTS**

### 2. Strict Audio Lock (`gemini-3.8-flash-tts` • `Puck` • `106 Hz` • `-14 LUFS`)
- ใช้ `v9_engine/audio_master.py` ทุกตอน: 1-Pass `gemini-3.8-flash-tts` (`Puck`, ตรวจ `RIFF` WAV) → ล็อก Pitch `106.0 Hz` (`drift ≤ ±14.0 Hz`) → Shure SM7B Warm EQ → 4-Mood BGM Sidechain Auto-Ducking → Foley SFX ซิงก์ตรงจังหวะ → 2-Pass EBU R128 `-14 LUFS`

### 3. Hybrid 3-Pillar + Zero Neon + TikTok Safe Zone (`bottom: 410px`)
- สลับ 3 แกนตลอดคลิป (Real+Callout 35–40% • Paper Cutout Collage 30–35% • Geo Map / Article Highlight / Scale Analogy 30%), ห้ามวางแกนเดิมติดกันเกิน 2 ช็อต, ห้ามซ้ำฟุตเทจ/ภาพ (Zero-Repeat)
- **Zero Neon / Zero Glow / Zero Glassmorphism** — ใช้กระดาษจริง ปากกาไฮไลต์กึ่งโปร่งแสงหลังตัวอักษร (`isolation: isolate`) และฟิล์มเกรนเบาๆ
- ใส่ป้ายแหล่งที่มาเล็กๆ (`ที่มา: ...`) ในช็อตตัวเลขสำคัญ
- ล็อก `#karaoke-wrap` ที่ **`bottom: 410px`** (ห้ามต่ำกว่า `380px`), การ์ดเนื้อหาอยู่เหนือ `y <= 1360px` และเว้นขอบขวา `≥ 150px` พ้นปุ่ม TikTok

### 4. QA, Render, Multi-Platform & ส่งมอบ
1. รัน `python3 v9_engine/qa_checker.py --pre <project_dir>` → ต้องผ่าน `ok: true` และ `lint_errors: 0`
2. สร้าง **A/B Cover (`hook_cover_lab.py`)** + พรีวิว **Contact Sheet (`hyperframes snapshot --at ...`)** ตรวจด้วย `view_file` ก่อนเรนเดอร์ 30fps
3. เรนเดอร์ด้วย `v9_engine/render_safe.py` → ตรวจซ้ำด้วย `qa_checker.py --post <final.mp4>` (`decode_errors: 0`, `-14 LUFS`, `attached_pic=1`, `< 45 MB`)
4. อัปเดตสถิติลง `episode_tracker.py` และสร้าง **5-Slide Carousel (`carousel_gen.py`)** เมื่อผู้ใช้ต้องการหรือทำชุดลงหลายแพลตฟอร์ม
5. ส่ง **MP4 + Cover + กล่อง 1-Tap Copy (Title + 5 Hashtags) + เตือนติดป้ายเนื้อหา AI** เข้า Telegram (`< /dev/null`) และอัปโหลดขึ้น Google Drive (`1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`)