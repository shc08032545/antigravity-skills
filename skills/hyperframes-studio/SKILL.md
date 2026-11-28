---
name: hyperframes-studio
description: 'สร้างวิดีโอสารคดีสืบสวน/เล่าเรื่อง v8.3 Adaptive Storytelling (เลือกสูตรเล่าเรื่องให้เข้ากับหัวข้ออัตโนมัติ: Mystery Thriller / Bar-Talk / Fast-Hook 60 วิ • Show-Don''t-Tell ตัดรายละเอียดรก เหลือ 2–3 ตัวเลขจำติดหัว • ตอนจบคำถามปลายเปิดคมๆ ชวนคิดและชวนคอมเมนต์เหมือนเดิม) + Hybrid 3 แกน (Real+Callout 35–40% + Paper Cutout Collage Motion ขอบกระดาษฉีก/เทป/2.5D 30–35% + Vox Data/Map/Diagram 30%, 9:16 หรือ 16:9, กระชับ 1:00–1:35 นาที ไม่เกิน 2 นาที, 30fps, Zero-Repeat) + ล็อกเสียงหลักประจำช่อง Google AI Studio Gemini 3.8 Flash TTS (gemini-3.8-flash-tts • เสียง Puck 1-Pass • คำอ่านเลขไทย 100% • ล็อก Pitch F0 ~106Hz & drift ≤ ±14Hz) + ซับ Karaoke TikTok Safe Zone (bottom: 410px) + ปก 9:16 คลีนๆ พร้อมส่ง Telegram/Google Drive ใช้เมื่อผู้ใช้เลือกเมนู HyperFrames Studio, พิมพ์ /hyperframes, หรือขอสร้างสารคดีเล่าเรื่อง'
---
# HyperFrames Studio — Adaptive Storytelling + Hybrid 3-Pillar Documentary Producer (v8.3 Standard)

เวิร์กโฟลว์มาตรฐานระดับช่อง **Vox / Johnny Harris / Fern / MagnatesMedia / YouTuber เล่าเรื่องล้านวิว** สำหรับสร้างวิดีโอสารคดีสืบสวนและเรื่องที่คนไม่เคยรู้ 9:16 / 16:9 **ความยาวกระชับ 1:00–1:35 นาที (`60–95 วินาที`, ห้ามเกิน `118 วินาที`)** ด้วย `heygen-com/hyperframes` (ผสาน **GSAP / SVG / Lottie / Remotion / Motion Canvas / Manim** ได้ตามความเหมาะสม) + เสียงพากย์ไทย 1-Pass **ล็อกเสียงหลักประจำช่อง: Google AI Studio TTS (`gemini-3.8-flash-tts`, เสียง `Puck` — ล็อก Pitch F0 `~106 Hz`, `drift ≤ ±14 Hz`)** โดยใช้ **Adaptive Storytelling Engine** ที่เลือกโครงสร้างเล่าเรื่องให้เข้ากับแต่ละหัวข้ออัตโนมัติ + **ตอนจบคำถามปลายเปิดคมๆ ชวนคิดและชวนคอมเมนต์** คู่กับ **Hybrid 3 แกน (Real Footage 35–40% + Paper Cutout Collage Motion 30–35% + Data/Map/Diagram Motion Graphics 30%)**

## สภาพแวดล้อมบน VM
- **Workspace:** `/home/antigravity/shc08032545/hyperframes-studio`
- **Video Toolkit เสริม:** `/home/antigravity/video-toolkit` (ติดตั้งครบ `remotion v4`, `@motion-canvas/core`, `@revideo`, `manim v0.22`, `lottie-web`, `@rive-app/canvas`, `shadcn`, `moviepy`, `auto-editor`, `ffmpeg`)
- **HyperFrames CLI:** global `hyperframes` (`v0.9.92`)
- **FFmpeg & FFprobe:** `/home/antigravity/.local/bin/ffmpeg` และ `ffprobe` (ตั้ง `PATH="$HOME/.local/bin:$PATH"` ก่อนรัน `hyperframes render`)
- **API Keys (ห้าม print/echo เด็ดขาด!):** `GOOGLE_API_KEY` ใน `/home/antigravity/TradingAgents/.env` (ใช้สำหรับ **Google AI Studio `gemini-3.8-flash-tts` เสียง `Puck`** โมเดลเสียงหลักประจำช่อง และ Gemini 2.5 Flash alignment) และ `ELEVENLABS_API_KEY` / `ELEVENLABS_VOICE_ID=onwK4e9ZLuTAKqWW03F9` (**`Daniel`**) ใน `/home/antigravity/.env` (ใช้เฉพาะเมื่อผู้ใช้สั่งเปลี่ยนเสียง)
- **Google Drive Output Folder:** `hyperframes-studio` (`ID: 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`) — ใช้อัปโหลดผ่าน `gdrive mutate upload <file> --parent 1d9Vucj7nlQ0Dygxd8pAWHqkcgRCPSEBz`

