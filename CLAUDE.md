# CLAUDE.md — loyiha boʻyicha yoʻriqnoma

Bu fayl Claude Code uchun. Terminalda `claude` ishga tushirilganda u avtomatik oʻqiladi va oldingi ishlarni davom ettirish uchun kerakli kontekstni beradi. Suhbatlar tarixi: `docs/suhbat-tarixi.md`.

## Foydalanuvchi va loyiha

- Talaba: **Muxamadov Muhammadali**. Oʻzbek tilida (lotin yozuvi) muloqot qiladi — javoblar ham oʻzbek tilida, sodda va qisqa boʻlsin.
- Loyiha: universitet mustaqil ishlari va ular uchun interaktiv bilim oʻyinlari.
- Fanlar:
  1. **Akademik yozuv** — oʻqituvchi: Yunusova Maftuna. Mavzu: “Publitsistik nutq uslubi. Publitsistik maqolalar bilan tanishish va tahlil qilish; ‘Men tanlagan soha va OAV’ mavzusida publitsistik maqola tayyorlash”. Mustaqil ish matni + 5 ta oʻyin.
  2. **Oʻzbekistonning eng yangi tarixi** — mavzu: “Oʻzbekiston Respublikasining BMTga aʼzo boʻlishi va jahon hamjamiyatidagi oʻziga xos oʻrni”. **Faqat oʻyinlar kerak, mustaqil ish matni kerak emas** (foydalanuvchi aniq aytgan).
- Git branch: `claude/wizardly-galileo-lkog9v`.

## Mavzular (tarix)

- Tarix fani mavzularga boʻlingan, har mavzuning oʻz savollari bor. Roʻyxat (bmt, 1, 3–12): `core.js` → `MAVZULAR` va `boot.js` → `MV` (ikkalasini birga oʻzgartiring).
  - `bmt` — “BMTga aʼzo boʻlish va jahon hamjamiyatidagi oʻrni”: `savollar/tarix.js`, `tarix-qoshimcha.js` (kalit `tarix`).
  - `1`, `3`–`9` — foydalanuvchi bergan maʼruzalar (mavzular.zip): `tarix1.js` … `tarix9.js` + `-qoshimcha.js`. **1-mavzu = 1-seminar slaydlari** (pptx) va “2-mavzu” maʼruzasi — ikkalasi bir xil mavzu, shuning uchun bitta `1` qilingan (2-mavzu alohida YOʻQ). 3 — mustaqillik arafasi, 4 — mustaqillik va Konstitutsiya, 5 — siyosiy islohotlar, 6 — iqtisodiy islohotlar, 7 — ijtimoiy soha, 8 — maʼnaviyat va madaniyat, 9 — taʼlim.
  - `10` — “10-mavzu. Oʻzbekiston va jahon hamjamiyati” (foydalanuvchi bergan maʼruza, 5 ta reja boʻyicha — bu BITTA mavzu): `savollar/tarix10.js`, `tarix10-qoshimcha.js` (kalit `tarix10`). `ipakYoli` asosiy mavzudan olinadi.
  - `11` — “11-mavzu. Oʻzgarishlarning xalqaro reytinglar va indekslarda aks etishi”: `tarix11.js`, `tarix11-qoshimcha.js`.
  - `12` — “12-mavzu. Yangi Oʻzbekistonda amalga oshirilgan islohotlar”: `tarix12.js`, `tarix12-qoshimcha.js`.
  - Har mavzuning qoʻshimcha faylida `viselitsa` (Viselitsa oʻyini soʻzlari) bor. Soʻzlarda ʼ belgisi boʻlmasin (harf tugmasi yoʻq).
