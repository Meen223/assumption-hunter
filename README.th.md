# Assumption Hunter

**รู้ก่อนว่าโค้ดของคุณกำลัง "เชื่อเอาเอง" เรื่องอะไรอยู่ ก่อนที่ production จะเป็นคนบอก**

[Read in English](README.md)

สกิลฟรีสำหรับ Claude Code และ agent อื่นที่อ่าน `SKILL.md` ได้ สกิลนี้อ่าน diff ของคุณ เขียนสมมติฐานที่ไม่มีใครเขียนไว้ออกมา แล้วค้นหลักฐานใน repo ว่าแต่ละข้อจริงไหม

```
✗ ผิด           orders_for() คืนออเดอร์เรียงจากเก่าไปใหม่
                → ไม่มี ORDER BY (store.py:9) และมีงานกลางคืนที่เพิ่มออเดอร์เก่าเข้ามาทีหลัง (store.py:16)

? ไม่มีหลักฐาน     ผู้ให้บริการรับคืนเงินได้ไม่ว่าออเดอร์จะเก่าแค่ไหน
                → ใน repo ไม่มีอะไรยืนยัน ต้องถามคนที่ดูแลสัญญากับผู้ให้บริการ

✓ จริง           ลูกค้ามีอยู่ในระบบ
                → เช็กก่อนเข้าทุก route (app.py:23)
```

## ต่างจาก code review ยังไง

| Code review | Assumption Hunter |
|---|---|
| "โค้ดนี้ดีไหม" | "อะไรต้องเป็นจริง โค้ดนี้ถึงจะทำงานถูก" |
| ความเห็นและคำแนะนำ | สมมติฐาน คำตัดสิน และ `file:line` |
| ดูส่วนที่แก้ | ดู caller, schema และ config ที่ส่วนนั้นพึ่งพา |
| เดาเมื่อไม่แน่ใจ | บอกว่าไม่มีหลักฐาน พร้อมวิธีหาคำตอบ |

เหมาะกับโค้ดที่ AI เขียน ซึ่งมักอ่านแล้วดูดีแต่เดาบริบทของโปรเจกต์คุณ

## ติดตั้ง

**แบบ plugin ของ Claude Code**

```
/plugin marketplace add Meen223/assumption-hunter
/plugin install assumption-hunter@assumption-hunter
```

**หรือคัดลอกสกิล** เพื่อใช้ได้ทุกโปรเจกต์ (Windows PowerShell)

```powershell
git clone https://github.com/Meen223/assumption-hunter
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse assumption-hunter\skills\assumption-hunter "$HOME\.claude\skills\"
```

macOS / Linux

```bash
git clone https://github.com/Meen223/assumption-hunter
mkdir -p ~/.claude/skills
cp -r assumption-hunter/skills/assumption-hunter ~/.claude/skills/
```

ถ้าอยากให้ทั้งทีมใช้ ให้คัดลอกโฟลเดอร์เดียวกันไปไว้ที่ `.claude/skills/` ในโปรเจกต์แล้ว commit

## วิธีใช้

ถามด้วยคำพูดของคุณเองได้เลย

- `branch นี้เชื่ออะไรอยู่บ้างที่อาจไม่จริง`
- `ล่าสมมติฐานใน src/billing/refund.ts ให้หน่อย`
- `โค้ดนี้ AI เขียน ก่อน merge มีอะไรที่เราอาจเข้าใจผิดไหม`

สกิลจะไม่แก้โค้ดจนกว่าคุณจะตกลง หลังรายงานเสร็จจะเสนอวิธีล็อกข้อที่ผิดด้วย constraint, guard หรือเทสต์

## ลองกับตัวอย่าง

ตัวอย่างเป็นฟีเจอร์คืนเงิน 15 บรรทัดที่ดูเหมือนไม่มีปัญหา

```bash
cd examples/refund-demo
bash setup.sh /tmp/refund-demo     # บน Windows ใช้ Git Bash
cd /tmp/refund-demo && claude
```

ถามว่า `branch นี้เชื่ออะไรอยู่บ้าง` แล้วเทียบกับ[เฉลย](examples/refund-demo/ANSWERS.md) ส่วน `python verify.py` จะรันโค้ดเพื่อพิสูจน์ว่าบั๊กแต่ละตัวเกิดขึ้นจริง

## ข้อจำกัด

- สกิลอ่านจากโค้ด จึงไม่เห็นข้อมูลจริงใน production หรือพฤติกรรมจริงของ API ภายนอก เรื่องเหล่านี้จะขึ้นว่าไม่มีหลักฐาน
- AI อาจตกหล่นหรือตัดสินหลักฐานผิดได้ ควรเปิดดูบรรทัดที่อ้างถึงก่อนลงมือแก้
- ใช้เสริมเทสต์และ review ไม่ได้ใช้แทน

## ร่วมพัฒนา

สิ่งที่มีประโยชน์ที่สุดคือสมมติฐานที่เคยทำคุณเจ็บมาแล้ว ดู [CONTRIBUTING.md](CONTRIBUTING.md)

## License

[MIT](LICENSE) ใช้ แก้ไข และแจกจ่ายได้ฟรี รวมถึงใช้ในงานบริษัท
