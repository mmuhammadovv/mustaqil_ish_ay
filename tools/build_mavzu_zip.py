# Har bir mavzu uchun 15 ta oʻyinni BITTA mustaqil HTML fayl qilib yigʻadi (CSS, JS, savollar, rasmlar ichida — internetsiz).
# Tuzilma: <chiqish>/Muxamadov Muhammadali 1-1DI/<N>-mavzu/{seminar slaydi, "Tavakkal N-mavzu.html", ...} va zip.
# Ishlatish: python3 tools/build_mavzu_zip.py <seminar_slaydlar_papkasi> <chiqish_papkasi>
import base64, io, json, os, re, shutil, sys, zipfile
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OY = os.path.join(ROOT, "oyinlar")
SEM, OUT = sys.argv[1], sys.argv[2]
TOP = "Muxamadov Muhammadali 1-1DI"
GAMES = ["tavakkal", "hududlar", "svetofor", "zinapoya", "arqon", "konvert", "afsona", "minora", "oldin", "labirint", "harf", "karvon", "taxmin", "viselitsa", "juftlik"]
# Seminar raqami → savollar kaliti. 1-seminar = 1-mavzu (ildizlar); 2- va 3-seminar ikkalasi «Mustaqillik arafasi» (tarix3).
MAP = {1: "1", 2: "3", 3: "3", 4: "4", 5: "5", 6: "6", 7: "7", 8: "8", 9: "9", 10: "10", 11: "11", 12: "12"}

read = lambda p: open(p, encoding="utf-8").read()
boot, core, css = read(f"{OY}/assets/boot.js"), read(f"{OY}/assets/core.js"), read(f"{OY}/assets/theme.css")
fav = "data:image/svg+xml;base64," + base64.b64encode(open(f"{ROOT}/favicon.svg", "rb").read()).decode()

_img = {}
def img(name):  # rasmni kichraytirib data URI qilish (fayl hajmi kichik boʻlsin)
    if name not in _img:
        im = Image.open(f"{OY}/assets/rasm/{name}.webp")
        mw = 1400 if name == "registon" else 520
        if im.width > mw: im = im.resize((mw, round(im.height * mw / im.width)), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, "WEBP", quality=72, method=6)
        _img[name] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
    return _img[name]

decor = {}
for m in re.finditer(r'^\s{4}(\w+): \[(.*)\],?$', core[core.index("const DECOR"):core.index("function scene")], re.M):
    decor[m.group(1)] = sorted(set(re.findall(r'\["(\w+)"', m.group(2))))

def build(g, n, key):  # n — yorliq: "2-mavzu" yoki "Mustaqil ish"; key — "3" yoki "bmt"
    dk = "tarix" if key == "bmt" else "tarix" + key
    h = read(f"{OY}/{g}.html")
    title = re.search(r"<title>(.*?)</title>", h).group(1)
    b = boot.replace('f = q.get("fan"), m = q.get("mavzu")', f'f = "tarix", m = "{key}"')
    c = core.replace(core[core.index("const MAVZULAR"):core.index("\n", core.index("const MAVZULAR"))],
                     (f'const MAVZULAR = {{ tarix: [{{ k: "bmt", key: "tarix", q: "{n}" }}] }};' if key == "bmt" else f'const MAVZULAR = {{ tarix: [{{ k: "bmt", key: "tarix", q: "" }}, {{ k: "{key}", key: "{dk}", q: "{n}" }}] }};'))
    c = re.sub(r'const menu = [^;]+;', 'const menu = "#";', c)
    c = c.replace('const page = (location.pathname.split("/").pop() || "").replace(".html", "");', f'const page = "{g}";')
    c = c.replace('<a class="brand" href="../index.html" title="Bosh sahifa"><img src="../favicon.svg"', f'<a class="brand" href="#" title=""><img src="{fav}"')
    c = c.replace("${ASSET}rasm/registon.webp", "${window.__IMG.registon}").replace("${ASSET}rasm/${img}.webp", "${window.__IMG[img]}")
    imgs = {k: img(k) for k in ["registon"] + decor.get(g, decor["svetofor"])}
    data = "".join(f"<script>\n{read(f'{OY}/savollar/{f}.js')}\n</script>\n" for f in dict.fromkeys([dk, "tarix-qoshimcha", f"{dk}-qoshimcha"]))
    if key != "bmt": data += f'<script>FANLAR.{dk}.mavzu = FANLAR.{dk}.mavzu.replace(/^\\d+-mavzu/, "{n}");</script>\n'
    h = h.replace('<link rel="icon" type="image/svg+xml" href="../favicon.svg">', f'<link rel="icon" type="image/svg+xml" href="{fav}">')
    h = h.replace("<title>" + title + "</title>", f"<title>{title} — {n}</title>")
    h = h.replace('<script src="assets/boot.js"></script>', f"<script>\n{b}\n</script>")
    h = h.replace('<link rel="stylesheet" href="assets/theme.css">', f"<style>\n{css}\n.top a.ib[href='#'], a.btn[href='#'] {{ display: none !important; }} a.brand[href='#'] {{ pointer-events: none; }}\n</style>")
    h = re.sub(r'<script src="savollar/[^"]+"></script>\n', "", h)
    h = h.replace('<script src="assets/core.js"></script>', f"<script>window.__IMG = {json.dumps(imgs)};</script>\n{data}<script>\n{c}\n</script>")
    assert 'src="assets/' not in h and 'src="savollar/' not in h, g
    return title, h

def games(d, n, key):
    for g in GAMES:
        title, h = build(g, n, key)
        fn = title.replace("?", "").replace(",", "").strip() + f" {n}.html"
        open(os.path.join(d, fn), "w", encoding="utf-8").write(h)

root = os.path.join(OUT, TOP)
shutil.rmtree(root, ignore_errors=True)
sems = {int(re.search(r"(\d+)-seminar", f).group(1)): f for f in os.listdir(SEM) if re.search(r"\d+-seminar\.(pptx|pdf)$", f)}
for n, key in MAP.items():
    d = os.path.join(root, f"{n}-mavzu"); os.makedirs(d)
    if n in sems: shutil.copy(os.path.join(SEM, sems[n]), d)
    games(d, f"{n}-mavzu", key)
# Mustaqil ish (BMT mavzusi): oʻyinlar + daftar uchun matn + himoya taqdimoti
d = os.path.join(root, "Mustaqil ish"); os.makedirs(d)
games(d, "Mustaqil ish", "bmt")
for f in ["Tarix_mustaqil_ish.html", "BMT_himoya_chizilgan.pptx"]:
    shutil.copy(os.path.join(ROOT, "alohida", f), d)
zp = os.path.join(OUT, TOP + ".zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for dp, _, fs in os.walk(root):
        for f in sorted(fs):
            p = os.path.join(dp, f); z.write(p, os.path.relpath(p, OUT))
print("Tayyor:", zp, round(os.path.getsize(zp) / 1e6, 1), "MB")
