---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวนร่วมสมัย & สารคดีประวัติศาสตร์ v12.2 + Cartography v12.3 มาตรฐานเดียวกันทุกตอน (Single Source of Truth: v12_engine/episode_standard.py + Turbo Split-Track Smart-Hold Alpha Renderer + FFmpeg 6.1.1 + Auto Micro-SFX & Foley Director 8 ชุด + Seamless Motion Transitions xfade + Faster-Whisper Word-Level Thai Speech Sync + True Cartography v12.3 Clarity-First แผนที่ย่อย 77 จังหวัด ระยะห่าง กทม. หมุดเลข 1→2→3 ตัวแก้ป้ายทับ ไร้กรอบขยายดาวเทียม + layout_qa ไทย 100% + Animated SVG Cutaways 30fps + Real HD Motion Video B-Roll + 2.5D Depth-Mask Title + Apex Motion Collage) พร้อมกฎเหล็ก 4 ขั้นตอนบังคับ (/plan → /teamwork → /create → /compact) และกฎเหล็กห้ามลืม 10 ข้อ Auto-Blocked ใน qa_checker.qa_pre_render() + เสียง 3.8 Flash TTS Puck v1beta temp=1 tempo=1.0 + Verbatim QC 10/10 + ส่ง MP4 เข้า Telegram + 3 กล่อง Copy ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, ส่ง /plan /teamwork /create /compact, หรือขอสร้างสารคดี/ข่าวสืบสวน'
---
# HyperFrames Studio — v12.2 + v12.3 Unified Broadcast, Cartography & Turbo Engine Standard (Single Source of Truth: `v12_engine/episode_standard.py`)

กฎเหล็กถาวรสำหรับการผลิตวิดีโอสารคดีสืบสวน/ข่าวร้อน/ประวัติศาสตร์ 9:16 (30fps) ระดับสตูดิโอ **Vox / Johnny Harris / Kurzgesagt / MagnatesMedia** เพื่อให้ **ทุกตอนตั้งแต่ EP.21 เป็นต้นไปมีมาตรฐานภาพ เสียง ซับไตเติล และกราฟิกเหมือนกัน 100% ไม่เพี้ยนข้ามตอน** พร้อมชุดเครื่องยนต์ **v12.2 Turbo + Foley + Motion/Word-Sync และ v12.3 Clarity-First Broadcast Cartography** (ไฟล์กฎฉบับเต็ม: `references/VIDEO_PRODUCTION_RULES.md` และ `/home/antigravity/shc08032545/hyperframes-studio/VIDEO_PRODUCTION_RULES.md` • GitHub: `shc08032545/hyperframes-studio`)

---

## ⚡ เครื่องยนต์ใหม่ v12.2 + v12.3 (เปิดใช้งานเป็นค่าเริ่มต้นตั้งแต่ EP.22+)
1. **Split-Track Smart-Hold Alpha Engine (`v12_engine/turbo_renderer.mjs` + `v12_engine/turbo_renderer.py` + FFmpeg 6.1.1):**
   - แยกเรนเดอร์เฉพาะเลเยอร์ HTML/CSS/SVG/GSAP พื้นโปร่งใสผ่าน `chrome-headless-shell` (`PNG optimizeForSpeed` + `/dev/shm` RAM-disk Unique-Frame Concat) พร้อม Smart-Hold ข้ามเฟรมนิ่ง (`63%` dedup, จับเฟรมเร็วขึ้น `4.76×`!)
   - ซ้อนเลเยอร์โปร่งใสลงบน `bg_master.mp4` 30fps + เกรดสี `investigative_dark` + ใส่เสียง `master.wav` + ฝังปก 9:16 (`-c:v:1 copy -disposition:v:1 attached_pic`) จบใน **1 รอบเดียว** (`0 decode errors`) ลดเวลาทั้งตอน 90 วิ จาก ~44.5 นาที → **~15–17 นาที**
2. **Auto Micro-SFX & Foley Director (`v12_engine/sfx_director.py`):**
   - คลังเสียง 48kHz Stereo 8 ชุด (`paper_flip`, `camera_shutter`, `satellite_ping`, `sub_boom`, `counter_tick`, `whip_whoosh`, `riser_tension`, `question_chime`) ดึงจังหวะอัตโนมัติจาก GSAP HTML + `epXX_timeline.json` + `transition_cues` แล้วมิกซ์แบบ broadcast-safe (`-14 LUFS`, 0 clipping) ไม่แย่งเสียงพากย์
