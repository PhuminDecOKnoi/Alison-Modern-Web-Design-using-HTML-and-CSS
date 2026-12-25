# Regression report — Lessons 1–8

Baseline commit: 998c447c3adb0ae7eddde421171bcb9b85158b44. MIT LICENSE คงเดิมแบบ byte-for-byte. ไม่ merge main.

## Run checks

```bash
python tests/static_check.py
python -m pip install playwright==1.62.0
python -m playwright install --with-deps chromium firefox webkit
python tests/browser_check.py
```

Static smoke test ไม่ใช่ full HTML/CSS validation. Runtime test ต้องติดตั้ง browser binaries. ตรวจ external links และ Looker Studio ด้วยตนเองเมื่อได้รับอนุญาต.

## ผลตรวจสอบ ณ 25 ธันวาคม 2026

- PASS: static smoke test — HTML 12 หน้า, Markdown 14 ไฟล์, CSS 9 ไฟล์
- PASS: เปรียบเทียบ LICENSE กับต้นฉบับทุกไบต์ (`cmp`)
- BLOCKED locally: Playwright เปิด Chromium ไม่ได้เพราะไม่มี browser executable; ยังไม่ถือว่า Chromium/Firefox/WebKit ผ่านการทดสอบ
- GitHub Actions: ต้องตรวจผล workflow ใน pull request ก่อนอนุมัติ merge