---

## กฎเหล็กโปรดักชัน v8.3 (บังคับทำทุกตอน!)

### 1. Adaptive Storytelling Engine + ตอนจบคำถามปลายเปิดชวนคอมเมนต์

**กฎเหล็ก Anti-Boring (ห้ามละเมิดทุกตอน!):**
1. **Max 3 Killer Numbers Rule:** ห้ามอัดตัวเลข ชื่อหน่วยงาน หรือรายชื่อจังหวัดยิบย่อยแบบอ่านแถลงข่าว! คัดเฉพาะ **2–3 ตัวเลขที่ช็อกและจำติดหัวที่สุด** แล้ว **แปลงเป็น Visual Analogy ที่เห็นภาพในชีวิตจริงทันที** (เช่น แทนที่จะท่อง *"10,000 ตัน"* เฉยๆ → *"หนักเท่าช้างโตเต็มวัย 2,000 ตัว!"*)
2. **No PSA / No Lecture Rule:** ห้ามสอน *"ข้อ 1... ข้อ 2... ข้อ 3..."* ยาวๆ แบบสปอตกรมประชาสัมพันธ์! เน้นเล่าเรื่องให้สนุก ลุ้น และติดหนึบ (หากมีเกร็ดป้องกันที่เจ๋งจริง ใส่ได้ไม่เกิน 1 ประโยคคมๆ ที่คนส่วนใหญ่ไม่รู้)
3. **Show, Don't Tell (ลดบทพากย์ลง ~30–40%):** ความยาวบทพากย์เป้าหมาย **`~850–1,200 ตัวอักษรไทย`** เพื่อคุมเวลาสุดท้ายให้อยู่ที่ **`1:00–1:35 นาที` (`60–95 วินาที`)** ให้มีจังหวะหายใจ ปล่อยให้ภาพตัดแปะ ปากกาไฮไลต์ ตราปั๊ม และ SFX เล่าเรื่องแทนการพูดติดกันเป็นปืนกล!
4. **เลือกสูตรเล่าเรื่องให้เข้ากับหัวข้ออัตโนมัติ (ระบุใน Plan ทุกครั้งว่าเลือกสูตรไหนเพราะอะไร):**
   - **สูตร Mystery Thriller (ปอกเปลือกทีละชั้น — สไตล์ Fern / MagnatesMedia):** เหมาะกับข่าวสืบสวน คดี ทุนสีเทา สิ่งแวดล้อม — เปิด Cold Open กลางเรื่องใน 2 วิ → ปมสงสัยทีละชั้น → เว้นเงียบ `0.34s` Beat Drop ฟาดจุดหักมุม!
   - **สูตร Bar-Talk (เพื่อนฉลาดเมาท์เรื่องเจ๋ง — เข้ากับเสียง `Puck` สุดๆ!):** เหมาะกับเรื่องที่คนไม่เคยรู้ วิทยาศาสตร์ ประวัติศาสตร์ แบรนด์/ธุรกิจ — ภาษาพูดลื่นไหล 100% + Visual Analogy เห็นภาพ + Plot Twist หักมุมสนุกๆ
   - **สูตร Fast-Hook 60 วิ:** เหมาะกับข่าวไวรัลสั้น/ข้อเท็จจริงช็อกเร็ว — กระชับฉับไว 60 วินาที จังหวะตัดคมทุก 3–4 วินาที
5. **💬 ตอนจบคำถามปลายเปิดชวนคิด & ชวนคอมเมนต์ (บังคับใช้ทุกตอนตามเดิม!):**
   - ปิดท้ายทุกตอนด้วย **คำถามปลายเปิดที่คม ชวนถกเถียง และผูกตรงกับปมของเรื่องนั้นๆ** (เพื่อเปิดพื้นที่ให้คนดูแสดงความคิดเห็นและปั่น Engagement/Comments บน TikTok, Reels และ YouTube Shorts)
   - ใช้ภาษาพูดธรรมชาติ เข้ากับเสียง `Puck` เช่น *"แล้วคุณล่ะครับ คิดว่าเรื่องนี้ควรแก้ยังไงดี คอมเมนต์มาคุยกันได้นะครับ"* หรือคำถามสองขั้วที่ชวนเลือกข้าง/แลกเปลี่ยนมุมมองตามเนื้อหาตอนนั้นๆ

