# Şablonun şəkil/videolarını @ajourweddinghouse Instagram materialı ilə əvəz edir.
# Mənbə: insta ajourweddinghouse 60  -> Downloads/Yuklemeler/ajourweddinghouse
# İşlətmə: python3 -I tools/media.py   (yalnız media/ və manifest blur/kb dəyərlərini dəyişir)
import base64, json, os, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / 'site'
SRC = pathlib.Path('/mnt/c/Users/User/Downloads/Yuklemeler/ajourweddinghouse')
APP = next((SITE / 'assets').glob('app-*.js'))
TMP = pathlib.Path(tempfile.mkdtemp())
ESRGAN = pathlib.Path.home() / '.venvs/esrgan/bin/python'  # torch CPU venv, bax tools/upscale.py

# id: (mənbə, şaquli kəsim nöqtəsi 0=yuxarı .5=orta 1=aşağı)
# mənbə: 'VIDEOID@saniyə' (videodan kadr) və ya 'SHORTCODE_n' (jpg)
IMG = {
    # 20 gəlinlik: Ajour kampaniya fotoları (jpg) və butik reels kadrları, şablonun siluet datasına yaxın
    'd01-1': ('DbpyxwdDMzS_2', .4), 'd01-2': ('DbpyxwdDMzS_1', .3),
    'd02-1': ('DdWUXfRsIuD_1', .4), 'd02-2': ('DfjmQYwkX_G_5', .4), 'd02-3': ('DfWcbMeRQit@8.4', .35),
    'd03-1': ('DdvryT7kQlH_3', .35), 'd03-2': ('DdvryT7kQlH_1', .3),
    'd04-1': ('Dc2_siOjNfB_2', .4), 'd04-2': ('Dc2_siOjNfB_1', .3),
    'd05-1': ('DbIK2czDMlA_1', .4), 'd05-2': ('DbIK2czDMlA_3', .4),
    'd06-1': ('DcIrjxfjBg8_2', .3), 'd06-2': ('DcIrjxfjBg8_1', .4),
    'd07-1': ('DbfdKLMDAGc_1', .4), 'd07-2': ('DbfdKLMDAGc_2', .3),
    'd08-1': ('DbkpFZvjBrl_1', .4), 'd08-2': ('DbkpFZvjBrl_2', .4), 'd08-3': ('DguLq8ckaL2_2', .4),
    'd09-1': ('DeeT3vCl5Ba_1', .3), 'd09-2': ('DeeT3vCl5Ba_2', .4), 'd09-3': ('DejNzjwNEYz@8.5', .4), 'd09-4': ('DejNzjwNEYz@19.8', .3),
    'd10-1': ('DhDCd1pxDto@2.9', .35), 'd10-2': ('DhDCd1pxDto@14.7', .4), 'd10-3': ('DhDCd1pxDto@20.6', .4),
    'd11-1': ('Dg7JBApxjWy@3.5', .3),
    'd12-1': ('DfjmQYwkX_G_2', .4),
    'd13-1': ('DerWikcl90__1', .4), 'd13-2': ('DerWikcl90__2', .4), 'd13-3': ('DerWikcl90__3', .4), 'd13-4': ('DerWikcl90__4', .4),
    'd14-1': ('DfwUqTmRgBF@10.2', .35), 'd14-2': ('DfwUqTmRgBF@17.1', .35),
    'd15-1': ('DdEKbztqLZU@10.2', .4), 'd15-2': ('DguLq8ckaL2_1', .4),
    'd16-1': ('DdqxoogiqUV_1', .4),
    'd17-1': ('DcvLAvHjD_Q_1', .4), 'd17-2': ('DcvLAvHjD_Q_2', .4),
    'd18-1': ('Df9PZgsRyS3@10.3', .35),
    'd19-1': ('Db6SzBqOj5A@16.1', .4), 'd19-2': ('Db6SzBqOj5A@11.5', .3),
    'd20-1': ('DdOFYSWCbU_@1.7', .35),
    # real gəlinlər (toy günü çəkilişləri)
    'b01': ('DeRHlr9EaX2_1', .4), 'b20': ('DeRHlr9EaX2_10', .4), 'b21': ('DeRHlr9EaX2_3', .4),
    'b24': ('DeRHlr9EaX2_4', .4), 'b25': ('DeRHlr9EaX2_6', .4), 'b26': ('DfJntfrEVS3_1', .4),
    'b27': ('DfJntfrEVS3_10', .4), 'b30': ('DfJntfrEVS3_6', .4), 'b31': ('DfJntfrEVS3_8', .4),
    'b34': ('DgFTN3rx2xj_1', .3), 'b36': ('Dc_viQPsoW7@24.5', .4), 'b37': ('DdWvuS3z7sT@15.4', .3),
    'b93': ('DfJntfrEVS3_9', .3), 'b94': ('DfJntfrEVS3_7', .3), 'b95': ('DeRHlr9EaX2_5', .3),
    'b96': ('DeRHlr9EaX2_9', .5), 'b97': ('DfJntfrEVS3_2', .4), 'b99': ('Dc_viQPsoW7@4.9', .4),
    'b100': ('Dd--06fRnKZ@3.9', .3), 'b102': ('DfJntfrEVS3_4', .4), 'b103': ('DeRHlr9EaX2_8', .4),
    'b104': ('Dc6RygPBbm1@9.3', .5),
    # butik, Vyana sərgisi, eskiz, prova
    'e57': ('DguLq8ckaL2_3', .5), 'e59': ('DcgEGI_MQCL@12.7', .4), 'e61': ('DdEKbztqLZU@3.4', .4),
    'e62': ('Dd3MPW-Nv1g@12.1', .4), 'e63': ('Dd3MPW-Nv1g@7.3', .4), 'e65': ('DguLq8ckaL2_4@1.0', .4),
    'e68': ('DfcN0oLxhBY@3.0', .3), 'e72': ('DfcN0oLxhBY@14.9', .4), 'e74': ('DdEKbztqLZU@17.0', .4),
    'e75': ('Dgr4l2KNwV8@17.0', .4), 'e76': ('Dgr4l2KNwV8@5.7', .4), 'e77': ('DcbBEFUsSsB@11.8', .4),
    'e82': ('De69C9DN4jD@9.0', .4), 'e83': ('DgkPw0ZtUxI@2.5', .4), 'e84': ('DcSznvgML3g@8.5', .4),
    'e85': ('DcgEGI_MQCL@7.6', .4), 'e89': ('DcSznvgML3g@1.2', .4),
    # kasting sualı: Saray zalı = teatr səhnəsində gəlin; hamısı Ajour-un öz kadrları
    'q-palace': ('DgchgNXuqHj@2.2', .4),
    'q-restaurant': ('Dc_viQPsoW7@24.5', .4),
    'q-outdoor': ('DfwUqTmRgBF@3.4', .35),
    'q-family': ('Dd--06fRnKZ@2.4', .35),
    # Üç gecə: nişan / xına / toy
    'g-nisan': ('DeJbNVLRrdz@1.7', .3), 'g-nisan2': ('DdOFYSWCbU_@5.2', .3),
    'g-xina': ('DbIK2czDMlA_2', .3), 'g-xina2': ('De_b6BuxdNu@3.5', .3),
    'g-toy': ('DeRHlr9EaX2_2', .4), 'g-toy2': ('DfJntfrEVS3_8', .3),
    's00': ('DbVHwhwjJUH_1', .3), 's35': ('DbVHwhwjJUH_2', .3), 's58': ('Db5LrTBDBFa_1', .4),
    's60': ('Db5LrTBDBFa_2', .3), 's64': ('Db5LrTBDBFa_3', .4), 's98': ('DcIrjxfjBg8_3', .4),
}
# id: (video, başlanğıc, müddət)
VID = {
    'hero': ('DfwUqTmRgBF', 0, 9), 'showroom': ('DcgEGI_MQCL', 0, 12),
    'story-1': ('DcgEGI_MQCL', 6, 14), 'story-2': ('Dd--06fRnKZ', 0, 16), 'story-3': ('Dc_viQPsoW7', 18, 20),
    'story-4': ('DejNzjwNEYz', 0, 20), 'story-5': ('DfWcbMeRQit', 0, 16), 'story-6': ('Deyzo_XxSTU', 0, 16),
    'story-7': ('Dg7JBApxjWy', 0, 18),
}
POSTER_AT = {}


