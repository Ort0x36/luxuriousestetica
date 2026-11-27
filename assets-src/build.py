"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://luxuriousestetica.vercel.app/"
OG_VER = 2
PREVIEW = True   # noindex enquanto for prévia

# Logo redesenhado em vetor a partir da arte original (docs/fb/img1.jpg) por logo_trace.py.
# Comparação lado a lado: docs/logo-comparacao.png
MARCA = (HERE / "logo-mono.svg").read_text(encoding="utf-8").strip()      # só o monograma LE com a barra
COMPLETO = (HERE / "logo-full.svg").read_text(encoding="utf-8").strip()   # monograma + LUXURIOUS ESTETICA + arco
ANEL = (HERE / "logo-anel.svg").read_text(encoding="utf-8").strip()       # só o arco e o texto, quadro 960x959

I = {
 "MARCA": MARCA,
 "COMPLETO": COMPLETO,
 "OROLOGIO": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "ACCESSO": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="4.5" r="1.6"/><path d="M11 8v6h5l2 5M11 11h5"/><path d="M8.5 11.5a5 5 0 1 0 7 6"/></svg>',
 "STELLE": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5l2.9 6.2 6.6.7-5 4.5 1.4 6.6L12 17.1l-5.9 3.4 1.4-6.6-5-4.5 6.6-.7z"/></svg>' * 5,
 "ANEL": ANEL,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
import re
_vb = re.search(r'viewBox="([\d. -]+)"', MARCA).group(1).split(); _d = re.search(r' d="([^"]+)"', MARCA).group(1)
_x, _y, _w, _h = map(float, _vb); _s = max(_w, _h) * 1.25; _cx, _cy = _x + _w / 2, _y + _h / 2
(SITE_DIR / "favicon.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{_cx-_s/2:.0f} {_cy-_s/2:.0f} {_s:.0f} {_s:.0f}">'
    f'<circle cx="{_cx:.0f}" cy="{_cy:.0f}" r="{_s/2:.0f}" fill="#F5F0E8"/><path fill="#1D1A18" fill-rule="evenodd" d="{_d}"/></svg>', encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(COMPLETO.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" color="#1D1A18" ', 1), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