**กฎภาษาเล่าเรื่อง (Humanized Thai Narrative):**
- ภาษาพูดไทยธรรมชาติ คม กระชับ ห้ามเกริ่น *"สวัสดีครับวันนี้เราจะมาพูดถึง..."* ห้ามใช้แพทเทิร์น AI เช่น *"ไม่ใช่แค่ X แต่คือ Y"* ซ้ำๆ
- **1 ช็อต = 1 ไอเดีย/1 จังหวะอารมณ์:** ภาพตัดแปะ กราฟ และฟุตเทจต้องทำหน้าที่ *ขยายความและเล่าเรื่อง* ไม่ใช่แค่แปะภาพพื้นหลัง

### 2. Strict Single-Voice Lock (LOCKED DEFAULT: `gemini-3.8-flash-tts` • `Puck` • Pitch `106 Hz` • Drift `≤ ±14 Hz`) + Spoken-Thai Numbers Rule + Max 2 Minutes Cap (`≤ 118 วินาที`)
- **🔒 ล็อกโมเดลและเสียงหลักประจำช่อง (Permanent Default Model & Voice):** **Google AI Studio TTS โมเดล `gemini-3.8-flash-tts` (1 Single-Pass API Call เดียว) เสียง `Puck`** (ชายยูทูบเบอร์กระฉับกระเฉง ชัด สไตล์ EP.01) + จับเวลาทุกประโยคด้วย `gemini-2.5-flash` audio alignment — **ห้ามเปลี่ยนโมเดลหรือเสียงโดยไม่รับคำสั่ง ห้ามแบ่งยิงหลายรีเควสต์ และห้ามผสมข้ามโมเดลในตอนเดียวกันเด็ดขาด!**
  - **หมายเหตุสำคัญของ `gemini-3.8-flash-tts`:** คืนข้อมูลเสียงเป็น `audio/wav` (ขึ้นต้นด้วย header `RIFF`) — ให้ตรวจ `if raw[:4] == b"RIFF": raw_wav.write_bytes(raw)` (ห้ามเอาไปหุ้ม header WAV ซ้ำ เพื่อไม่ให้เกิดเสียงคลิกต้นคลิป!)
  - *(ตัวเลือกสำรองอัตโนมัติเฉพาะกรณี `gemini-3.8-flash-tts` ติด 429 เท่านั้น: `gemini-3.8-flash-lite-tts`)*
- **บังคับแปลงตัวเลขทุกตัวในบทส่งเข้า TTS เป็นคำอ่านภาษาไทย 100%** (ห้ามมีเลข `0–9`, เครื่องหมาย `%`, คอมมา, หรือคำอังกฤษในข้อความที่ส่งเข้า TTS เด็ดขาด! เช่น `2569` → `สองพันห้าร้อยหกสิบเก้า`, `85%` → `แปดสิบห้าเปอร์เซ็นต์`, `382` → `สามร้อยแปดสิบสอง`, `สสส.` → `สอ สอ สอ`) — **ในขณะที่ซับ Karaoke และกราฟิกบนหน้าจอยังคงแสดงตัวเลขอารบิก (`0–9`) ชัดเจน!**
- **🔒 Mandatory Voice Pitch & Drift Lock (`106 Hz` / `±14 Hz` — บังคับตรวจก่อนเรนเดอร์ทุกตอน!):**
  - วัดค่า `F0` pitch เฉลี่ยทุกช่วง 15 วินาที
  - **Drift Lock:** ค่า `max_drift_hz` ต้อง **`≤ 14.0 Hz`** เสมอ (หากเพี้ยนเกิน `±14 Hz` ให้ทิ้งและเจนใหม่ทั้งคลิปทันที!)
  - **Pitch Lock (`106 Hz`):** หากค่ากลาง `F0` ของไฟล์ดิบอยู่ในเกณฑ์เสียงชายปกติ (`94–118 Hz`, `drift ≤ 14.0 Hz`) แต่ไม่ได้อยู่ที่ `105–107 Hz` ให้จูนล็อกค่ากลางเข้าหา **`106.0 Hz`** อย่างเนียนตาด้วย FFmpeg `rubberband=pitch=<106.0/median>:formant=preserved` แล้ววัด `F0` ซ้ำยืนยันว่าได้ **`median 105–107 Hz` (เป้า `106 Hz`) และ `drift ≤ ±14.0 Hz`** ทุกตอน เพื่อให้เสียงประจำช่องเอกลักษณ์เดียวกัน 100%!