3. **Seamless Motion Transitions (`v12_engine/motion_transitions.py`) + Word-Level Thai Speech Sync (`v12_engine/word_sync.py`):**
   - รอยต่อฉาก `bg_master.mp4` แบบ FFmpeg 6.1.1 `xfade` (`whip_left`, `whip_right`, `whip_up`, `light_leak`, `fast_zoom`) รักษาความยาวเป๊ะ + ส่งพิกัดเข้า `sfx_director` อัตโนมัติ พร้อม GSAP Match-Cut (`hfMatchCutZoom`, `hfPaperRipReveal`)
   - `faster-whisper` (INT8 CPU + FFmpeg 16kHz PCM) จับจังหวะคำพูดภาษาไทยจริง (`87.8%` acoustic lock, แก้ดีเลย์เฉลี่ย ~200ms) โดยคงตัวสะกดคำศัพท์เฉพาะภาษาไทย 100%
4. **Clarity-First Broadcast Cartography v12.3 (`v12_engine/cartography_pro.py`):**
   - แผนที่ข่าว 9:16 แบบ `editorial_clarity` แยกสีพื้นน้ำ/บกชัดเจน + ลบอักษรน้ำภาษาอังกฤษจากไทล์ + มาสก์ส่องสว่างพื้นที่เป้าหมาย (`#v12-focus-mask`)
   - มุมขวาบนมี **แผนที่ย่อยประเทศไทย 77 จังหวัด** (`ประเทศไทย` + `↑ เหนือ` + จุด `กทม.` + ภูมิภาคและระยะห่าง กทม.) เข้าใจบริบทพื้นที่ได้ใน < 1 วินาที
   - เล่าเรื่องด้วยหมุดเลข `1→2→3` + การ์ดใหญ่ `23px/17px Prompt` + เส้นทางเชฟรอนวิ่งตรงจังหวะ GSAP (`strokeDashoffset` + `.v12-route-chevron`) + ตัวแก้ป้ายชน `_layout_callout_cards` กันชนทุกจุด และ**ไร้กรอบขยายดาวเทียม 10 เท่า (`show_loupe=False` ค่าเริ่มต้น)** + แถบสัญลักษณ์/มาตราส่วนรวมด้านล่าง (`y <= 1385px`)
   - ใช้ฟอนต์ `Prompt` และ `gsap.min.js` ออฟไลน์ + ผ่าน `_audit_map_pack` (`layout_qa`: 0 อังกฤษ, 0 ป้ายทับ, 0 CSS ต้องห้าม)

---

## 🔒 กฎเหล็กห้ามลืม 10 ข้อ — มาตรฐานเดียวกันทุกตอน (Auto-Blocked ใน `qa_checker.qa_pre_render()`!)
> **⚠️ ห้ามเขียน CSS/JS ซับและ Collage ใหม่เองจากศูนย์!** ทุกสคริปต์ `build_epXX.py` ตั้งแต่ EP.21+ **ต้อง `import v12_engine.episode_standard`** เพื่อดึง `STANDARD_BASE_CSS`, `STANDARD_SUBTITLE_HTML`, `build_kinetic_subtitle_cues()`, `build_kinetic_subtitle_js()`, และ `STANDARD_RENDER_CONFIG` ไปใช้เหมือนกันทุกตอน!

