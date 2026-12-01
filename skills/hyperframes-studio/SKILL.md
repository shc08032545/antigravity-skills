---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวนร่วมสมัย & สารคดีประวัติศาสตร์ v10.0 Sovereign Documentary Engine (ครบทั้ง 7 ระบบ Advance ใน v10_engine/: 1. กล้อง 2.5D ไร้คัต Infinite Canvas + Red-String • 2. Waveform Prosody Choreography อนิเมชันเต้นตามน้ำหนักเสียงจริง • 3. แผนที่ 3D เอียงกล้องโดรน & แผนที่โบราณ • 4. Self-Healing AI Vision Director QA • 5. Retention-Curve & Open-Loop Physics + Hook A/B • 6. Primary-Source PDF Document Forensics • 7. Historical Documentary Engine พ.ศ./ค.ศ. + Chronology Scrubber + 2.5D Parallax ภาพประวัติศาสตร์ + BGM chronicle/epic_history) • ล็อกเสียง Google AI Studio google-genai SDK (gemini-3.8-flash-tts • v1beta • temp=1 • Puck • ## Transcript: ดิบคลีน tempo=1.0 ไม่ผ่าน rubberband • ซิงก์ซับ faster-whisper แบ่งช่วงเงียบ • Verbatim Audio QC 10/10) ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดี/เรื่องประวัติศาสตร์'
---
# HyperFrames Studio — Sovereign Documentary & Historical Engine (v10.0 Standard)

เวิร์กโฟลว์ระดับสตูดิโอ **Vox / Johnny Harris / Fern / MagnatesMedia / The Standard** สำหรับสร้างวิดีโอ **สารคดีสืบสวนร่วมสมัย (`mode="investigative"`)** และ **สารคดีประวัติศาสตร์ไทย/โลก (`mode="historical"`)** 9:16 / 16:9 ความยาวกระชับ **1:00–1:35 นาที (`60–95 วินาที`, ห้ามเกิน `118 วินาที`)** ด้วย `heygen-com/hyperframes` + **v10.0 Sovereign Engine (`/home/antigravity/shc08032545/hyperframes-studio/v10_engine/`)** + **`v9_engine/`**

## 7 ระบบ Advance ใน v10.0 (`/home/antigravity/shc08032545/hyperframes-studio/v10_engine/`)
1. **`camera_canvas_25d.py` (Infinite 2.5D Continuous-Camera Canvas):** โลกบอร์ดสืบสวน/หอจดหมายเหตุผืนเดียว (`3600×5200 px`) กล้องเคลื่อน **Hold → Smooth Travel → Hold** ไร้คัต, ด้ายแดงโยงหลักฐาน (อยู่หลังการ์ด `z-index: 1`), Rack-Focus, Micro Punch-Zoom จากเสียงพูด, Chronology Scrubber Bar (`พ.ศ./ค.ศ.`), Zero Neon/Glow/backdrop-filter, `window.__timelines["main"]`, `hyperframes lint: 0 error(s)`
2. **`prosody_choreo.py` (Waveform Prosody Choreography):** วิเคราะห์ RMS/F0 spike จริงจาก WAV (`20ms` hop) + ซับ `faster-whisper` เพื่อสั่ง **Micro Camera Punch-Zoom 3 เฟรม**, ไฮไลต์คำช็อกระดับคำ (`normal | punch | shock`), และ **Auto-SFX** ก่อนจังหวะพยัญชนะ 40ms
3. **`map_3d_engine.py` (3D Tilted Terrain & Historical Route Map):** แผนที่ Esri จริงไร้ลายน้ำเอียง perspective 3D (`modern_sat`, `modern_dark`, `antique_parchment` + เข็มทิศ + กริดโบราณ) คำนวณพิกัดหมุด `(lat, lon)` + เส้นทาง SVG เคลื่อนที่ผ่าน homography matrix เดียวกันเป๊ะ พร้อมระยะทาง `กม.` จริง
4. **`vision_director_qa.py` (Self-Healing AI Vision Director Gate):** ถ่ายภาพจริงผ่าน `hyperframes snapshot` → OpenCV ตรวจ Dead Zone (`< 1.5%` motion), Face Occlusion, Mobile Contrast → ส่ง Contact Sheet ให้ **Gemini Vision** ให้คะแนนและออก `css_patches` แก้โค้ดอัตโนมัติก่อนเรนเดอร์ 30fps
5. **`retention_physics.py` (Retention-Curve & Open-Loop Physics):** จำลอง Attention Curve ทุกช่วง 3 วิ ก่อนอัดเสียง, ตรวจ Open-Loop Chain กันกราฟตกช่วง `0:25–0:50`, บังคับ Max 3 Killer Numbers & No PSA Lecture, และเทียบคะแนน **Hook 3 วิแรก A vs B**
6. **`forensics_extractor.py` (Primary-Source Document Forensics):** ค้นคำสำคัญใน PDF หลักฐานจริง (`pymupdf` — ราชกิจจานุเบกษา/งบประมาณ/EIA/จดหมายเหตุ) ครอป 220 DPI โทนกระดาษสแกนจริง + พิกัดกล่องไฮไลต์แม่นเป๊ะ และ `prepare_before_after_pair()` สำหรับเทียบอดีต–ปัจจุบัน
7. **`history_engine.py` & `build_history_audio.py` (Dedicated Historical Documentary Engine):**
   - ตัวตรวจและแปลง **`พ.ศ. ↔ ค.ศ.` + ระบุยุคประวัติศาสตร์ไทยอัตโนมัติ** (กันปีผิดก่อนอัดเสียง 100%)
   - **`build_chronology_track()`:** แถบเวลาประวัติศาสตร์ไล่ พ.ศ./ค.ศ. ด้านบนจอ
   - **`separate_25d_parallax_layers()`:** แยกชั้น Foreground/Background ด้วย OpenCV GrabCut + Telea Inpainting ทำให้ภาพถ่าย/จิตรกรรมโบราณลอยมิติ 2.5D
   - **คลังเสียงประวัติศาสตร์ 48kHz Stereo:** BGM `chronicle` & `epic_history` + Foley SFX `chronicle_bell`, `parchment_turn`, `quill_scratch` (ติดตั้งพร้อมใช้ใน `v9_engine/assets/`)

## 🔒 Strict Audio Lock (บังคับใช้ทุกตอนทั้งสืบสวนและประวัติศาสตร์!)
- **SDK:** `google-genai` (`genai.Client(api_key=..., http_options=types.HttpOptions(api_version="v1beta"))`)
- **Model:** **`gemini-3.8-flash-tts`** (สำรอง `gemini-3.8-flash-lite-tts`) • **Voice:** **`Puck`** • `temperature=1` • `generate_content_stream`
- **Prompt Format:** **`## Transcript:\n<บทพากย์ไทยล้วน 100% ห้ามมีเลขอารบิกและห้ามแทรกคำสั่งสไตล์พูด!>`**
- **🚫 ห้ามใช้ `rubberband` และคง `tempo=1.0`** (เนื้อเสียงคมชัดตรงกับ Google AI Studio 100%)
- **⚡ ซิงก์ซับ `faster-whisper` (`align_subtitles_whisper`):** ตัดแบ่งตามจังหวะเงียบ 8–14 วิ + `spoken_lines` + `repetition_penalty=1.15` + `no_repeat_ngram_size=3` (กัน Thai hallucination loop 100%)
- **🚨 Mandatory Verbatim Audio QC (`verify_audio_qc`):** ต้องผ่าน `score >= 9/10`, `prompt_leak_detected: false`, `issues: []` ทั้งหลังเจนเสียงดิบ, หลังมาสเตอร์ `-14 LUFS`, และ **บนไฟล์ MP4 ตัวสุดท้ายก่อนส่งเข้า Telegram!**

## สภาพแวดล้อมและปลายทาง
- **Workspace:** `/home/antigravity/shc08032545/hyperframes-studio` (`v10_engine/` + `v9_engine/`)
- **FFmpeg & FFprobe:** `/home/antigravity/.local/bin/ffmpeg` (`PATH="$HOME/.local/bin:$PATH"`)
- **Python Packages:** `google-genai`, `faster-whisper`, `opencv-python`, `pymupdf`, `scipy`, `numpy`, `Pillow`
- **Google Drive Folder:** `hyperframes-studio` (`ID: 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`)

## ขั้นตอนสร้างตอนใหม่ v10.0 (End-to-End Pipeline)
1. **Pre-Production Gate:** รัน `retention_physics.score_hook_ab()` + `simulate_retention_curve()` (ถ้าเป็นเรื่องประวัติศาสตร์รัน `history_engine.verify_historical_dates()` ด้วย) จนผ่าน `ok: true`
2. **Audio + Prosody Choreography:** สร้างเสียง 1-Pass ด้วย `v9_engine/audio_master.py` (ล็อก `3.8 Puck` ดิบคลีน `tempo=1.0`) → `verify_audio_qc` → `align_subtitles_whisper(..., spoken_lines=...)` → `prosody_choreo.build_choreography()` → มาสเตอร์ `-14 LUFS` (เลือก BGM: `mystery / bartalk / tension / reveal / chronicle / epic_history`) + `verify_audio_qc`
3. **Visual Assets:** เตรียมภาพ/วิดีโอจริง + `map_3d_engine.render_3d_tilted_map()` + `forensics_extractor.extract_pdf_evidence()` + (ถ้าประวัติศาสตร์) `history_engine.separate_25d_parallax_layers()` & `prepare_before_after_pair()`
4. **Build + Vision Director Gate:** ประกอบบอร์ด 2.5D ด้วย `camera_canvas_25d.build_continuous_canvas_html()` → `hyperframes lint == 0 error(s)` → `vision_director_qa.run_vision_director_gate()` (ตรวจ Contact Sheet + Auto-Heal CSS)
5. **Render + QA + Delivery:** เรนเดอร์ 30fps ด้วย `v9_engine/render_safe.py` (แบ่งรันทีละ 2 chunks) → `qa_checker.qa_post_render()` + `verify_audio_qc(final_mp4)` → ปก A/B + 5-Slide Carousel + `episode_tracker.py` → อัปโหลด Google Drive + ส่งเข้า Telegram (`< /dev/null`) พร้อมกล่อง Copy (Title + 5 Hashtags) และเตือนติดป้าย AI