- ปรับความเร็วเสียงกระชับสไตล์ยูทูบเบอร์ (`1.12x–1.24x`) และล็อกความยาวรวมสุดท้ายเป้าหมาย **`60–95 วินาที`** (ห้ามเกิน `118.0 วินาที` เด็ดขาด!)

### 3. Hybrid 3-Pillar Visual Architecture (14–20 ช็อต • Zero-Repeat)
สลับจังหวะภาพทั้ง 3 แกนตลอดคลิป (ช็อตละ `~3.5–5.5 วิ`, ห้ามวางภาพแกนเดิมติดกันเกิน 2 ช็อต!):
- **แกนที่ 1 — Real Footage & Real Photos + Motion Callout Overlays (`35–40%` ≈ 5–8 ช็อต):**
  - ฟุตเทจวิดีโอจริง 4–7 คลิป (`<video>` จาก Mixkit / Wikimedia / Internet Archive) + ภาพถ่ายจริง/ภาพดาวเทียม 1–3 ภาพ (`2.5D Ken Burns`)
  - **บังคับใส่ Motion Overlay ซ้อนอย่างน้อย 60% ของช็อตแกน 1:** เส้นชี้ Animated Callout, วงกลมโฟกัส, Kinetic Keyword, หรือ Red/Yellow Highlighter
- **แกนที่ 2 — Paper Cutout Collage Motion (`30–35%` ≈ 5–7 ช็อต — บังคับมีทุกตอน!):**
  - **สไตล์ภาพตัดแปะ YouTuber สืบสวนเต็มรูปแบบ:** ไดคัทวัตถุ/บุคคล/สินค้า/หลักฐานเป็น PNG พื้นโปร่งใส (สร้างจากภาพจริงหรือ `generate_image` แล้วไดคัทพื้นหลังคลีนด้วย Python/alpha) ใส่ **ขอบกระดาษฉีกสีขาว (`white torn-paper outline`) + เงาลอย (`drop-shadow`) + ชิ้นเทปกาว/หมุดปัก + วางซ้อนหลายเลเยอร์บนพื้นกระดาษคราฟต์/กระดาษกริดดาร์กมู้ด**
  - **การเคลื่อนไหวสไตล์ Cutout Motion:** เด้งเข้าแบบป๊อปอัปกระดาษ (`back.out` / `steps` stop-motion jitter / 2.5D parallax wobble / สลับเฟรมเอียง ±3°), ใช้ **Newspaper/Document Cutout + ปากกาไฮไลต์ขีดเน้น**, และ **Mascot / Object Sticker Cutout** เล่าเรื่องประกอบจังหวะคำพูดได้
- **แกนที่ 3 — Dedicated Data, Map & Mechanism Motion Graphics (`30%` ≈ 4–6 ช็อต):**
  - กระจายใช้ครบอย่างน้อย **3–4 รูปแบบ** ในทุกตอน:
    1. **Animated Map & Route:** เส้นทางวิ่ง (`stroke-dashoffset`), หมุดปัก, คลื่นเรดาร์
    2. **Live Counter & Proportional Charts:** ตัวเลขวิ่ง `0 → N`, กราฟแท่งเปรียบเทียบ, กราฟวงแหวนเปอร์เซ็นต์
    3. **Visual Analogy / Scale Comparison:** เทียบสเกลให้เห็นภาพจริง (เช่น 10,000 ตัน = ช้าง 2,000 ตัว)
    4. **Mechanism / Flow Diagram:** ไดอะแกรมกลไกสั้นกระชับ 3–4 ขั้น
    5. **Beat Drop Impact Kinetic Typo:** ตัวเลข/คำสำคัญยักษ์กระแทกจอหลัง `0.34s` Beat Drop Silence
- **Zero-Repeat & Visual QA:** ห้ามวนใช้ `<video>` หรือภาพซ้ำในตอนเดียวกัน ห้ามรีไซเคิลภาพจากตอนก่อนหน้า และต้องตรวจทุกภาพ/คลิปผ่าน Contact Sheet ด้วย `view_file` ก่อนเรนเดอร์เสมอ

