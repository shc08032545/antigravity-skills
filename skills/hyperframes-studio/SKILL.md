---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวนร่วมสมัย & สารคดีประวัติศาสตร์ v10.4 Fresh-Footage & Rapid-Cut Viral Cinema Engine (กฎเหล็ก: 100% ฟุตเทจใหม่ทุกตอนห้ามซ้ำคลิปก่อนเช็กผ่าน USED_MEDIA_REGISTRY.json ถ้าไม่มีให้หามาใหม่หรือเจนใหม่ด้วย generate_image • ตัดช็อตเร็วตามคำพูดทุกประโยค 1.8–3.5 วิ/ช็อต 26–36 ช็อตไม่ซ้ำ ห้ามแช่ภาพนาน • ล็อกสูตรไวรัล EP.03 & EP.05: 0–3 วิ Shock Hook ภาพผิดปกติ+จังหวัด/ตัวเลขจริง, เต็มจอ 9:16 100% ไม่มีแถบบน, ซับไทย 5–6 คำล่าง-กลางจอพ้นปุ่ม TikTok, Mid-Video Beat Drop 0.34s + SFX แน่น, จบคำถามชวนถก 2 ขั้ว) • ล็อกเสียง Google AI Studio google-genai SDK (gemini-3.8-flash-tts • v1beta • temp=1 • Puck • ## Transcript: ดิบคลีน tempo=1.0 ไม่ผ่าน rubberband • ซิงก์ซับ faster-whisper • Verbatim Audio QC 10/10) ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดี/เรื่องประวัติศาสตร์'
---
# HyperFrames Studio — Fresh-Footage & Rapid-Cut Viral Cinema Engine (v10.4 Locked Standard)

เวิร์กโฟลว์ระดับสตูดิโอ **Vox / Johnny Harris / Fern / MagnatesMedia / The Standard** ที่ล็อกสูตรไวรัลจากตอนที่ยอดวิวและ Retention สูงสุดของช่อง (**EP.03 บ่อไฟลุกสระแก้ว** + **EP.05 ปลาหมอคางดำ**) ผสานกฎเหล็ก **100% Fresh Footage ห้ามซ้ำคลิปเก่า** + **ตัดช็อตเร็วตามทุกประโยคพูด (1.8–3.5 วิ/ช็อต)** + **เต็มจอ 9:16 100% ซับล่าง-กลางจอ**

---

## 🚨 NEW PERMANENT RULES (v10.4 — บังคับใช้ทุกตอนห้ามละเมิด!)

### กฎเหล็ก #1: 🚫 100% Fresh Footage Only — ห้ามใช้ฟุตเทจ/ภาพซ้ำกับคลิปก่อนเด็ดขาด!
- **ห้ามคัดลอกคลิป `<video>` หรือรูปภาพจากโฟลเดอร์ `epXX_*` ตอนเก่ามาใช้ซ้ำในตอนใหม่เด็ดขาด!**
- ลำดับการหาภาพ/ฟุตเทจใหม่สำหรับทุกช็อตในตอนใหม่:
  1. **ค้นหาและดาวน์โหลดฟุตเทจจริงใหม่เฉพาะเรื่อง** (Pexels / Pixabay / Wikimedia Commons / NASA / ภาพข่าวหรือคลิปสาธารณะที่ยังไม่เคยใช้ในตอนก่อน)
  2. **ถ้าหาฟุตเทจจริงที่ตรงบทไม่ได้ → สร้างใหม่ทันทีด้วย `generate_image` (สัดส่วน `9:16` สไตล์ Reuters Photojournalism ไร้ข้อความ) หรือสร้างแผนที่ 3D ใหม่ / กราฟแอนิเมชันใหม่เฉพาะตอนนั้น!**
- **Cross-Episode Duplicate Gate:** ก่อน Build `index.html` ทุกครั้ง ต้องตรวจ SHA-256 hash ของทุกไฟล์ใน `assets/videos/` และ `assets/media/` เทียบกับ `/home/antigravity/shc08032545/hyperframes-studio/USED_MEDIA_REGISTRY.json` — หากเจอ hash ซ้ำกับตอนเก่าต้องเปลี่ยน/เจนใหม่ทันที และอัปเดต Registry หลังเรนเดอร์ผ่าน!

### กฎเหล็ก #2: ⚡ Rapid Sentence-Level Literal-Match Cuts (พูดประโยคไหนตัดไปช็อตนั้นเลย ห้ามแช่ภาพนาน!)
- **1 ประโยค/วลีพูด = 1 ช็อตใหม่ทันที!**
- ความยาวต่อช็อต: **`1.8–3.5 วินาที/ช็อต` (ห้ามแช่ภาพนิ่งหรือช็อตเดี่ยวเกิน `4.0 วินาที` เด็ดขาด!)**
- สำหรับคลิปยาว `85–105 วินาที` ต้องมีอย่างน้อย **`26–36 ช็อตไม่ซ้ำกันเลย`** พูดคำไหนเห็นภาพ/ฟุตเทจ/แผนที่/กราฟตรงกับคำนั้นแบบ **Literal-Match 100%** เพื่อไม่ให้คนดูเบื่อและดึง Retention พุ่งตลอดคลิป!

### กฎเหล็ก #3: 📍 ตำแหน่งซับไทยมาตรฐาน — ล่าง-กลางจอ (`bottom: 355px`)
- วางซับคาราโอเกะไทย **5–6 คำ/คิว** ที่ **ล่าง-กลางจอ (`left: 50%; bottom: 355px; transform: translateX(-50%)`)** พ้นโซนปุ่ม TikTok ด้านล่าง (`0–275px`) 100% และ **ไม่บังจุดโฟกัสของภาพ/แผนที่/กราฟตรงกลางจอ**
- ห่อทุกคำด้วย `.kw-word { display: inline-block; white-space: nowrap; }` กันตัดกลางคำ 100%, ไฮไลต์คำช็อกสีทอง/แดง, ไม่มีกล่องทึบเกะกะ, **ไม่มีแถบ HUD/Chronology Bar ด้านบน**, **ภาษาไทย 100% บนจอ**

---

## 🔥 VIRAL STYLE LOCK (สูตรไวรัลจาก EP.03 & EP.05)

### 1. Hook 0–3 วินาทีแรก ("Visual Anomaly + Shock Fact ทันที")
- ห้ามเกริ่นอ้อมค้อม ห้ามเริ่มด้วยคำถามเนิบๆ!
- **0.00–3.00 วิแรก ต้องเปิดด้วยเหตุการณ์ผิดปกติชวนช็อกจริง + ตัวเลขหรือชื่อจังหวัดในไทย** + `boom.wav` ที่ `0.05s` + พาดหัวใหญ่ 1 บรรทัดชัดเจน (`font-size: 76px`)

### 2. โครงสร้างเล่าเรื่อง 7 Acts แบบ Mystery Thriller + 0.34s Mid-Video Beat Drop
1. **Act 1 (0–12s) — Shock Hook:** ภาพผิดปกติ/วิกฤตจริง + ตัวเลข/จังหวัด + คำถามนำ *"มายังไง มาแกะรอยกันครับ"*
2. **Act 2 (12–26s) — ต้นตอที่ซ่อนอยู่:** จุดเกิดเหตุจริง หลักฐานและพื้นที่จริง (แผนที่ 3D ดาวเทียม)
3. **Act 3 (26–42s) — ขยายสเกลความน่ากลัว:** ผลกระทบเคมี/ตัวเลขช็อก (จำกัด **3 Killer Numbers หลัก** ไม่ให้ล้นสมอง)
4. **Act 4 (42–60s) — ⚡ MID-VIDEO BEAT DROP (`0.34s` หยุด BGM + แฟลช `immediateRender: false` + `boom.wav`):** ปล่อยจุดหักมุมช็อกที่สุดกันกราฟตกกลางคลิป!
5. **Act 5 (60–74s) — ผลกระทบใกล้ตัว / ลามข้ามพื้นที่:** ชุมชนจริง + แผนที่ 3D เส้นทางเชื่อมโยง
6. **Act 6 (74–86s) — ต้นตอระบบ / แรงจูงใจ / มาตรการรัฐ:** กราฟเปรียบเทียบต้นทุน/ค่าปรับ
7. **Act 7 (86–102s) — 2-Side Debate CTA:** สรุป 3 ตัวเลข + การ์ดคำถามชวนถก **2 ขั้ว** กระตุ้นคอมเมนต์ทันที
- **ความยาวเป้าหมาย:** **1:25–1:45 นาที (`85–105 วินาที`, ห้ามเกิน `118 วินาที`)**

### 3. มาตรฐานภาพและเสียงระดับ Broadcast
- **เต็มจอ 9:16 ขอบชนขอบ 100% (`1080×1920`) ทุกฉาก** • Direct-child `<video>` ใต้ `#root` (ZERO StaticGuard errors) • Zero Neon/Glow/backdrop-filter • Zero CSS transitions • `hyperframes lint: 0 errors, 0 warnings`
- **SFX แน่นทุกจุดเปลี่ยนช็อต:** `sub_boom`, `whoosh_soft`, `camera_shutter`, `stamp_hit`, `paper_tear` + BGM `mystery / tension` (หรือ `chronicle / epic_history` สำหรับประวัติศาสตร์) พร้อม **0.34s Beat Drop**

---

## 🔒 Strict Audio Lock (บังคับใช้ทุกตอนทั้งสืบสวนและประวัติศาสตร์!)
- **SDK:** `google-genai` (`genai.Client(api_key=..., http_options=types.HttpOptions(api_version="v1beta"))`)
- **Model:** **`gemini-3.8-flash-tts`** (สำรอง `gemini-3.8-flash-lite-tts`) • **Voice:** **`Puck`** • `temperature=1` • `generate_content_stream`
- **Prompt Format:** **`## Transcript:\n<บทพากย์ไทยล้วน 100% ห้ามมีเลขอารบิก ห้ามมีอักษรย่ออย่าง ฯ และห้ามแทรกคำสั่งสไตล์พูด!>`**
- **🚫 ห้ามใช้ `rubberband` และคง `tempo=1.0`** (เนื้อเสียงคมชัดตรงกับ Google AI Studio 100%)
- **⚡ ซิงก์ซับ `faster-whisper` (`align_subtitles_whisper`):** ตัดแบ่งตามจังหวะเงียบ 8–14 วิ + `spoken_lines` + 0.00s start guard
- **🚨 Mandatory Verbatim Audio QC (`verify_audio_qc`):** ต้องผ่าน `score >= 9/10`, `prompt_leak_detected: false`, `issues: []` ทั้งหลังเจนเสียงดิบ, หลังมาสเตอร์ `-14 LUFS`, และ **บนไฟล์ MP4 ตัวสุดท้ายก่อนส่งเข้า Telegram!**

## สภาพแวดล้อมและปลายทาง
- **Workspace:** `/home/antigravity/shc08032545/hyperframes-studio` (`v10_engine/`, `v9_engine/`, `VIRAL_STYLE_LOCK.md`, `USED_MEDIA_REGISTRY.json`)
- **FFmpeg & FFprobe:** `/home/antigravity/.local/bin/ffmpeg` (`PATH="$HOME/.local/bin:$PATH"`)
- **Google Drive Folder:** `hyperframes-studio` (`ID: 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`)

## ขั้นตอนสร้างตอนใหม่ v10.4 (End-to-End Pipeline)
1. **Pre-Production Gate:** เช็กสูตร **EP.03/EP.05 Viral Shock Hook** + รัน `retention_physics.score_hook_ab()` (และ `history_engine.verify_historical_dates()` ถ้าเป็นประวัติศาสตร์)
2. **Audio + Prosody Choreography:** เจนเสียง 1-Pass (`3.8 Puck` ดิบคลีน `tempo=1.0`) → `verify_audio_qc` → `align_subtitles_whisper` → `prosody_choreo.build_choreography()` → มาสเตอร์ `-14 LUFS` พร้อม **0.34s Mid-Video Beat Drop** (`apad` + `fltp 48kHz stereo` BGM + SFX แน่น) → `verify_audio_qc`
3. **100% Fresh Visual Assets (Zero Cross-Episode Reuse!):** ค้นหาฟุตเทจจริงใหม่ / เจนภาพ 9:16 ใหม่ด้วย `generate_image` / เรนเดอร์แผนที่ 3D ใหม่ (`full_bleed=True`) ให้ครบ **26–36 ช็อต (1.8–3.5 วิ/ช็อต)** → ตรวจ SHA-256 hash กับ `USED_MEDIA_REGISTRY.json` ต้องซ้ำ = `0`!
4. **Build + Visual QA:** ประกอบ `index.html` เต็มจอ 9:16 100% (ซับล่าง-กลางจอ `bottom: 355px`, `#beat-flash` ต้องใส่ `immediateRender: false`) → `hyperframes lint: 0 errors, 0 warnings` → ถ่าย Contact Sheet 8 เฟรม + ปก A/B ตรวจด้วยตาจริงก่อนเรนเดอร์
5. **Safe Render + Post-Render QA + Delivery:** เรนเดอร์ 30fps ด้วย `v9_engine/render_safe.py` (รันทีละ 1 chunk `~19–21s` กัน timeout 100%) → ถ้าขนาดเกิน `43 MB` บีบ H.264 Broadcast (`-crf 23 -maxrate 2800k -bufsize 5600k -pix_fmt yuv420p` + Pass 2 ฝัง Cover A `attached_pic=1` ห้ามใช้ `-shortest`) → `qa_checker.qa_post_render(Path(mp4))` (`ok: true`, `decode_errors: 0`, `< 45 MB`) + `verify_audio_qc(Path(mp4))` (`>= 9/10`) → อัปเดต `USED_MEDIA_REGISTRY.json` & `EPISODE_TRACKER.md` → อัปโหลด Google Drive + ส่งเข้า Telegram (`< /dev/null`) พร้อม 1-Tap Copy และเตือนติดป้าย AI