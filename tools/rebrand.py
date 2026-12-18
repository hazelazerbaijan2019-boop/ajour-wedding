# Vogue Collection şablonunu (site/) Ajour Wedding House-a çevirir: mətn, əlaqə, loqo, model təsvirləri.
# İşlətmə: python3 -I tools/rebrand.py   (site/ yerində dəyişir; təkrar işlətmək zərərsizdir)
# Faktlar: @ajourweddinghouse bio (2026-12-17): Since 2013, distributor Oksana Mukha / WONA Concept / Ricca Sposa,
# multi-brand wedding house, @ajourcouture, WhatsApp +994 50 498 99 77, 63.7K izləyici. Ünvan bioda yoxdur.
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / 'site'
LOGO = json.loads((ROOT / 'tools' / 'logo.json').read_text())
BRANDS = 'Oksana Mukha · WONA · Ricca Sposa'

PAIRS = [
    # 2026-12-18: b36 bəyənilmədi, ana səhifədə təkrar şəkil olmasın
    ('var se=`e76.b36.e59', 'var se=`e76.b24.e59'),
    ('{img:`b37`,t:{az:`İlk prova`', '{img:`e74`,t:{az:`İlk prova`'),  # prova kartı: toy cütü yox, salonda gəlin (2026-12-18)
    ('Gəlin və bəy Bakının köhnə binası önündə', 'Gəlin və bəy toy günündə'),
    # --- ticker trust sətirlərindən əvvəl gəlməlidir (içində eyni ifadələr var)
    ('`Luxury Atelier & Boutique`,`Own atelier`,`Multi-brand bridal house`,`Azadlig 101E`', '`Multi-brand wedding house`,`Since 2013`,`Distributor`,`%s`' % BRANDS),
    # --- xəritə: ünvan yoxdur, ad ilə axtarış
    ('Azadliq+prospekti+97g+Baku', 'Ajour+Wedding+House+Baku'),
    ('Azadl%C4%B1q+prospekti+97g,+Bak%C4%B1', 'Ajour+Wedding+House+Bak%C4%B1'),
    ('Azadlıq prospektində, işıqlı və sakit.', 'Bakıda showroom. Ünvanı və yol tarifini WhatsApp-da göndəririk.'),
    # --- model təsvirləri: Ajour fotolarına uyğun (az/en/ru)
    ('Dərin V yaxa, uzun dantel qollar və bədəni izləyən mermaid siluet.', 'Hündür dantel yaxa, uzun qollar və bədəni izləyən mermaid siluet.'),
    ('A deep V neckline, long lace sleeves and a mermaid line that follows the body.', 'A high lace neck, long sleeves and a mermaid line that follows the body.'),
    ('Глубокий V-вырез, длинные кружевные рукава и силуэт «русалка» по фигуре.', 'Высокий кружевной ворот, длинные рукава и силуэт «русалка» по фигуре.'),
    ('Bədəni izləyən dantel siluet. Diz altından yumşaq açılır.', 'Drapirovkalı atlas, bədəni izləyən siluet və uzun quyruq.'),
    ('A lace silhouette that follows the body and opens softly below the knee.', 'Draped satin, a line that follows the body and a long train.'),
    ('Кружевной силуэт по фигуре, мягко расходящийся ниже колена.', 'Драпированный атлас, силуэт по фигуре и длинный шлейф.'),
    ('Kvadrat yaxa, nazik bağlar və uzanan korset. Klassik, amma ağır deyil.', 'Kvadrat yaxa, şəffaf dantel qollar və geniş tül ətək. Klassik, amma ağır deyil.'),
    ('Square neckline, fine straps and a long corset. Classic without feeling heavy.', 'Square neckline, sheer lace sleeves and a full tulle skirt. Classic without feeling heavy.'),
    ('Квадратный вырез, тонкие бретели и удлинённый корсет. Классика без тяжести.', 'Квадратный вырез, прозрачные кружевные рукава и пышная юбка из фатина. Классика без тяжести.'),
    ('Çiyindən düşən dantel və uzun quyruq. Pilləkəndə enmək üçün yaranıb.', 'Çiyindən düşən atlas, parıltılı kəmər və uzun quyruq. Pilləkəndə enmək üçün yaranıb.'),
    ('Lace falling from the shoulders and a long train. Made for coming down a staircase.', 'Satin falling from the shoulders, a sparkling belt and a long train. Made for coming down a staircase.'),
    ('Кружево, спадающее с плеч, и длинный шлейф. Создано, чтобы спускаться по лестнице.', 'Атлас, спадающий с плеч, сверкающий пояс и длинный шлейф. Создано, чтобы спускаться по лестнице.'),
    ('Açıq çiyin, dantel korset və uzun dantel qollar. Romantik, amma sadə xətlərlə.', 'Açıq çiyin, kürəkdə böyük bant və uzun atlas quyruq. Romantik, amma sadə xətlərlə.'),
    ('Off the shoulder, a lace corset and long lace sleeves. Romantic, with clean lines.', 'Off the shoulder, a big bow at the back and a long satin train. Romantic, with clean lines.'),
    ('Открытые плечи, кружевной корсет и длинные кружевные рукава. Романтично, но с чистыми линиями.', 'Открытые плечи, большой бант на спине и длинный атласный шлейф. Романтично, но с чистыми линиями.'),
    ('V yaxa, dantel qollar və geniş atlas ətək. Sakit, zəngin, uzun quyruqlu.', 'Uzun dantel qollar, boyunluq və geniş tül ətək. Sakit, zəngin, uzun quyruqlu.'),
    ('V-neck, lace sleeves and a full satin skirt. Quiet, rich and long in the train.', 'Long lace sleeves, a choker collar and a full tulle skirt. Quiet, rich and long in the train.'),
    ('V-вырез, кружевные рукава и пышная атласная юбка. Спокойно, богато, с длинным шлейфом.', 'Длинные кружевные рукава, воротник-чокер и пышная юбка из фатина. Спокойно, богато, с длинным шлейфом.'),
    ('Açıq çiyin, parıltılı naxışlı uzun qollar və geniş ətək. Qış toyu üçün ideal.', 'Açıq çiyin, həcmli atlas qollar və bel bantı. Qış toyu üçün ideal.'),
    ('Off the shoulder, long sleeves with sparkling embroidery and a full skirt. Ideal for a winter wedding.', 'Off the shoulder, sculpted satin sleeves and a bow at the waist. Ideal for a winter wedding.'),
    ('Открытые плечи, длинные рукава с блестящей вышивкой и пышная юбка. Идеально для зимней свадьбы.', 'Открытые плечи, объёмные атласные рукава и бант на талии. Идеально для зимней свадьбы.'),
    ('Çiyindən düşən zərif bant, dantel korset və yüngül tül ətək.', 'Çiyindən düşən dantel qollar, 3D çiçəklər və uzun duvaq.'),
    ('A fine off-shoulder band, lace corset and a light tulle skirt.', 'Off-shoulder lace sleeves, 3D flowers and a long veil.'),
    ('Тонкая линия открытых плеч, кружевной корсет и лёгкая юбка из фатина.', 'Кружевные рукава с открытыми плечами, 3D-цветы и длинная фата.'),
    ('Sərgidən: yüngül tül ətək və sadə korset. Kiçik ailə toyu üçün.', 'Qısa həcmli ətək və uzun duvaq. Kiçik ailə toyu və ya ikinci gecə üçün.'),
    ('From the exhibition: a light tulle skirt and a simple corset. For an intimate family wedding.', 'A short full skirt and a long veil. For an intimate family wedding or the second night.'),
    ('С выставки: лёгкая юбка из фатина и простой корсет. Для камерной свадьбы.', 'Короткая пышная юбка и длинная фата. Для камерной свадьбы или второго вечера.'),
    ('Dantel qollar, V yaxa və uzun duvaqla tamamlanan geniş ətək. Ən romantik model.', 'Tək çiyinli dantel korset, uzun duvaq və yüngül A-siluet. Ən romantik model.'),
    ('Lace sleeves, a V neckline and a full skirt finished with a long veil. Our most romantic piece.', 'A one-shoulder lace corset, a long veil and a light A-line. Our most romantic piece.'),
    ('Кружевные рукава, V-вырез и пышная юбка с длинной фатой. Самая романтичная модель.', 'Кружевной корсет на одно плечо, длинная фата и лёгкий А-силуэт. Самая романтичная модель.'),
    ('Asimmetrik drapirovka, mermaid siluet və üstdən açılan ətək.', 'Çiyindən düşən dantel, bədəni izləyən siluet və yüngül quyruq. Dəniz kənarı üçün.'),
    ('Asymmetric drape, a mermaid line and an over-skirt that opens on top.', 'Off-shoulder lace, a line that follows the body and a light train. Made for the seaside.'),
    ('Асимметричная драпировка, силуэт «русалка» и верхняя юбка.', 'Кружево на открытых плечах, силуэт по фигуре и лёгкий шлейф. Для свадьбы у моря.'),
    ('Qapalı atlas, uzun qollar və katedral quyruq. Saf, təmiz xətt.', 'Dantel pelerin, atlas korset və geniş ətək. Saf, təmiz xətt.'),
    ('Covered satin, long sleeves and a cathedral train. One pure line.', 'A lace capelet, a satin corset and a full skirt. One pure line.'),
    ('Закрытый атлас, длинные рукава и соборный шлейф. Одна чистая линия.', 'Кружевная пелерина, атласный корсет и пышная юбка. Одна чистая линия.'),
    # --- hekayə başlıqları
    ('{id:`story-6`,t:{az:`Sərgidə prova`,en:`A fitting at the expo`,ru:`Примерка на выставке`}}',
     '{id:`story-6`,t:{az:`Showroom-da prova`,en:`A fitting in the showroom`,ru:`Примерка в шоуруме`}}'),
    # --- haqqımızda / atelye iddiaları -> multi-brand, distribütor
    ('Vogue Collection Bakıda öz atelyesi olan gəlinlik butikidir. Modelləri özümüz çizir, öz atelyemizdə tikir və hər paltarı gəlinin öz ölçüsünə uyğunlaşdırırıq.',
     'Ajour Wedding House 2013-dən Bakıda multi-brand gəlinlik evidir. Oksana Mukha, WONA Concept və Ricca Sposa-nın distribütoruyuq: kolleksiyaları Bakıya gətirir, provada sizinlə birlikdə seçirik.'),
    ('Vogue Collection is a bridal boutique in Baku with its own atelier. We draw our own designs, make them in our own workshop and fit every dress to the bride who wears it.',
     'Ajour Wedding House has been a multi-brand bridal house in Baku since 2013. We distribute Oksana Mukha, WONA Concept and Ricca Sposa: we bring their collections to Baku and choose with you at the fitting.'),
    ('Vogue Collection — свадебный бутик в Баку со своим ателье. Мы сами рисуем модели, шьём их в своём ателье и подгоняем каждое платье по фигуре невесты.',
     'Ajour Wedding House — мультибрендовый свадебный дом в Баку с 2013 года. Мы дистрибьютор Oksana Mukha, WONA Concept и Ricca Sposa: привозим их коллекции в Баку и выбираем вместе с вами на примерке.'),
    ('Öz dizayn. Öz atelye.', 'Dünya brendləri. Bir ünvan.'),
    ('Our own designs. Our own atelier.', 'World labels. One address.'),
    ('Свой дизайн. Своё ателье.', 'Мировые бренды. Один адрес.'),
    ('"about.v1t":`Atelye`', '"about.v1t":`Brendlər`'), ('"about.v1t":`Atelier`', '"about.v1t":`Labels`'), ('"about.v1t":`Ателье`', '"about.v1t":`Бренды`'),
    ('>Atelye<', '>Brendlər<'),
    ('Ölçü və düzəlişlər öz atelyemizdə edilir, kənara verilmir.', 'Oksana Mukha, WONA Concept, Ricca Sposa və Ajour Couture bir showroom-da.'),
    ('Measurements and alterations are done in our own atelier, never outsourced.', 'Oksana Mukha, WONA Concept, Ricca Sposa and Ajour Couture in one showroom.'),
    ('Мерки и подгонка делаются в нашем собственном ателье.', 'Oksana Mukha, WONA Concept, Ricca Sposa и Ajour Couture в одном шоуруме.'),
    ('Paltar sizin ölçünüzə görə öz atelyemizdə düzəldilir. Provada nümunə üzərində necə oturacağını görürsüz.',
     'Model sizin ölçünüzə görə sifariş edilir və ya düzəldilir. Provada nümunə üzərində necə oturacağını görürsüz.'),
    ('The dress is altered to your measurements in our own atelier. At the fitting you see how it will sit on a sample.',
     'The dress is ordered or altered to your size. At the fitting you see how it will sit on a sample.'),
    ('Платье подгоняется по вашим меркам в нашем ателье. На примерке вы видите посадку на образце.',
     'Платье заказывается или подгоняется по вашему размеру. На примерке вы видите посадку на образце.'),
    ('Öz atelyemizdə, sizin ölçünüzə görə.', 'Seçdiyiniz model ölçünüzə görə hazırlanır.'),
    ('In our own atelier, to your measurements.', 'The dress you choose is prepared in your size.'),
    ('В нашем ателье, по вашим меркам.', 'Выбранная модель готовится по вашему размеру.'),
    ('Atelyedə ilk düzəliş provası.', 'Showroom-da ilk düzəliş provası.'),
    ('First alteration fitting in the atelier.', 'First alteration fitting in the showroom.'),
    ('Первая примерка с подгонкой в ателье.', 'Первая примерка с подгонкой в шоуруме.'),
    # uc-gece.js
    ('Üçünü bir atelyedə, bir ölçü ilə seçin.', 'Üçünü bir showroom-da, bir ölçü ilə seçin.'),
    ('don ölçünüzə görə atelyedə düzəldilir.', 'don ölçünüzə görə hazırlanır.'),
    ('Üç gecə, bir atelye.', 'Üç gecə, bir showroom.'),
    ('Choose all three in one atelier, with one set of measurements.', 'Choose all three in one showroom, with one set of measurements.'),
    ('the dress is altered to your measurements in our atelier.', 'the dress is prepared to your measurements.'),
    ('Three nights, one atelier.', 'Three nights, one showroom.'),
    ('Выберите все три в одном ателье, по одним меркам.', 'Выберите все три в одном шоуруме, по одним меркам.'),
    ('а платье подгоняют по вашим меркам в нашем ателье.', 'а платье готовят по вашим меркам.'),
    ('Три вечера, одно ателье.', 'Три вечера, один шоурум.'),
    # --- trust / ticker / hero
    ('Vogue Collection · Bakı showroom', 'Ajour Wedding House · 2013-dən'),
    ('Vogue Collection · Baku showroom', 'Ajour Wedding House · since 2013'),
    ('Vogue Collection · шоурум в Баку', 'Ajour Wedding House · с 2013 года'),
    ('Öz atelye, öz dizayn', BRANDS), ('Own atelier, own designs', BRANDS), ('Своё ателье, свой дизайн', BRANDS),
    ('Ölçünüzə görə düzəliş', 'Multi-brand gəlinlik evi'), ('Altered to your size', 'Multi-brand bridal house'),
    ('Подгонка по вашей фигуре', 'Мультибрендовый свадебный дом'),
    ('`Luxury Atelier & Boutique`,`Öz atelye`,`Ölçüyə görə düzəliş`,`Azadlıq 101E`', '`Multi-brand wedding house`,`2013-dən`,`Distribütor`,`%s`' % BRANDS),
    ('`Luxury Atelier & Boutique`,`Own atelier`,`Altered to your size`,`Azadlig 101E`', '`Multi-brand wedding house`,`Since 2013`,`Distributor`,`%s`' % BRANDS),
    ('`Luxury Atelier & Boutique`,`Своё ателье`,`Подгонка по фигуре`,`Азадлыг 101E`', '`Multi-brand wedding house`,`С 2013 года`,`Дистрибьютор`,`%s`' % BRANDS),
    ('Vogue Collection: Bakıda gəlinlik butiki. Öz dizayn, öz atelye, ölçüyə görə düzəliş.',
     'Ajour Wedding House: 2013-dən Bakıda multi-brand gəlinlik evi. Oksana Mukha, WONA Concept, Ricca Sposa.'),
    # --- ünvan (bioda yoxdur): showroom, randevu ilə
    ('Azadlıq prospekti 101E, Bazar Store-un qarşısında.', 'Bakıda showroom. Ünvanı və yol tarifini WhatsApp-da göndəririk.'),
    ('101E Azadlig Avenue, opposite Bazar Store.', 'Our showroom in Baku. We send the address and directions on WhatsApp.'),
    ('Проспект Азадлыг 101E, напротив Bazar Store.', 'Шоурум в Баку. Адрес и маршрут отправим в WhatsApp.'),
    ('>Azadlıq 101E<', '>Bakı<'),
    ('Azadlıq prospekti 101E, Bakı', 'Showroom · randevu ilə, Bakı'), ('101E Azadlig Avenue, Baku', 'Showroom · by appointment, Baku'),
    ('проспект Азадлыг 101E, Баку', 'Шоурум · по записи, Баку'),
    ('Azadlıq prospekti 101E', 'Showroom · randevu ilə'), ('101E Azadlig Avenue', 'Showroom · by appointment'),
    ('проспект Азадлыг 101E', 'Шоурум · по записи'),
    ('Vogue+Collection+Azadliq+prospekti+97g+Baku', 'Ajour+Wedding+House+Baku'),
    # --- izləyici (2026-12-17: 63 768)
    ('27K izləyici', '63K izləyici'), ('27K followers', '63K followers'), ('27K подписчиков', '63K подписчиков'),
    ('followers:`27K`', 'followers:`63K`'), ('`27K`', '`63K`'),
    # --- ad, domen
    ('voguecollection-baku.mehsul-agent.workers.dev', 'ajour-wedding.pages.dev'),
    ('Vogue+Collection', 'Ajour+Wedding+House'),
    ('Vogue Collection', 'Ajour Wedding House'),
    ('voguecollection_baku', 'ajourweddinghouse'),
    ('voguecollection-baku', 'ajour-wedding'),
    ('voguecollection.az', 'ajour-wedding.pages.dev'),
    ('prova-vogue-collection', 'prova-ajour'),
    ('vc-seen', 'aw-seen'),
    # --- əlaqə (bio: WhatsApp)
    ('+994 55 277 56 35', '+994 50 498 99 77'),
    ('994552775635', '994504989977'),
]

