---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวนร่วมสมัย & สารคดีประวัติศาสตร์ v11.0 Apex Viral Cinema Engine (ติดตั้งครบ 6 ระบบอัปเกรดใน v11_engine/: 1. HyperFrames 0.10.15 Core • 2. stable-ts + PyThaiNLP ซิงก์คำระดับมิลลิวินาที+ตัดช็อตเร็ว 1.8–3.5 วิ/ช็อต • 3. PySceneDetect + Perceptual PHash Registry v2.0 บังคับ 100% ฟุตเทจใหม่ห้ามซ้ำคลิปเก่า • 4. MapLibre GL JS + OpenFreeMap แผนที่ 3D บินโดรนจริง • 5. Depth-Anything-V2-Small เปลี่ยนภาพนิ่งเป็นวิดีโอ 3D Parallax 30fps • 6. Cinema Color Grading คุมโทนหนังเรื่องเดียว • คงสูตรไวรัล EP.03 & EP.05: 0–3 วิ Shock Hook, เต็มจอ 9:16 100% ซับล่าง-กลางจอพ้นปุ่ม TikTok, Mid-Video Beat Drop 0.34s + SFX แน่น, จบคำถาม 2 ขั้ว) • ล็อกเสียง google-genai SDK (gemini-3.8-flash-tts • v1beta • temp=1 • Puck • tempo=1.0 ไม่ผ่าน rubberband • Verbatim Audio QC 10/10) ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดี/เรื่องประวัติศาสตร์'
---
# HyperFrames Studio — v11.0 Apex Viral Cinema Engine (Locked Standard)

เวิร์กโฟลว์ระดับสตูดิโอ **Vox / Johnny Harris / Fern / MagnatesMedia / The Standard** ที่ผสาน **สูตรไวรัล EP.03 & EP.05** + **กฎเหล็ก 100% Fresh Footage & Rapid Sentence-Level Cuts** + **6 โมดูลอัปเกรดจริงใน `/home/antigravity/shc08032545/hyperframes-studio/v11_engine/`**

---

## 🚀 6 ระบบอัปเกรดหลักใน `v11_engine/` (ติดตั้งและทดสอบผ่านครบ 6/6 แล้ว!)
1. **`HyperFrames 0.10.15` Core (`v11_engine/templates/hyperframes.json`):** จับ Render Hang อัตโนมัติ, โหลดงานหลายช็อตเร็วขึ้น, รองรับ Catalog Blocks สำหรับ Charts & Maps
2. **`v11_engine/thai_word_align.py` (`jianfch/stable-ts` + `PyThaiNLP`):**
   - `align_thai_words_forced(wav_path, spoken_lines, karaoke_texts)` — True DTW Forced Alignment จับเสียงเข้ากับบทพูดจริงระดับคำ (เปิดตรง `0.00s` เป๊ะ 100% ไม่พลาดประโยคแรก) พร้อมสร้างแผน `rapid_cuts` (`1.8–3.5 วิ/ช็อต`) อัตโนมัติ
   - `auto_chunk_thai_subtitles()` — ตัดคำไทยด้วย `PyThaiNLP newmm` เป็น 5–6 คำ/คิวโดยไม่ตัดกลางคำ
3. **`v11_engine/fresh_footage_engine.py` (`Breakthrough/PySceneDetect` + `imagehash` PHash/DHash + Wikimedia Fetcher):**
   - **Registry v2.0 (`USED_MEDIA_REGISTRY.json`):** เก็บทั้ง SHA-256 และ **Perceptual PHash/DHash** ทุกตอนที่ผ่านมา (จับได้ทั้งไฟล์ซ้ำตรงๆ และคลิป/ภาพที่ถูกครอปหรือรีเอ็นโค้ด!)
   - `check_freshness(candidate_dir, current_ep_prefix)` — บังคับ `duplicate_count == 0` ก่อน Build!
   - `split_video_scenes(in_mp4, out_dir, min_sec=1.8, max_sec=3.5)` — หั่นคลิปยาวออกเป็นช็อตย่อย 2–3 วิอัตโนมัติด้วย `PySceneDetect`
   - `fetch_wikimedia_fresh_photos()` — ดึงภาพข่าว/ประวัติศาสตร์ใหม่ไร้ API Key พร้อมกรองซ้ำอัตโนมัติ
4. **`v11_engine/maplibre_3d_engine.py` (`maplibre/maplibre-gl-js` + `hyperknot/openfreemap` + Esri Satellite):**
   - `build_maplibre_3d_scene_html()` — สร้างฉากแผนที่ WebGL 3D บินโดรน (`pitch`, `bearing`, `zoom` interpolation + เส้นทาง GeoJSON + หมุด 3D) ซิงก์เฟรมต่อเฟรมกับ GSAP (พร้อม fallback ไป `v10_engine/map_3d_engine.py` ได้ตลอด)
5. **`v11_engine/depth_parallax_3d.py` (`DepthAnything/Depth-Anything-V2-Small-hf`):**
   - `render_3d_parallax_video(image_path, out_mp4, duration_sec=3.2, motion="dolly_orbit")` — แปลงภาพนิ่ง 9:16 จาก `generate_image` ให้เป็น **วิดีโอ 3D Parallax 30fps `1080×1920` จริง** (แยกความลึกหน้า–กลาง–หลังด้วย AI Depth Map, รันบน CPU ได้ใน ~17 วิ/คลิป, รองรับ `dolly_orbit`, `dolly_in`, `orbit_left`, `orbit_right`, `drone_rise`)!
