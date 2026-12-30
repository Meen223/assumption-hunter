# Assumption Hunter

**โค้ดของคุณกำลังเชื่ออะไรบางอย่างที่ไม่มีใครเช็ก หาให้เจอก่อนที่ production จะเป็นคนบอก**

[Read in English](README.md) · MIT · ไม่ต้องลงอะไรเพิ่ม · ใช้ได้ทุกภาษาโปรแกรม

![ตัวอย่างรายงาน: ฟังก์ชันคืนเงินที่ดูปกติ แต่คืนผิดยอด ผิดออเดอร์ และคืนซ้ำได้ถึง 3 รอบ](docs/example.svg)

*ตัวอย่างนี้อิงจาก[เดโมใน repo](examples/refund-demo) คุณรันโค้ดดูบั๊กแต่ละตัวเกิดขึ้นจริงได้*

## ติดตั้ง

ใน Claude Code:

```
/plugin marketplace add Meen223/assumption-hunter
/plugin install assumption-hunter@assumption-hunter
```

จากนั้นเปิด branch ไหนก็ได้แล้วถามว่า

```
branch นี้เชื่ออะไรอยู่บ้างที่อาจไม่จริง
```

[วิธีติดตั้งแบบอื่น](#วิธีติดตั้งแบบอื่น)

## ทำอะไรได้

โค้ดที่ AI เขียนมักอ่านแล้วดูดี แม้จะเดาบริบทของโปรเจกต์ผิด Assumption Hunter อ่าน diff แล้วถามทุกขั้นว่า *อะไรต้องเป็นจริง ตรงนี้ถึงจะทำงานถูก* แล้วไปหาคำตอบใน schema, caller และ config ของคุณ

- **พยายามพิสูจน์ว่าตัวเองผิดก่อน** ก่อนจะบอกว่าตรงไหนพัง จะหาก่อนว่ามีอะไรกันไว้แล้วหรือยัง และจำลองบั๊กให้เห็นถ้าทำได้ง่ายและปลอดภัย
- **เจอบั๊กที่ซ่อนอยู่ระหว่างบรรทัด** "อีเมลว่างได้" กับ "error แล้วลองใหม่" แยกกันไม่มีอะไร แต่รวมกันแล้วคืนเงินลูกค้า 3 รอบ
- **ไม่รู้ก็บอกว่าไม่รู้** จะขึ้นว่าไม่มีหลักฐาน พร้อมคำถามที่ต้องไปถาม ไม่เดาแบบมั่นใจ
- **จำคำตอบได้** เมื่อมีคนตอบแล้ว บันทึกลง `.assumptions.md` ได้ และจะไม่ถามซ้ำจนกว่าโค้ดส่วนนั้นจะเปลี่ยน

สกิลจะไม่แก้โค้ดหรือสร้างไฟล์จนกว่าคุณจะตกลง

## ต่างจาก code review ยังไง

| Code review | Assumption Hunter |
|---|---|
| "โค้ดนี้ดีไหม" | "อะไรต้องเป็นจริง โค้ดนี้ถึงจะทำงานถูก" |
| ความเห็นและคำแนะนำ | สมมติฐาน คำตัดสิน และ `file:line` |
| ดูส่วนที่แก้ | ดูสิ่งที่ส่วนนั้นพึ่งพา |
| เริ่มใหม่ทุกครั้ง | เก็บสิ่งที่ทีมยืนยันแล้วไว้ |

ใช้คู่กันได้ เพราะจับคนละเรื่อง

## ลองถามแบบนี้

- `branch นี้เชื่ออะไรอยู่บ้างที่อาจไม่จริง`
- `ล่าสมมติฐานใน src/billing/refund.ts ให้หน่อย`
- `โค้ดนี้ AI เขียน ก่อน merge มีอะไรที่เราอาจเข้าใจผิดไหม`
- `บันทึกไว้ว่า API ของพาร์ตเนอร์คืนเวลาเป็น UTC ผู้ให้บริการยืนยันวันนี้`

## ลองหาบั๊กแข่งกับมัน

| เดโม | หน้าตา | คุณหาเจอก่อนไหม |
|---|---|---|
| [refund-demo](examples/refund-demo) (Python) | 15 บรรทัด คืนเงินออเดอร์ล่าสุด | สมมติฐานผิด 5 ข้อ |
| [digest-demo](examples/digest-demo) (JavaScript) | 17 บรรทัด ส่งอีเมลรายวัน | ผิด 3 ข้อ และมีกับดัก 1 ข้อ |

```bash
git clone https://github.com/Meen223/assumption-hunter
cd assumption-hunter/examples/digest-demo
bash setup.sh /tmp/digest-demo     # บน Windows ใช้ Git Bash
cd /tmp/digest-demo && claude
```

แต่ละเดโมมีเฉลยใน `ANSWERS.md` และสคริปต์ `verify` ที่รันโค้ดให้เห็นบั๊กจริง

## วิธีติดตั้งแบบอื่น

คัดลอกสกิลเพื่อใช้ได้ทุกโปรเจกต์ (Windows PowerShell)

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

ถ้าอยากให้ทั้งทีมใช้ ให้คัดลอกโฟลเดอร์เดียวกันไปไว้ที่ `.claude/skills/` ในโปรเจกต์แล้ว commit ส่วน agent อื่นที่อ่าน `SKILL.md` ได้ก็ใช้โฟลเดอร์นี้ได้เช่นกัน

## ข้อจำกัด

- สกิลอ่านจากโค้ด จึงไม่เห็นข้อมูลจริงใน production หรือพฤติกรรมจริงของ API ภายนอก เรื่องเหล่านี้จะขึ้นว่าไม่มีหลักฐาน
- AI อาจตกหล่นหรือตัดสินหลักฐานผิดได้ ควรเปิดดูบรรทัดที่อ้างถึงก่อนลงมือแก้
- ใช้เสริมเทสต์และ review ไม่ได้ใช้แทน

## สมมติฐานไหนเคยทำคุณเจ็บ

[เล่าให้ฟังใน issue](https://github.com/Meen223/assumption-hunter/issues/new?template=burned.md) เขียนภาษาไทยได้ เรื่องที่ดีจะถูกเพิ่มใน[แคตตาล็อก](skills/assumption-hunter/references/catalog.md) เพื่อให้สกิลช่วยมองหาในโค้ดของทุกคน ดู [CONTRIBUTING.md](CONTRIBUTING.md)

## License

[MIT](LICENSE) ใช้ แก้ไข และแจกจ่ายได้ฟรี รวมถึงใช้ในงานบริษัท
