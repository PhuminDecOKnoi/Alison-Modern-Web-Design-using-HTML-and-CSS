# Browser compatibility & technology baseline — 2026

ตรวจแหล่งอ้างอิง 25 ธันวาคม 2026: [WHATWG HTML Living Standard](https://html.spec.whatwg.org/multipage/) (หน้าที่ตรวจระบุปรับปรุง 21 ธันวาคม 2026), [W3C CSS Snapshot 2026](https://www.w3.org/TR/css-2026/) และ [W3C announcement](https://www.w3.org/news/2026/css-snapshot-2026-published-as-a-group-note/). Snapshot เป็น Group Note สำหรับสถานะข้อกำหนด ไม่ได้แปลว่า browser ทุกตัวรองรับทุก feature.

## Compatibility policy

เป้าหมายพื้นฐานคือ [Baseline Widely available](https://web.dev/articles/how-to-choose-your-baseline-target) (รองรับในชุด browser หลักอย่างน้อย 30 เดือนหลัง interoperable); ไม่ใช่ browser version ขั้นต่ำสำหรับผู้ใช้ทุกราย. ชุด browser หลักรวม Chrome, Edge, Firefox, Safari และ mobile ตามนิยาม Baseline. Feature เพิ่มเติมให้ตรวจราย feature ใน MDN และใช้ progressive enhancement. ข้อมูลตารางด้านล่างเป็นเอกสารอ้างอิง ไม่ใช่ผลทดสอบ browser จริง.

| บท | Feature / module | นโยบายการสอน / fallback | Compatibility reference |
|---|---|---|---|
| 1–2 | HTML document, metadata, details/summary | native HTML; เนื้อหายังอ่านได้เมื่อไม่มี CSS | [HTML elements](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements) |
| 3–4 | Images, lists, table, labels, keyboard focus | native semantics; alt ตามบริบท; focus ไม่ถูกลบ | [HTML accessibility](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility/HTML) |
| 5 | Selectors 4: :is(), :where(), :has() | :has() อยู่ใน @supports selector(); การ์ดปกติทำงานได้ | [Selectors](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors) |
| 5 | Cascade 5: @layer; CSS nesting | กฎพื้นฐานไม่ขึ้นกับ layer; nesting เป็น enhancement | [@layer](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@layer), [Nesting](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting) |
| 6 | Color 4/5: oklch(), color-mix() | สี sRGB fallback ก่อน modern color; ตรวจ contrast | [OKLCH](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/oklch), [color-mix](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix) |
| 6 | Logical properties, clamp(), min() | จำกัดขนาดตาม container และใช้ rem | [Logical properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Logical_properties_and_values), [clamp](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/clamp) |
| 7 | Flexbox Level 1 | flex-wrap, intrinsic sizing; DOM order คงเดิม | [Flexbox](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Flexible_box_layout) |
| 8 | Grid Level 2, subgrid | independent grid ก่อน แล้วใช้ @supports | [Subgrid](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Grid_layout/Subgrid) |
| 8 | CSS Containment: size container queries | fluid grid ก่อน แล้วเพิ่ม @container | [Container](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/container) |

MDN ระบุว่า subgrid, OKLCH แบบพื้นฐาน และ container shorthand เป็น Widely available ณ การตรวจครั้งนี้; รูปแบบย่อยอาจรองรับไม่เท่ากัน. CSS Anchor Positioning, scroll-driven animation และ feature ที่ใหม่กว่าให้ศึกษาเพิ่มเติมหลังตรวจ compatibility รายตัว ไม่ใช่ข้อบังคับบทพื้นฐาน.

## Regression scope

- Static: UTF-8, document metadata, unique IDs, anchors, labels, alt, local resources, Markdown links และ fenced code.
- Runtime: Playwright Chromium, Firefox, WebKit ที่ 320/768/1280 px; ตรวจ overflow, โหลดทรัพยากรภายใน, keyboard และ feature behavior ในตัวอย่างบท 4–8.
- WebKit เป็น engine proxy ไม่ใช่ผลทดสอบ Safari จริงบน iOS; ต้องทดสอบอุปกรณ์จริงก่อนเผยแพร่ production.
- External Looker Studio ไม่ถูกโหลดในการทดสอบ automated เพื่อคุ้มครองข้อมูลและหลีกเลี่ยง dependency ภายนอก; ไม่รับรองสิทธิ์เข้าถึงรายงาน.
- WCAG 2.2 AA เป็นเป้าหมายเท่านั้น ต้องมี manual audit (contrast, zoom, screen reader และ keyboard) เพิ่มเติม.

ดูคำสั่งและผลตรวจที่ [Regression report](regression-report.md).