1. **จบด้วยคำถามปลายเปิดอย่างเดียว:** ห้ามพูดหรือขึ้นป้าย `"คอมเมนต์มาเลยครับ"`, `"พิมพ์ใต้คลิป"`, `"กดไลก์กดติดตาม"` เด็ดขาด (บล็อกทั้งใน `retention_physics.py` และ `qa_checker.py`)
2. **ซับไตเติลไร้กล่อง 100% + ขอบดำหนา + ไฮไลต์วิ่งทีละคำ (`.sub-tok`):** ห้ามใส่ `background` หรือ `border` รอบซับเด็ดขาด! ใช้ตัวอักษรลอย `56px Prompt ExtraBold` ขอบดำหนา `-webkit-text-stroke: 11px` + `paint-order: stroke fill` + ไฮไลต์สว่างทีละคำ (`.sub-tok.on` + คำสำคัญสีทอง `.sub-tok.acc`) จาก `episode_standard.py`
3. **ล็อกตำแหน่งซับ `bottom: 355px` คงที่ 100% ทุกเฟรม (ZERO JUMP):** ห้ามเขียน JS `.style.bottom`/`.style.top` เลื่อนซับลงล่าง ทุกแผนที่ GeoJSON และ SVG ผ่าตัดต้องจบสูงกว่า `y <= 1400px`
4. **ห้ามมี Top HUD Bar ลอยด้านบน + อ้างอิงชื่อสำนักข่าวบน `.dossier` และ `.src-credit` ทุกจุด:** บล็อก `#scene-credit-pill` / `#top-hud` ด้านบนจอ — แสดงชื่อสำนักข่าว+วันที่บนหัวแฟ้ม `.dossier` และติด `.src-credit` ตรงมุม `.polaroid`/แผนที่/SVG (`y <= 1385px`)
5. **100% ภาษาไทยบนหน้าจอ (`stray_english: []`):** ห้ามหลุดคำอังกฤษหรืออักษรย่อบนจอ/HUD (`SATELLITE INTEL`, `CORRIDOR DISTANCE`, `vs`, `EEC`, `E-Waste`) — ใช้ไทยล้วน 100%
6. **ห้ามใช้ CSS ต้องห้าม:** ห้ามมี `backdrop-filter:`, `transition:` (แม้แต่ `transition: none;`), หรือ `z-index` ติดลบ
7. **ป้ายแผนที่หันเข้ากลางจอห่างขอบ `>= 88px` + แบ่งซับสมดุล `3–6` คำ/จอ:** ห้ามข้อความแผนที่ตกขอบตอนกล้อง 3D ซูม และห้ามตัดซับทิ้งเศษ 1 คำสั้นโดดๆ (`<= 5` ตัวอักษร)
8. **ตัดภาพไวตามคำพูด (`1.8–3.8 วิ/ช็อต`, ห้ามแช่เกิน `4.0 วิ`) + ไร้ภาพซ้ำข้ามตอน (`PHash v2.0 == 0`):** คลิปพื้นหลัง `bg_master.mp4` ต้องตัดเปลี่ยนจังหวะ `26–38` ช็อตตลอดเรื่อง (3D Parallax + Real HD B-Roll + ภาพข่าวสด Ken Burns + `motion_transitions.py` `xfade`) + มีครบทั้งแผนที่ 77 จังหวัด, ผ่าตัด SVG 30fps, 2.5D Depth-Mask, และกราฟ/ตัวเลขวิ่ง
9. **บังคับผ่าน `qa_checker.qa_pre_render()` (`ok: true`, `issues: []`) + รวมพื้นหลังเป็น 1 แทร็ก `bg_master.mp4` (`<= 2 <video>`):** เรนเดอร์ด้วย **`v12_engine/turbo_renderer.py`** (Split-Track Smart-Hold Alpha + เกรดสี `investigative_dark` + เสียง + ฝังปก A `attached_pic=1` ในรอบเดียว, `< 45 MB`)
10. **เสียงและส่งมอบมาตรฐานเดียวทุกตอน:** `3.8 Flash TTS Puck` (`v1beta`, `temp=1`, `tempo=1.0`, NO rubberband) • `word_sync.py` (Whisper Word Alignment) • `sfx_director.py` (Auto Micro-SFX 8 ชุด) • `-14 LUFS` • Beat Drop `0.34 วิ` • Verbatim Audio QC ≥ `9/10` ทั้ง Raw / Master / Final MP4 • ปก A/B ฟอนต์ `Prompt-ExtraBold` อยู่ในกรอบ `3:4 Safe Zone` • ส่ง MP4 เข้าแชท Telegram + Drive + **3 กล่อง Copy (Title สั้น + แคปชัน + 5 Hashtags)**!

---

## 🧭 โครงสร้าง 4 ขั้นตอนบังคับ (`/plan` → `/teamwork` → `/create` → `/compact`)

