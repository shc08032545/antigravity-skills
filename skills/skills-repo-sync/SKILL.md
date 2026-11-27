---
name: skills-repo-sync
description: Always sync and push every custom skill creation, update, or deletion (save_skill, update_skill, delete_skill) to the private GitHub repository shc08032545/antigravity-skills so all chats, bots, and machines stay 100% synchronized.
---
# Skills GitHub Repo Sync (`shc08032545/antigravity-skills`)

กฎถาวรของผู้ใช้: **ทุกครั้งที่มีการสร้าง แก้ไข อัปเดต หรือลบ Custom Skill ใดๆ (`save_skill`, `update_skill`, `delete_skill`) ต้องซิงก์และ Push ขึ้น Private GitHub Repo `shc08032545/antigravity-skills` ทุกครั้งทันที!**

## ขั้นตอนมาตรฐานหลังแก้/เพิ่ม/ลบ Skill
1. ตรวจสอบว่ามีโฟลเดอร์ `/home/antigravity/shc08032545/antigravity-skills` หรือยัง (ถ้ายังไม่มีใน VM ของแชทใหม่ ให้รัน `git clone https://github.com/shc08032545/antigravity-skills.git /home/antigravity/shc08032545/antigravity-skills`)
2. รันสคริปต์ซิงก์อัตโนมัติใน Repo:
   ```bash
   /home/antigravity/shc08032545/antigravity-skills/sync-skills.sh "chore(skills): <สรุปสกิลที่อัปเดต>"
   ```
3. สคริปต์จะดำเนินการให้ครบอัตโนมัติ:
   - `git pull --rebase --autostash origin main` เพื่อไม่ให้ชนกับการอัปเดตจากแชท/บอทอื่น
   - `rsync -a --delete` จาก `/home/antigravity/.gemini/skills/` ไปยัง `skills/` (ข้าม `.git`, `__pycache__`, `*.pyc`, `.env`)
   - สแกนหา API key / PEM private key หลุดก่อน commit — หากพบจะหยุดและไม่ Push เด็ดขาด
   - `git add skills/ && git commit && git push origin main`
4. รายงาน commit hash สั้นๆ ยืนยันว่าซิงก์ขึ้น `shc08032545/antigravity-skills` เรียบร้อยแล้ว