TEXT = ('.html', '.js', '.css', '.xml', '.txt', '.webmanifest', '.svg', '.json')

def logo_swap(s):
    s = re.sub(r'(class="lg-cy" d=")[^"]*"', lambda m: m.group(1) + LOGO['vc'] + '"', s)
    s = re.sub(r'(class="lg-word" d=")[^"]*"', lambda m: m.group(1) + LOGO['word'] + '"', s)
    s = re.sub(r'(class="lg-fashion" d=")[^"]*"', lambda m: m.group(1) + LOGO['baku'] + '"', s)
    s = re.sub(r'(\bje=`)M[^`]*`', lambda m: m.group(1) + LOGO['vc'] + '`', s)  # 3D monoqram
    return s

counts = {a: 0 for a, _ in PAIRS}
for f in SITE.rglob('*'):
    if f.suffix not in TEXT or 'three.module' in f.name:
        continue
    s0 = s = f.read_text(encoding='utf-8')
    for a, b in PAIRS:
        n = s.count(a)
        if n:
            counts[a] += n
            s = s.replace(a, b)
    s = logo_swap(s)
    if s != s0:
        f.write_text(s, encoding='utf-8')

missed = [a for a, n in counts.items() if n == 0]
print('dəyişdi:', sum(counts.values()), '| tapılmadı:', len(missed))
for a in missed:
    print('  -', a[:70])

left = re.compile(r'Vogue|voguecoll|101E|Azadl|Азадлыг|Bazar Store|277 56|2775635|27K|atelye|atelier|ателье|Luxury Atelier', re.I)
bad = 0
for f in SITE.rglob('*'):
    if f.suffix in TEXT and 'three.module' not in f.name:
        t = f.read_text(encoding='utf-8')
        for m in left.finditer(t):
            bad += 1
            if bad <= 20:
                print('QALIB:', f.relative_to(SITE), t[max(0, m.start() - 60):m.end() + 60].replace('\n', ' '))
# köhnə loqo path-ləri (Vogue/Cemal) heç yerdə qalmamalıdır: 3D monoqram da daxil
OLD = json.loads((ROOT.parent / 'voguecollection-baku' / 'tools' / 'logo.json').read_text())
for f in SITE.rglob('*'):
    if f.suffix in TEXT and 'three.module' not in f.name:
        t = f.read_text(encoding='utf-8')
        for k in ('vc', 'word', 'baku'):
            if OLD[k][:60] in t:
                bad += 1
                print('KÖHNƏ LOQO:', f.relative_to(SITE), k)
print('qalıq:', bad)
sys.exit(1 if bad else 0)