def run(*a):
    subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def src_file(code):
    if code.startswith('stock:'):  # tools/stock/: Pexels lisenziyalı şəkillər (pulsuz, müəllif adı tələb olunmur)
        return ROOT / 'tools' / 'stock' / code[6:]
    hits = sorted(SRC.glob(f'*_{code}.*')) or sorted(SRC.glob(f'*_{code}_1.mp4'))
    if not hits:
        sys.exit(f'mənbə tapılmadı: {code}')
    return hits[0]


def sharpest(path, t, win=.3):
    # verilən anın ±win saniyəsində hərəkət bulanıqlığı ən az olan kadrı seçir (ffmpeg blurdetect)
    s = max(0, t - win)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{s:.3f}', '-t', f'{2 * win:.3f}', '-i', str(path),
                        '-vf', 'blurdetect,metadata=print:file=-', '-f', 'null', '-'],
                       capture_output=True, text=True, check=True).stdout
    best, bt = None, t
    for m in re.finditer(r'pts_time:([\d.]+)\s+lavfi\.blur=([\d.]+)', r):
        pt, b = float(m.group(1)), float(m.group(2))
        if best is None or b < best:
            best, bt = b, s + pt
    return bt


def frame(spec):
    out = TMP / (re.sub(r'[^A-Za-z0-9_.-]', '_', spec) + '.png')
    if out.exists():
        return out
    if '@' in spec:
        vid, t = spec.split('@')
        t = sharpest(src_file(vid), float(t))
        run('ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', str(src_file(vid)), '-frames:v', '1', str(out))
    else:
        run('ffmpeg', '-v', 'error', '-y', '-i', str(src_file(spec)), str(out))  # foto və ya stock:fayl
    return out