- fan.html?fan=tarix (mavzu parametrisiz) — MAVZULAR sahifasi: har mavzu alohida tugma-kartochka (foydalanuvchi talabi: “perekluchatel emas, alohida knopkalar”) + jonli oʻyinlar. `&mavzu=<k>` bilan — shu mavzuning 14 oʻyini va “Mavzular” orqaga tugmasi.
- URL: `?fan=tarix&mavzu=10` (localStorage `mavzu-tarix`). `G.data`, `G.extra` (QOSHIMCHA), `G.mavzu`, `G.topics`; saqlash kaliti `oyin2-<oʻyin>-<kalit>`.
- Yangi mavzu: savollar fayllari + `MAVZULAR`/`MV` ga qoʻshish + har oʻyin sahifasiga `<script src>` + `fan.html` ga `<script src>`.
- Jonli (chop etiladigan) oʻyinlar mavzuga boʻlinmagan — faqat mavzular sahifasida koʻrinadi.

## Tuzilma

```
index.html                         Bosh menyu — fan tanlash (ikki yarim ekran)
fan.html?fan=akademik|tarix        Fan sahifasi (mustaqil ish + 5 oʻyin)
mustaqil-ishlar/akademik-yozuv/    Mustaqil ish: index.html + PDF (30 bet; PDF va “Chop etish” saytda YOʻQ — foydalanuvchi talabi, build.mjs .pdf ni chiqarmaydi; titulda vazirlik nomi YOʻQ, nazorat roʻyxati YOʻQ — foydalanuvchi talabi)
  loyihalar/detektor.html          Soxta xabar detektori (klikbeyt belgilarini rang bilan ajratadi, ishonchlilik bali 0–100)
  loyihalar/janrlar.html           Janrlar konstruktori (bitta fakt → xabar/reportaj/maqola/felyeton/intervyu/post: tuzilma, vositalar, namuna, qoralama)
  loyihalar/tozalagich.html        Matn tozalagich (rasmiy qolip, boʻsh kirish, ortiqcha soʻz, takror → toza variant)
  loyihalar/oqish.html             Oʻqish vaqti va soddalik (oʻqish/ovozli vaqt, soʻz/gap, soddalik bali, uzun gaplar, platformalarga moslik)
  loyihalar/nav.js                 Loyihalar orasidagi pastki havolalar
                                   Mustaqil ish sahifasida (index.html) tepadagi .proj-nav tugmalari orqali ochiladi (chop etishda yashirin); fan.html da ham tugmalar. Loyiha sahifalarida matn minimal: “1-loyiha” kabi soʻzlar YOʻQ, faqat nom; natija tepada (foydalanuvchi: “AI qilgani bilinyapti”).
oyinlar/
  tavakkal.html   01 Gʻildirak + tikish (balans 500, ±tikish; daraja 1–5 tikishdan OLDIN koʻrinadi; bitta jamoa qolsa — darhol gʻolib)
  hududlar.html   02 Olti burchakli xarita (bazadan qoʻshni kataklarni egallash, hujum +1 daraja)
  svetofor.html   03 Reaksiya: qizil 2–10 s tasodifiy → yashil (baland, aniq ikki qavatli signal); qizilda chalgʻituvchi tovushlar (sound.decoy).
                  Jamoalar tugmasi: klaviatura Q / P / Z / M (1–4-jamoa, e.code) yoki boshlovchi ekranda belgilaydi (qizilda = falstart −50)
  zinapoya.html   04 10 kategoriya × 5 pogʻona, davom etish/toʻxtash, 50/50 va +15 s
  arqon.html      05 Arqon tortish: 2 jamoa NAVBAT BILAN javob beradi (poyga emas)
  konvert.html    06 FAQAT TARIX — Sirli konvert: 14 muhrlangan konvert, 3 ishora (300/200/100), 4 variantli javob
  afsona.html     07 FAQAT TARIX — Haqiqat yoki afsona: 4 arxiv hujjatidan soxtasini topish (+200)
  minora.html     08 FAQAT TARIX — Minora qurish: toʻgʻri javob = gʻisht; gʻisht suzadi, “Tashlash”/probel — chiqib qolgan qismi kesiladi
  oldin.html      09 FAQAT TARIX — Oldinmi, keyinmi?: ikki voqeani taqqoslash seriyasi (100×seriya), vaqt chizigʻi; juftliklar faqat oraligʻi ≤ 25 yil boʻlgan voqealardan (PAIRS), oson boʻlmasin
  labirint.html   10 FAQAT TARIX — Labirint: tasodifiy 7×7, tuman, burchaklardan markazdagi xazinaga; har qadam = savol
  harf.html       11 FAQAT TARIX — Harflab topish: savol + yopiq kataklar, harf aytish (100×katak), butun soʻz +500 (boshlovchi yozadi, sayt tekshiradi)
  karvon.html     12 FAQAT TARIX — Ipak yoʻli karvoni: kubik, 31 katak (savol/omad/toʻsiq), Konstantinopolga birinchi yetgan yutadi
  taxmin.html     13 FAQAT TARIX — Taxmin: javob son; son oʻqida koʻrsatiladi; eng yaqin +300, aniq +500
  juftlik.html    15 FAQAT TARIX — Juftini top: 3D aylanadigan kartochkalar (xotira oʻyini); juftlik = konvert javobi ↔ oxirgi ishora; mos kelsa +100 va yana ochadi
  viselitsa.html  14 FAQAT TARIX — Viselitsa: har jamoa navbat bilan OʻZ soʻzini topadi; 7 xato = dor rasmi toʻliq (SVG); topsa +100 + 50×qolgan imkoniyat; vaqt tugasa — xato; klaviatura harflari ham ishlaydi
  savollar/tarix-qoshimcha.js  afsona, konvertlar, voqealar, sozlar, taxminlar, ipakYoli (faqat tarix)
jonli-oyinlar/                     Sinfda oʻtkaziladigan oʻyinlar uchun chop etiladigan A4 varaqlar (chop.css)
  kim-men.html        28 kartochka — ESLATMA STIKERI (76×76) uchun 72×56 mm (varaqda 8 ta) — stikerning tepasidagi yopishqoq qismi ochiq qolsin, bloknotdan uzish uchun; qirqib stikerning pastki qismiga yopishtiriladi + qoidalar + boshlovchi maslahatlari
  josus.html          3 toʻplam × 10 kartochka (9 joy + 1 josus), rolsiz; buklanadigan — tashqi tomoni hammada bir xil; 2 ta katta kartochka qatorda
  taqdimot/Kim_men_akademik.pptx  AKADEMIK uchun Kim men? (40 kartochka: publitsistika + aktyor, bloger, sportchi, qoʻshiqchi, personaj, joy, narsa); tools/jonli_pptx_akademik.js; fan.html → akademik “Jonli oʻyinlar”
  taqdimot/*.pptx     Kim_men, Josus, Tarix_bingosi — proyektor uchun taqdimotlar (tools/jonli_pptx.js, pptxgenjs; izohlarda boshlovchi maslahati/javob)
  bingo.html          8 ta har xil 5×5 kartochka + boshlovchi uchun 30 savol (katta shrift — oʻqish oson boʻlsin)
  savollar/akademik.js, savollar/tarix.js   Savollar bazasi (10 kategoriya × 5 daraja, faqat test)
  assets/boot.js   <head> da: fan va tun/kun rejimini oʻrnatadi (localStorage: fan, tema)
  assets/theme.css Dizayn tokenlari: [data-fan] × [data-theme]
  assets/core.js   Umumiy dvigatel (window.G): ikonlar, ovoz, sozlash, ballar, modal, taymer, ask(), winner()
tools/build_pdf.py, tools/pdf.js   Mustaqil ish PDF yasash (reja sahifa raqamlari avtomatik)
docs/suhbat-tarixi.md              Barcha soʻrovlar va qarorlar tarixi
```

