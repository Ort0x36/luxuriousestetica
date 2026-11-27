"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
LOGO = (HERE / "logo-full.svg").read_text(encoding="utf-8")
STAR = '<svg viewBox="0 0 24 24" width="22" height="22" fill="#1D1A18"><path d="M12 2.5l2.9 6.2 6.6.7-5 4.5 1.4 6.6L12 17.1l-5.9 3.4 1.4-6.6-5-4.5 6.6-.7z"/></svg>' * 5
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Plus+Jakarta+Sans:wght@500;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#F7F2EC;color:#2A2220;font-family:'Plus Jakarta Sans'}}
.l{{position:absolute;left:64px;top:40px;width:560px}}
.logo{{width:190px;color:#1D1A18}} .logo svg{{width:100%;height:auto;display:block}}
h1{{font:400 56px/1 'Instrument Serif';margin-top:24px;letter-spacing:-.01em}}
h1 em{{font-style:italic;color:#9C5F55}}
.sub{{font:600 15px/1 'Plus Jakarta Sans';letter-spacing:.14em;text-transform:uppercase;color:#6E6760;margin-top:22px}}
.voto{{display:flex;align-items:center;gap:14px;margin-top:26px}}
.voto b{{display:grid;place-items:center;width:62px;height:62px;border-radius:50%;background:#2A2220;color:#FDFBF8;font:400 30px/1 'Instrument Serif'}} .voto small{{display:block;font:500 15px/1 'Plus Jakarta Sans';letter-spacing:.02em;text-transform:uppercase;color:#6E6760;margin-top:6px}}
.r{{position:absolute;right:56px;top:40px;width:400px;height:550px;overflow:hidden;clip-path:path('M200 0C320 0 400 110 400 242V495C400 525 375 550 345 550H55C25 550 0 525 0 495V242C0 110 80 0 200 0Z')}}
.r img{{width:100%;height:100%;object-fit:cover;object-position:55% 50%}}
.tag{{position:absolute;left:24px;bottom:22px;background:#FDFBF8;border-radius:14px;padding:10px 14px;font:400 24px/1.1 'Instrument Serif'}}
.tag span{{display:block;font:600 11px/1.3 'Plus Jakarta Sans';letter-spacing:.12em;text-transform:uppercase;color:#76665F}}
</style></head><body>
<div class="l"><div class="logo">{LOGO}</div>
<h1>Unghie lucide, curate, <em>fatte per durare.</em></h1>
<p class="sub">Nail artist a Termoli &nbsp;/&nbsp; Via Corsica 66D</p>
<div class="voto"><b>5,0</b><div><div>{STAR}</div><small>30 recensioni su Google</small></div></div></div>
<div class="r"><img src="{IMG}/latte-lungo.jpg"><div class="tag"><span>Semipermanente rinforzato</span>Milky White</div></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
