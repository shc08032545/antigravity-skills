---
name: hyperframes-affiliate
description: ระบบผลิตคลิปขาย Affiliate 30 วินาที (9:16, 30fps MP4 จริงพร้อมลงขายทันที) แยกขาดจากระบบสารคดีหลัก ใช้ตัวละครประจำช่อง 1 คนที่ผู้ใช้กำหนดเอง (CHAR-HOST-01 ใน characters/host_01/char_sheet_16x9.jpg) แนบคู่รูปสินค้าจริงเพื่อเจนฉากไลฟ์สไตล์สมจริง + ไดคัตสินค้าจริง + แผนภาพ SVG ชี้จุดเด่น/แว่นขยาย X-Ray + ซับไร้กล่องขอบดำวิ่งทีละคำ (bottom 355px) + เสียง 3.8 Flash TTS Puck (-14 LUFS, Verbatim QC >= 9/10) + ฝังปก Safe Zone 3:4 + ส่ง MP4 ขึ้นแชท Telegram และ Google Drive พร้อม 3 กล่อง Copy ใช้เมื่อผู้ใช้สั่งทำคลิป Affiliate 30 วิ ด้วย HyperFrames, ส่งรูปสินค้าพร้อมขอเรนเดอร์ MP4, หรือขอปรับ/เพิ่มตัวละครประจำช่อง Affiliate
---
# HyperFrames Affiliate Studio v1.0 (Dedicated 30s Commercial Engine)

ระบบนี้ทำงานในโปรเจกต์แยก **`/home/antigravity/shc08032545/hyperframes-affiliate`** (`shc08032545/hyperframes-affiliate`) แยกขาดจาก `hyperframes-studio` (ระบบสารคดี) 100% เพื่อไม่ให้กฎสารคดีชนกับกฎคลิปขายสินค้า

## 1. ตัวละครประจำช่อง (Character Reference Lock)
- อ่านค่าจาก `/home/antigravity/shc08032545/hyperframes-affiliate/characters/character_registry.json`
- ตัวละครหลักค่าเริ่มต้น: **`CHAR-HOST-01`** (ตัวละครหนุ่มไทยวัยรุ่นคลีนสตรีทมินิมอลที่ล็อกจากภาพต้นแบบของผู้ใช้ 100% — ชุดเสื้อยืดขาวคลีน กางเกงดำ รองเท้าผ้าใบขาว นาฬิกาเงิน, 7 พาเนลครบ Front/3/4/Side/Back + 3 สีหน้ารีวิวสินค้า)
- ไฟล์ Reference Sheet: `/home/antigravity/shc08032545/hyperframes-affiliate/characters/host_01/char_sheet_16x9.jpg`

## 2. ขั้นตอนผลิตอัตโนมัติ (Character + Product Reference → 30s MP4)
เมื่อผู้ใช้ส่งรูปสินค้าจริง + ชื่อ/จุดเด่นสินค้า:
1. **Product Integrity & Claim Safety:** ใช้เฉพาะข้อมูลที่ผู้ใช้ให้หรือเห็นชัดจากรูปจริง ห้ามแต่งราคา/ส่วนลด/รีวิว/สรรพคุณเกินจริง
2. **Generate Character × Real Product Scenes (4–5 ฉาก 9:16):**
   - เรียก `generate_image(AspectRatio="9:16", ImagePaths=["/home/antigravity/shc08032545/hyperframes-affiliate/characters/host_01/char_sheet_16x9.jpg", real_product_photo])` สร้างฉากตัวละคร `CHAR-HOST-01` สวมใส่/ถือ/สาธิตสินค้าจริง (Hook / Lifestyle / Close-up Detail / Hero CTA) โดยล็อกหน้าตัวละคร + รูปทรงสีฉลากสินค้าตรงปก 100%
   - ตรวจตาเปล่าทุกภาพด้วย `view_file` ก่อนนำไปใช้
3. **Real Product Cutouts + Macro Loupes:** ไดคัตสินค้าจริงเป็น PNG โปร่งใส + ครอปจุดเด่นสำหรับแว่นขยาย X-Ray SVG
4. **Motion Background (`bg_master.mp4`):** ทำ Ken Burns / 3D Parallax จากฉากตัวละครคู่สินค้า + ฉากสตูดิโอ ตัดภาพไวทุก 2.5–3.8 วิ รวมเป็น 1 แทร็ก `1080×1920 30fps -g 15`
5. **Voiceover & Mastering (28–30s):**
   - เขียนบทพูดไทยธรรมชาติ 320–370 ตัวอักษร (เวลาพูดจริง 25–28.2 วิ ไม่เร่ง TTS)
   - เจนเสียงด้วย `gemini-3.8-flash-tts` (`v1beta`, `Puck`, `temperature=1`, `tempo=1.0`) + จัดซับวลีไทยธรรมชาติไม่ตัดกลางคำ + มิกซ์ BGM (`assets/bgm/bgm_bartalk.wav` หรือ `bgm_reveal.wav`) + SFX ที่ `-14 LUFS`
   - ตรวจ **Verbatim Audio QC >= 9/10** (`prompt_leak_detected: false`)
6. **Build HTML from Single Source of Truth:**
   - บังคับ `import engine.affiliate_standard` (ซับไร้กล่อง `Prompt-ExtraBold` `56px` ขอบดำ `11px` วิ่งทีละคำ `.sub-tok` ล็อก `bottom: 355px`, ไร้ Top HUD, ไร้ `backdrop-filter`/`transition`, DOM culling `display: none` ต่อฉาก)
   - โครงสร้าง 3 ช่วง: `0–3.5s` Hook (ตัวละคร + ป้ายโปร/จุดเด่น) → `3.5–22s` ฉากตัวละครใช้จริง + แผนภาพ SVG ชี้จุดเด่น/แว่นขยาย/สเปก → `22–30s` Hero Recap + ปุ่ม CTA ตะกร้า (`y <= 1385px`)
7. **Dedicated QA + Zero-Timeout 3-Chunk Render + Cover 9:16:**
   - รัน `python3 engine/affiliate_qa.py <campaign_dir>` ต้องได้ `ok: true` + แคป snapshot ตรวจตาเปล่า
   - รัน `python3 engine/render_chunks.py <campaign_dir> --chunk 1/2/3` แล้ว `--finalize` (ฝังปก `Prompt-ExtraBold` ผ่าน 3:4 Safe Zone `y=240..1680` โดยไม่ใส่ `-shortest` คู่กับ `attached_pic`)
   - รัน `python3 engine/affiliate_qa.py <final_mp4>` ตรวจ `decode_errors: 0`, `attached_pic: true`, Verbatim Audio QC >= 9/10 และแคปเฟรมจาก MP4 จริงตรวจตาเปล่า
8. **ส่งมอบครบชุด:**
   - อัปโหลด MP4 + ปกขึ้น Google Drive โฟลเดอร์ `1DaX-ltIh5DHTt-qGrK3rRZxmdz-M5nXW` (`gdrive mutate upload`)
   - ส่งไฟล์ MP4 (`--video`) + ปก (`--photo`) เข้า Telegram โดยตรง + **3 กล่อง Copy** (Title / Caption / 5 Hashtags)