## Foydalanuvchining qatʼiy talablari (buzmang!)

1. **Barcha savollar test shaklida** (4 variant: `j` toʻgʻri + `x` 3 ta xato). Ochiq savol-javob yoʻq.
2. **Har bir oʻyinning shakli boshqacha** boʻlsin — hammasi “Своя игра” jadvaliga oʻxshab qolmasin.
3. **Emoji ishlatilmaydi.** Faqat oʻzimiz chizgan SVG ikonlar (`core.js` → `P` obyekti, `G.icon(name)`).
4. Dizayn “AI qilgandek” neon/gradient boʻlmasin — dizayner ishlagandek, toza, tipografik. **Har bir fanning dizayni alohida**:
   - akademik — gazeta/tahririyat uslubi (Playfair Display + IBM Plex, qogʻoz rangi, qizil urgʻu, chiziqlar, oʻtkir burchaklar);
   - tarix — **“MUZEY ZALI”** (foydalanuvchi 25+ variantdan shuni tanlagan): toʻq zal (kunduzgi — yorugʻ galereya), oʻyinlar oq **eksponat yorliqlari** (“Eksponat · 01”, katta xira raqam), mis/oltin urgʻu (#c9a45c), ranglar toʻq va sokin. Shrift: **Cinzel + Raleway**. Animatsiya: **“Chizgi” (A4)** — ingichka ramka chiziladi, keyin ichi sokin paydo boʻladi; sakrash/zarrachalar/konfetti YOʻQ. Fonda doimiy harakat (.amb): sekin tebranuvchi projektor nurlari, chang, oʻzi chizilib-oʻchadigan naqsh chiziqlari. Rad etilganlar: feruza/oltin; DM Serif koʻk; Swiss plakat; gʻisht+Registon; docs/dizayn-*.html, proto-*.html dagi variantlar. tools/tarix_art.py endi ishlatilmaydi.
   - **AMALDAGI TARIX DIZAYNI — “Registon kechasi”:** butun tarix boʻlimi (fan.html va 15 ta oʻyin) fonida foydalanuvchi bergan miniatyura illyustratsiyalari (oyinlar/assets/rasm/*.webp: registon, konvert, fonus, qumsoat, minora, karvon, gildirak, zinapoya, xarita). Sahnani core.js → `scene()` yasaydi; har oʻyin sahifasiga oʻz bezaklari (`DECOR` jadvali: masalan tavakkal — aylanuvchi gʻildirak, zinapoya — zinapoya, hududlar — xarita). Oʻyinlarga kirish — bezakli lavhalar (.plq, fan.html). Oʻyin ichidagi panel/tugma/variantlar — lojuvard+oltin lavha uslubi (theme.css tarix bloki, `--plq`). Kunduzgi rejim — qum rang lavhalar, rasm yorugʻroq. Rasmlar asli: docs/rasm/ va foydalanuvchi arxivlari; zinapoya rasmidagi “soxta shaffof” katakli fon skript bilan olingan. Muzey zali va boshqa variantlar endi ishlatilmaydi.
5. **Kunduzgi va tungi rejim** har sahifada boʻlishi shart.
6. Oʻyinlar **internetsiz, oddiy HTML** sifatida ochilishi kerak (`file://`). `fetch` ishlatmang — maʼlumot `<script src>` orqali.
7. Tarix savollari: **oson**, yillar kam; taxminan **50% zakovat uslubidagi mantiqiy savollar** (tarixga bogʻliq, lekin qiziqarli — dasturlash, fan va h.k.).
8. **Javob vaqti har bir oʻyinda kamida 30 soniya.**
9. **Oʻyin tavsiflari (opisanie) yoʻq** — fan sahifasidagi kartochkalarda faqat raqam, ikonka, nom; sozlash ekranida tavsif jumlasi yoʻq (faqat qoidalar). Foydalanuvchi: “AI qilgani bilinib turibdi”.
10. Mustaqil ish: 30 bet (foydalanuvchi talabi), titulda vazirlik nomi boʻlmasin, oxirida nazorat roʻyxati boʻlmasin; betlarda boʻsh joy qolmasin (boʻlimlar uzluksiz oqadi), avval nazariya, keyin tahlil, keyin maqola.

## Harakat tizimi (animatsiyalar)

- theme.css oxirida “HARAKAT TIZIMI — Chizgi” boʻlimi; core.js da `enter()` (ekran almashganda ramka chiziladi → ichi paydo boʻladi, MutationObserver #app/#page), `ambient()` (fondagi doimiy harakat, faqat tarix), `countUp()`. Hover/fokusda tugma, javob, kartochka atrofida ramka chiziladi; toʻgʻri javob — oltin, xato — qizil ramka; ball oʻzgarsa jamoa ramkasi chiziladi; taymer chizigʻi boʻylab yorugʻlik yuguradi. `burst/stamp/hit/confetti` — oʻchirilgan (foydalanuvchiga “wow” effektlar yoqmagan).
- `prefers-reduced-motion` da hammasi oʻchadi.

## Ishonchlilik (oldin “baʼzan ishlamay qolardi”)

- **Muhim:** har oʻyin sahifasida `S && S.teams ? render() : setup();` skriptning ENG OXIRIDA boʻlishi shart. Aks holda saqlangan oʻyin bilan kirilganda `const` funksiyalar hali eʼlon qilinmagan boʻlib xato beradi va sahifa boʻm-boʻsh qoladi (shu xato tuzatilgan).
- Sarlavha paneli (`.top`, z-index 30) modal ustida turadi — savol ochiq boʻlsa ham “Menyu” va “Yangi oʻyin” bosiladi.

- `core.js`: ekran almashgandan keyin 350 ms bosishlar bloklanadi (`G.swapped()` — har `render()` boshida chaqiring).
- `G.ask()` yangi savol yoki modal ochilganda oldingisini bekor qiladi; taymer DOMdan olib tashlansa oʻzi toʻxtaydi.

## Logo

- `favicon.svg` (ildizda) — foydalanuvchi tanlagan **D varianti: qalam uchi** (toʻq doira ichida oq qalam uchi). Har sahifada favicon va sarlavhada `.brand`. `build.mjs` roʻyxatida bor.

- Logo variantlari: `docs/logo-variantlar.html` (A–H); tanlangan — D.

## Konventsiyalar

- Oʻzbek lotin yozuvi: `oʻ`, `gʻ` uchun **U+02BB (ʻ)**, tutuq belgisi uchun **U+02BC (ʼ)**. Oddiy apostrof `'` ishlatmang.
- Fakt va sanalarga ehtiyot boʻling — faqat ishonchli maʼlumot.
- Yangi fan qoʻshish: `oyinlar/savollar/<kalit>.js` (shablon — mavjud fayllar), `theme.css` da `[data-fan="<kalit>"]` tokenlari, `boot.js` dagi ruxsat etilgan fanlar, `index.html` va `fan.html` ga havola, har bir oʻyin sahifasiga `<script src="savollar/<kalit>.js">`.
- Oʻyin holati `localStorage` da (`oyin2-<oʻyin>-<fan>`) saqlanadi.

## Tekshirish

- PDF: `python3 tools/build_pdf.py mustaqil-ishlar/akademik-yozuv`
- Oʻyinlarni Playwright bilan oxirigacha oʻynab tekshirish tavsiya etiladi (har ikki fan, ikkala rejim, 390px mobil kenglik).

## Joylash (Cloudflare Pages) — Node.js orqali

- `scripts/build.mjs` → `dist/` (index.html, fan.html, favicon.svg, _headers, oyinlar/, mustaqil-ishlar/, jonli-oyinlar/). `dist/` gitignore da. Yangi sayt fayli qoʻshilsa, `files` roʻyxatiga qoʻshing.
- Sayt nomi/URL faqat `package.json` → `"cloudflare": { "project": "iw-mm" }` da (manzil: `https://iw-mm.pages.dev`; iw = Independent Work, mm = Muxamadov Muhammadali). Eski loyiha: mustaqil-ishlar. `scripts/cloudflare.mjs` uni oʻqiydi. Buyruqlar: `npm install` → `npm run login` → `npm run create` (har yangi nom uchun bir marta) → `npm run deploy`.
- Foydalanuvchi bash/PowerShell emas, JS (Node.js) variantini soʻragan — shell skriptlar olib tashlangan.
- Cloudflare Git integratsiyasi: Build command `npm run build`, output `dist`, preset None.
- `_headers` — xavfsizlik va kesh sarlavhalari.

## Rejadagi oʻyinlar

- **Rasmdan top** — QILINMAGAN: rasmlarni foydalanuvchi oʻzi tanlab beradi (oʻzimiz chizgan rasmlar rad etildi). Gʻoya: rasm kattalashtirilgan holda chiqib asta-sekin ochiladi, qancha erta topilsa — shuncha koʻp ball; 4 variantli test.
- Qilingan (13-noyabr): Minora qurish, Oldinmi-keyinmi, Labirint, Harflab topish, Ipak yoʻli karvoni, Taxmin (sayt); Josus, Tarix bingosi (jonli).
- Foydalanuvchi talabi: har oʻyinning **mexanikasi bir-biridan tubdan farq qilishi** kerak.
- Qilingan: **saytda** (faqat tarix) — Sirli konvert (konvert.html), Haqiqat yoki afsona (afsona.html); **jonli** (chop etiladigan) — Kim men?. BMT sessiyasi foydalanuvchi soʻrovi bilan butunlay olib tashlangan (kerak emas).

## Ochiq masalalar

- Titul varagʻida universitet/fakultet nomi va guruh raqami boʻsh qoldirilgan — foydalanuvchi aytsa toʻldirish.
- Tarix fani oʻqituvchisining ismi nomaʼlum (hozircha kerak emas, chunki tarix uchun matn yoʻq).

## Alohida fayllar (alohida/) — bitta HTML/PPTX, internetsiz

- Arqon_tortish_11-mavzu.html (tools/build_arqon_alohida.mjs), Tergov_doskasi_11-mavzu.html (muammo ↔ hujjat ip bilan bogʻlash), Reyting_birjasi_11-mavzu.html (split-flap tablo, koʻtarildi/tushdi tikish) — 11-mavzu maʼruzasi faktlari.
- Tarix_mustaqil_ish.html — daftarga yozish uchun qisqa mustaqil ish (BMT mavzusi, titul + nazariya).
- BMT_himoya.pptx (lojuvard-oltin, Morph, oltin illyustratsiyalar) va BMT_himoya_chizilgan.pptx (illyustratsiyalar qalamdek chiziladigan GIF). Generator: tools/bmt_slayd.js (+ bmt_slayd_rasm.py, bmt_illyustratsiya.py, bmt_svg2png.js, bmt_gif.js, bmt_gif.py). Foydalanuvchi: paper-cut uslub va oʻz miniatyura rasmlari YOQMAGAN; animatsiya vaqtlarini tezlashtirish ham yoqmagan (avvalgi vaqtlar qoldi).
- Seminar zip: `tools/build_mavzu_zip.py <seminar_slaydlar> <chiqish>` → «Muxamadov Muhammadali 1-1DI/<N>-mavzu/» (seminar slaydi + 15 ta mustaqil HTML oʻyin, hammasi ichida) va «Mustaqil ish/» (BMT mavzusi oʻyinlari + Tarix_mustaqil_ish.html + BMT_himoya_chizilgan.pptx). Seminar raqami → savollar: 1→tarix1, 2 va 3→tarix3 (ikkalasi «Mustaqillik arafasi»), 4–12→tarix4–12. Zip gitga kiritilmaydi (katta).