def blur(png_or_webp, aspect):
    out = TMP / 'blur.webp'
    h = max(1, round(16 / aspect))
    run('ffmpeg', '-v', 'error', '-y', '-i', str(png_or_webp), '-vf', f'scale=16:{h}', '-quality', '40', str(out))
    return 'data:image/webp;base64,' + base64.b64encode(out.read_bytes()).decode()


app = APP.read_text(encoding='utf-8')
manifest = {m.group(1): (int(m.group(2)), int(m.group(3)), m.group(4))
            for m in re.finditer(r'"([a-z0-9-]+)":\{"w":(\d+),"h":(\d+),"sizes":\[[^\]]*\],"blur":"([^"]+)"', app)}
missing = [k for k in IMG if k not in manifest]
assert not missing, f'manifestdə yoxdur: {missing}'

ONLY = set(sys.argv[1:])  # boşdursa hamısı; verilsə yalnız bu şəkillər, video yox; 'video' = yalnız videolar
if ONLY == {'video'}:
    IMG = {}
else:
    IMG = {k: v for k, v in IMG.items() if not ONLY or k in ONLY}
    if ONLY:
        VID = {}
swap = {}  # köhnə blur -> yeni blur (HTML-də də təkrarlanır)
for key, (spec, oy) in IMG.items():
    w, h, old_blur = manifest[key]
    aspect = w / h
    src = frame(spec)
    # şablonun nisbətinə kəs: əvvəl genişlik, lazım olsa hündürlük
    vf = (f"crop='min(iw,ih*{aspect})':'min(ih,iw/{aspect})':"
          f"'(iw-min(iw,ih*{aspect}))/2':'(ih-min(ih,iw/{aspect}))*{oy}'")
    crop, up = TMP / f'{key}-crop.png', TMP / f'{key}-up.png'
    run('ffmpeg', '-v', 'error', '-y', '-i', str(src), '-vf', vf, str(crop))
    if os.environ.get('NO_UPSCALE'):  # sürətli keçid: upscale-siz, sonra yalnız şəkilləri yenidən işlət
        up = crop
    else:
        run(str(ESRGAN), str(ROOT / 'tools' / 'upscale.py'), str(crop), str(up))  # 4x Real-ESRGAN, sonra lanczos ilə kiçildilir
    for size in (480, 900, 1400):
        dst = SITE / 'media' / 'img' / f'{key}-{size}.webp'
        assert dst.exists(), dst
        run('ffmpeg', '-v', 'error', '-y', '-i', str(up), '-vf', f"scale='min({size},iw)':-2:flags=lanczos",
            '-quality', '88', str(dst))
    crop.unlink(); up.unlink(missing_ok=True)  # 4x PNG ~30 MB: /tmp tmpfs (2 GB) dolmasın
    swap[old_blur] = blur(SITE / 'media' / 'img' / f'{key}-480.webp', aspect)
    print('img', key, '<-', spec)

for key, (vid, start, dur) in VID.items():
    dst = SITE / 'media' / 'video' / f'{key}.mp4'
    # tam ekran videolar 1080p, story kartları 720p; bitreyt tavanı səhifəni yüngül saxlayır
    W, H, cap = (1080, 1920, '4M') if key in ('hero', 'showroom') else (720, 1280, '2500k')
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(start), '-t', str(dur), '-i', str(src_file(vid)),
        '-vf', f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},hqdn3d=1.5:1.5:4:4,unsharp=5:5:0.7:5:5:0,fps=30',
        '-c:v', 'libx264', '-profile:v', 'high', '-crf', '20', '-maxrate', cap, '-bufsize', '8M', '-preset', 'slow', '-pix_fmt', 'yuv420p',
        '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart', str(dst))
    poster = SITE / 'media' / 'video' / f'{key}.webp'
    run('ffmpeg', '-v', 'error', '-y', '-ss', POSTER_AT.get(key, '0.5'), '-i', str(dst), '-frames:v', '1', '-quality', '86', str(poster))
    m = re.search(r'%s:\{src:`/media/video/%s\.mp4`,poster:`[^`]*`,blur:`([^`]+)`,kb:(\d+)\}' % (re.escape(key) if '-' not in key else f'"{key}"', key), app)
    assert m, f'video manifest tapılmadı: {key}'
    swap[m.group(1)] = blur(poster, 9 / 16)
    kb = dst.stat().st_size // 1024
    app = app.replace(m.group(0), m.group(0).replace(f'kb:{m.group(2)}}}', f'kb:{kb}}}'))
    print('vid', key, '<-', vid, f'{kb}kb')

APP.write_text(app, encoding='utf-8')
n = 0
for f in SITE.rglob('*'):
    if f.suffix in ('.html', '.js', '.css'):
        s0 = s = f.read_text(encoding='utf-8')
        for a, b in swap.items():
            s = s.replace(a, b)
        if s != s0:
            n += 1
            f.write_text(s, encoding='utf-8')
print('blur yeniləndi, fayl:', n)
