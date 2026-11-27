"""Redesenho do logo da Luxurious Estetica em vetor a partir da arte original (docs/fb/img1.jpg, 960 px).
Traçado com potrace (pacote potracer) sobre a imagem ampliada 4x e suavizada. O arco original é levemente
oval, por isso é traçado também (não trocamos por um círculo perfeito).
Gera: logo-full.svg (monograma, texto em arco e arco) e logo-mono.svg (só o LE com a barra)."""
import pathlib, numpy as np, potrace
from PIL import Image, ImageFilter
HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent.parent / "docs" / "fb" / "img1.jpg"
K = 4
im = Image.open(SRC).convert("L")
W0, H0 = im.size
big = im.resize((W0 * K, H0 * K), Image.LANCZOS).filter(ImageFilter.GaussianBlur(K * 0.5))
a = np.array(big) < 128
a[:14 * K] = a[-14 * K:] = False; a[:, :10 * K] = a[:, -10 * K:] = False   # moldura cinza da imagem
CX, CY = 500 * K, 490 * K

def tracar(mask):
    # o potracer traça o "branco": passamos a máscara invertida
    pl = potrace.Bitmap(~mask).trace(turdsize=12 * K, alphamax=1.0, opticurve=True, opttolerance=0.25)
    d = []
    for cu in pl:
        s = cu.start_point
        if s.x == 0 or s.y == 0: pass
        d.append(f"M{s.x/K:.1f} {s.y/K:.1f}")
        for seg in cu.segments:
            e = seg.end_point
            if seg.is_corner:
                d.append(f"L{seg.c.x/K:.1f} {seg.c.y/K:.1f}L{e.x/K:.1f} {e.y/K:.1f}")
            else:
                d.append(f"C{seg.c1.x/K:.1f} {seg.c1.y/K:.1f} {seg.c2.x/K:.1f} {seg.c2.y/K:.1f} {e.x/K:.1f} {e.y/K:.1f}")
        d.append("Z")
    return "".join(d)

ys, xs = np.nonzero(a)
dist = np.hypot(xs - CX, ys - CY)
dentro = dist < 290 * K
mono = np.zeros_like(a); mono[ys[dentro], xs[dentro]] = True
resto = np.zeros_like(a); resto[ys[~dentro], xs[~dentro]] = True
P_MONO, P_RESTO = tracar(mono), tracar(resto)
# remove o contorno da imagem inteira que o potrace devolve (começa na borda)
def limpa(p):
    partes = p.split("M")[1:]
    return "".join("M" + q for q in partes if not q.startswith(("0.0 ", f"{W0}.0 ")) and " 0.0" not in q.split("C")[0].split("L")[0][:12])
P_MONO, P_RESTO = limpa(P_MONO), limpa(P_RESTO)
x_min, x_max, y_min, y_max = xs.min() / K, xs.max() / K, ys.min() / K, ys.max() / K
pad = 4
vb = f"{x_min-pad:.0f} {y_min-pad:.0f} {x_max-x_min+2*pad:.0f} {y_max-y_min+2*pad:.0f}"
full = (f'<svg viewBox="{vb}" role="img" aria-label="Luxurious Estetica"><path fill="currentColor" fill-rule="evenodd" d="{P_RESTO}{P_MONO}"/></svg>')
my, mx = np.nonzero(mono)
mvb = f"{mx.min()/K-3:.0f} {my.min()/K-3:.0f} {(mx.max()-mx.min())/K+6:.0f} {(my.max()-my.min())/K+6:.0f}"
monosvg = f'<svg viewBox="{mvb}" role="img" aria-label="LE"><path fill="currentColor" fill-rule="evenodd" d="{P_MONO}"/></svg>'
(HERE / "logo-full.svg").write_text(full); (HERE / "logo-mono.svg").write_text(monosvg)
print("viewBox", vb, "| mono", mvb, "| bytes", len(full), len(monosvg))

# anel: só o arco e o texto, no quadro inteiro da arte (para emoldurar uma foto redonda no centro)
anel = (f'<svg viewBox="0 0 {W0} {H0}" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{P_RESTO}"/></svg>')
(HERE / "logo-anel.svg").write_text(anel)
# raio interno livre (do centro até o texto/arco mais próximo)
print("raio livre", round(dist[~dentro].min() / K, 1), "centro", CX / K, CY / K)