6. **`v11_engine/cinema_color_grade.py` (CutForge-Inspired Broadcast Color Grading):**
   - `grade_clip()` / `grade_final_master(..., preset="investigative_dark"|"breaking_news"|"historical_sepia"|"natural_doc", cover_jpg=...)` — คุมโทนสีภาพยนตร์ + Subtle Grain + บีบ H.264 `< 45 MB` + ฝังปก Cover A (`attached_pic=1`) ให้ฟุตเทจทุกแหล่งสีกลืนเป็นหนังเรื่องเดียวกัน!

---

## 🚨 กฎเหล็กถาวร (บังคับใช้ทุกตอนห้ามละเมิด!)
1. **🚫 100% Fresh Footage Only:** ห้ามใช้ฟุตเทจ/ภาพซ้ำจากตอนก่อนเด็ดขาด! ต้องผ่าน `fresh_footage_engine.check_freshness(...)["ok"] == True` (`duplicate_count == 0`) — ถ้าหาฟุตเทจจริงใหม่ไม่ได้ ให้สร้างภาพใหม่ด้วย `generate_image` (9:16) แล้วแปลงเป็นวิดีโอ 3D Parallax ด้วย `depth_parallax_3d.render_3d_parallax_video()`!
2. **⚡ Rapid Sentence-Level Literal-Match Cuts (`1.8–3.5 วิ/ช็อต`, ห้ามเกิน `4.0 วิ`):** พูดประโยคไหนตัดไปช็อตนั้นทันที (`26–36` ช็อตไม่ซ้ำต่อตอนความยาว `85–105 วิ`) ไม่แช่ภาพนานจนคนดูเบื่อ!
3. **📍 ซับไทยล่าง-กลางจอ (`bottom: 355px`):** 5–6 คำ/คิว พ้นปุ่ม TikTok 100%, ไม่บังภาพตรงกลาง, ไม่มีแถบ HUD ด้านบน, ภาษาไทย 100% บนจอ, Zero Neon/Glow/backdrop-filter, `hyperframes lint: 0 errors, 0 warnings`
4. **🔥 สูตรไวรัล EP.03 & EP.05:** 0–3 วิ Visual Anomaly Shock Hook (`boom.wav` ที่ `0.05s` + พาดหัว `76px`) • จำกัด **3 Killer Numbers** • **Mid-Video 0.34s Beat Drop + Flash (`immediateRender: false`) + `sub_boom`** • จบ **คำถามชวนถก 2 ขั้ว**
5. **🔒 Strict Audio Lock:** `google-genai` SDK (`v1beta`) • **`gemini-3.8-flash-tts`** • **`Puck`** • `temperature=1` • `## Transcript:\n<ไทยล้วนไร้เลขอารบิก/อักษรย่อ>` • **`tempo=1.0` ไม่ผ่าน `rubberband`** • `-14 LUFS` • **Mandatory Verbatim Audio QC `>= 9/10`** ทั้งหลังเจนเสียงดิบ, หลังมาสเตอร์, และบนไฟล์ MP4 ตัวสุดท้าย!

## ขั้นตอนสร้างตอนใหม่ v11.0 (End-to-End Pipeline)
1. **Pre-Production Gate:** เช็กสูตร Shock Hook + รัน `v10_engine/retention_physics.score_hook_ab()` (และ `history_engine.verify_historical_dates()` ถ้าประวัติศาสตร์)
2. **Audio + Word-Level Forced Alignment:** เจนเสียง 1-Pass `3.8 Puck` (`tempo=1.0`) → `verify_audio_qc` → **`v11_engine/thai_word_align.align_thai_words_forced()`** (ได้ทั้งคำซับ 5–6 คำและ `rapid_cuts` 1.8–3.5 วิ) → `prosody_choreo` → มาสเตอร์ `-14 LUFS` พร้อม **0.34s Beat Drop** + SFX → `verify_audio_qc`
3. **100% Fresh 3D Visuals (26–36 ช็อต):** หาฟุตเทจใหม่ + หั่นฉากด้วย `PySceneDetect` + สร้างภาพ 9:16 ใหม่ด้วย `generate_image` แล้วทำเป็นวิดีโอ 3D Parallax ด้วย **`depth_parallax_3d`** + แผนที่ 3D (`maplibre_3d_engine` / `map_3d_engine`) → ตรวจ **`fresh_footage_engine.check_freshness()` (`duplicates == 0`)**!
4. **Build + Visual QA:** ประกอบ `index.html` เต็มจอ 9:16 (`cliVersion: 0.10.15`, ซับ `bottom: 355px`) → `hyperframes lint: 0 errors, 0 warnings` → ถ่าย Contact Sheet 8 เฟรม + ปก A/B ตรวจด้วยตาจริงก่อนเรนเดอร์
5. **Render + Cinema Grade + QA + Delivery:** เรนเดอร์ 30fps (`v9_engine/render_safe.py` ทีละ 1 chunk) → คุมโทนสี + บีบ `< 45 MB` + ฝังปก Cover A ด้วย **`cinema_color_grade.grade_final_master()`** → `qa_checker.qa_post_render(Path(mp4))` (`ok: true`, `decode_errors: 0`, `< 45 MB`) + `verify_audio_qc(Path(mp4))` (`>= 9/10`) → อัปเดต `USED_MEDIA_REGISTRY.json` (`rebuild_registry_v2()`) & `EPISODE_TRACKER.md` → อัปโหลด Google Drive (`1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`) + ส่งเข้า Telegram (`< /dev/null`) พร้อม 1-Tap Copy และเตือนติดป้าย AI