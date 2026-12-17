# Ajour Wedding House — gəlinlik saytı

Instagram: @ajourweddinghouse ("Ajour wedding house | Gəlinlik | Wedding", 2013-dən, multi-brand).
Sayt `~/voguecollection-baku` şablonundan (Cemal Yılmaz güzgüsü → Vogue) 2026-12-17 qurulub; mənbə kodu yoxdur, build edilmiş Vite bundle-dır.

## Quruluş
- `site/` — yayımlanan statik fayllar (AZ/EN/RU, 3D monoqram, 20 model, gəlinlərimiz, prova randevusu, Üç gecə).
- `tools/rebrand.py` — Vogue mətnləri, əlaqə, ünvan, loqo path-ları, model təsvirləri → Ajour. Təkrar işlətmək zərərsizdir; qalıq Vogue/Azadlıq/atelye tapsa exit 1.
- `tools/media.py` — şəkil/video xəritəsi (IMG/VID). `python3 -I tools/media.py d01-1 e83` yalnız verilən şəkilləri yenidən kəsir.
  Mənbə: `insta ajourweddinghouse 60` → `Downloads\Yuklemeler\ajourweddinghouse`. Kontakt vərəqlərində `l`/`I` qarışır: adı fayldan yoxla.
  Hər şəkil kəsildikdən sonra `tools/upscale.py` ilə 4x böyüdülür (Real-ESRGAN realesr-general-x4v3, dn=0.3, CPU; `~/.venvs/esrgan` + `~/.cache/esrgan/*.pth`).
  `BAKHISH` (vizajist) loqolu kadrlar istifadə olunmur.
- `tools/logo-gen.mjs` — `FONT=oswald node logo-gen.mjs logo.json A AJOUR "WEDDING HOUSE"` (opentype.js + @fontsource/oswald scratchpad-da). Ajour-un öz loqosu boz dar sans-dır.
- Rəng: qızılı əvəzinə platin/qrafit (`--gold:#8c8378`, `--gold-ink:#4a443d`, 3D monoqram 0xC9C6C0).
- `tools/cards.mjs` + `cards.html` — og/*.jpg, logo-full, ikonlar (Windows Chrome headless, bir-bir).

## Baxış / yayım
- `cd site && python3 -m http.server 5940` → http://localhost:5940
- `npx wrangler pages deploy site --project-name ajour-wedding --branch main --commit-dirty=true` → https://ajour-wedding.pages.dev

## Faktlar (Instagram bio, 2026-12-17)
2013-dən · distribütor: Oksana Mukha, WONA Concept, Ricca Sposa · @ajourcouture, @ajour_events_baku ·
WhatsApp +994 50 498 99 77 · 63.7K izləyici · Bakı.

## Açıq suallar
- Ünvan bioda və açıq mənbələrdə yoxdur: saytda "Showroom · randevu ilə", xəritə ad ilə axtarır.
- İş saatları şablondan qalıb.
- 20 modelin adları (Lalə, Nərgiz…) şablondandır; real brend/model adları (Oksana Mukha kolleksiyası və s.) yoxdur.
- Satış/icarə, qiymət, ölçüyə görə düzəliş — bilinmir.