### 4. ภาษาไทยล้วน 100% + ตัวเลขอารบิก (`0–9`) + ซับลอย Karaoke TikTok Safe Zone (`bottom: 410px`)
- เสียงพากย์ ซับ และข้อความกราฟิกบนหน้าจอเป็น **ภาษาไทยล้วน 100%** ห้ามมีคำ/ตัวย่ออังกฤษ (เช่น ห้ามใช้ `vs` ให้ใช้ `เทียบกับ`)
- ตัวเลขบนหน้าจอใช้ **ตัวเลขอารบิก (`0–9`) เสมอ** (บทส่ง TTS ใช้คำอ่านไทย 100%)
- **กฎตำแหน่งซับลอย TikTok / Reels / Shorts Safe Zone (บังคับทุกตอน 9:16!):**
  - วาง `#karaoke-wrap` ไว้ที่ **`bottom: 400px–430px`** (ค่ามาตรฐาน **`bottom: 410px`** บนจอ `1080×1920`, `z-index: 72`) เพื่อให้ลอยพ้นโซนชื่อบัญชี แคปชั่น แฮชแท็ก และแถบเสียงด้านล่างของ TikTok/Reels/Shorts 100% — **ห้ามวางต่ำกว่า `bottom: 380px` เด็ดขาด!**
  - ซับลอยไร้กล่อง Active Word-Sweep Karaoke **1 บรรทัดสั้น 4–7 คำ** เว้นวรรคระหว่างคำชัดเจน ห้ามตัดกลางคำไทย ห้ามล้นขอบจอ และจัดวางการ์ด/กราฟิกทั้งหมดให้อยู่เหนือระดับ `y <= 1360px` (`bottom >= 560px`) เพื่อไม่ให้ชนกับซับ

### 5. Clean Cinema Canvas + HyperFrames StaticGuard 0 Errors
- ห้ามมี Progress bar หรือแถบ Chapter ค้างด้านบน (แสดงพาดหัว Hook เฉพาะ `0–3.2s` แล้วหายไป)
- ห้ามใส่ `backdrop-filter: blur(...)` และห้ามใส่ CSS `transition:` (ใช้ GSAP timeline 100% + `isolation: isolate` เมื่อใช้ไฮไลต์ซ้อนหลังข้อความ)
- วาง `<video>` และ `<audio>` ทั้งหมดเป็น **ลูกโดยตรงของ `#root`**, แปลงวิดีโอเป็น H.264 30fps `720×1280` `-g 15 -an -movflags +faststart`, ใช้ **`preload="auto"`** (ห้าม `preload="none"`!), ตรวจ `hyperframes lint` ให้ได้ **`0 error(s)`**
- ห้ามสร้าง symlink ภายในโฟลเดอร์โปรเจกต์ (เรนเดอร์ Cover ใน `/tmp/...` เสมอ)

### 6. เรนเดอร์ 30fps เสถียร (`-w 1 --low-memory-mode`) + Lossless Concat (`decode_errors: 0`) + ปก 9:16 คลีนๆ + ส่งมอบ
- พรีวิว **Contact Sheet 12 ฉาก** ด้วย `hyperframes snapshot` และตรวจด้วย `view_file` ก่อนเรนเดอร์ 30fps เสมอ
- เรนเดอร์ `-f 30 -w 1 -q standard --low-memory-mode --experimental-fast-capture=false` แบ่งช่วงละ **`~20 วินาที`** ผ่าน `render_chunk_safe.py` (watchdog 60s) → ต่อวิดีโอด้วย **FFmpeg Lossless Concat Demuxer (`-f concat -safe 0 -c:v copy`) + เสียงมาสเตอร์ต่อเนื่อง (`-c:a copy`)** (Pass 1) → ฝังปก 9:16 คลีนๆ ด้วย Pass 2 แยกต่างหาก (`attached_pic=1`, ห้ามใส่ `-shortest`!)
- **Mandatory Post-Render Decode QA:** รัน `ffmpeg -v error -i <final.mp4> -f null -` ต้องได้ **`decode_errors: 0`**, ความยาว `≤ 118.0s`, `attached_pic=1`, ขนาด `< 45 MB`
- สร้าง **Cover Thumbnail 9:16 (`1080×1920`) แบบคลีน** (พาดหัวไทยใหญ่ชัด 2–3 บรรทัด + ภาพหลักเดี่ยวเต็มจอ **ห้ามใส่กล่องสถิติรกตา**)
- ส่งทั้ง **คลิป + รูปปก + กล่อง Copy รวม Title + 5 Hashtags ในกล่องเดียว** เข้า Telegram (`< 50 MB`, ใส่ `< /dev/null` ตอนส่ง media ด้วย `send-reply.js`) และอัปโหลดขึ้น Google Drive (`hyperframes-studio`)