### 1️⃣ `/plan` — วางแผน & ตรวจข้อเท็จจริงชั้นต้น
- ตรวจ `EPISODE_TRACKER.md` ห้ามซ้ำตอนเก่า • อ่านข่าวจริงชั้นต้นอย่างน้อย 2–3 แหล่ง • ล็อก **3 Killer Numbers** • โครงสร้าง **90–105 วิ (ไม่เกิน 118s)** • ผ่าน `retention_physics.score_hook_ab()` + `simulate_retention_curve()` (`has_open_question_ending == True`, `has_banned_outro_cta == False`)

### 2️⃣ `/teamwork` — 2 Subagents ทำงานคู่ขนาน (`workspace: "inherit"`)
- **🎙️ Agent #1 (Audio & Script):** 18–19 บรรทัดไทยล้วน • จบคำถามปลายเปิดอย่างเดียว • `3.8 Flash TTS Puck` (`tempo=1.0`) • รัน **`v12_engine/word_sync.py`** ล็อกซับตรงจังหวะคำพูดจริง (`100%` spelling preserved) • `-14 LUFS` + Beat Drop `0.34 วิ` • Verbatim Audio QC ≥ `9/10` (Raw + Master)
- **🗺️ Agent #2 (Cartography, Cutaway & B-Roll):** แผนที่ GeoJSON 77 จังหวัด `cartography_pro.py` v12.3 (`editorial_clarity` + แผนที่ย่อย + หมุดเลข 1→2→3 **ไร้กรอบขยายดาวเทียม 10 เท่า (`show_loupe=False`)**, ผ่าน `layout_qa` ไทย 100%, 0 ป้ายทับ, `y <= 1385px`) • ผ่าตัด SVG 30fps (`y <= 1380px`, ไทย 100%) • Real HD Video B-Roll 4+ คลิป (ตรวจ Contact Strip ด้วยตาจริง 0 ป้ายอังกฤษ) + ภาพข่าวสด 20+ ภาพ (`PHash v2.0 == 0` ซ้ำ)
- **🎬 Lead Producer (Main Agent):** รวม `bg_master.mp4` ผ่าน **`v12_engine/motion_transitions.py`** (`26–38` ช็อต, `<= 4.0s`/ช็อต + Whip-Pan / Light-Leak / Fast-Zoom) → ประกอบ `index.html` จาก **`v12_engine/episode_standard.py`** → มิกซ์ Micro-SFX อัตโนมัติผ่าน **`v12_engine/sfx_director.py`** ลง `master_sfx.wav`

### 3️⃣ `/create` — ผ่าน 10 กฎ QA Gate → ตรวจตาจริง → Turbo Render → ส่งมอบครบชุด
- รัน **`qa_checker.qa_pre_render()`** ต้องผ่าน **`ok: true`, `issues: []`, `warnings: []`, `lint_errors: 0`** ครบทั้ง 10 ข้อ!
- ถ่าย **Contact Sheet 6–8 เฟรม** ตรวจด้วย `view_file`
- เรนเดอร์ด้วย **`v12_engine/turbo_renderer.py`** (Split-Track Smart-Hold Alpha + `investigative_dark` + `master_sfx.wav` + ฝังปก A `attached_pic=1`, `< 45 MB`)
- ผ่าน **`qa_checker.qa_post_render()`** (`decode_errors: 0`, `attached_pic: true`) + **Final MP4 Verbatim Audio QC ≥ `9/10`** + แตกภาพ 6 เฟรมตรวจด้วย `view_file`
- อัปโหลด Drive + URL Artifacts + **ส่ง MP4 เข้า Telegram (`--video`)** + **3 กล่อง Copy**

### 4️⃣ `/compact` — ปิดจ็อบ & อัปเดตฐานข้อมูล
- อัปเดต **PHash Registry v2.0** (`fresh_footage_engine.rebuild_registry_v2()`) + `EPISODE_TRACKER.md` + Push GitHub `shc08032545/hyperframes-studio`
- เปิด **Telegram Direct Relay** รอคำสั่งถัดไป (2 รอบ × 10 นาที หยุดอัตโนมัติเมื่อครบ 20 นาที)