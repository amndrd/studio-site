# La planche de la descente D, le mélange demandé le 09/12 (scène 1, l'entrée du métro) : la pente douce de B, courte, puis le
# large escalier de A, sous un plafond qui descend doucement. La référence, A et D par la caméra de la référence ; la coupe en
# long de A et de D ; les vues du haut et du bas ; la question.
# Écrit ville/scenes/1-entree-du-metro/pages/29-descente-melange.html et l'exporte en PNG avec hero/synthese/export.mjs.
# usage : python3 ville/outils/page_descente_melange.py [échelle]
import html, math, subprocess, sys, types
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

# le profil des variantes, tiré du kit lui-même (sans Blender : ses modules sont remplacés par des coquilles vides)
for m in ('bpy', 'bmesh', 'mathutils', 'murs', 'panneaux'): sys.modules[m] = types.ModuleType(m)
sys.modules['mathutils'].Vector = lambda *a: a
sys.modules['murs'].XG, sys.modules['murs'].XD = -2.92, 3.29
sys.path.insert(0, str(RACINE / 'ville/outils/blender'))
import descente

REN = '../rendus/29-descente-melange'
Z = (190, 55, 570, 245)                                    # derrière les portiques, en pixels de la référence (736 × 345)
def zone(im, taille):
    k = im.size[0] / 736
    return im.crop(tuple(round(c * k) for c in Z)).resize(taille, Image.LANCZOS)
zone(Image.open(SCENE / 'rendus/29-descente-melange/d-camera.png').convert('RGB'), (1180, 590)).save(SCENE / 'rendus/29-descente-melange/d-entree.png')

# la coupe en long : le sol (les marches), le plafond, pour A (gris) et D (noir) ; 1 m = K px
K, Y0P, Z0P = 72, 15.0, 3.6
W, H = 1820, 700
def px(y, z): return (40 + (y - Y0P) * K, 40 + (Z0P - z) * K)
def ligne(pts, cls):
    return f'<polyline class="{cls}" fill="none" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in (px(*p) for p in pts))}"/>'
def sol(P):
    pts = []
    for ya, yb, za, zb in P.morceaux():
        if pts and abs(pts[-1][1] - za) > 1e-6: pts.append((ya, za))
        pts += [(ya, za), (yb, zb)]
    return pts
svg = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
       '<style>.a{stroke:#A8A8A8;stroke-width:2;stroke-dasharray:6 4}.d{stroke:#111;stroke-width:2.5}.lp{stroke:#E0A11B;stroke-width:5}'
       '.g{stroke:#E6E6E6;stroke-width:1}.t{fill:#111;font-size:15px;font-family:Inter,sans-serif}.s{fill:#6B6B6B;font-size:13px;font-family:Inter,sans-serif}</style>']
for z in range(-5, 4):                                     # la grille : un trait par mètre
    x0, y_ = px(Y0P, z); x1, _ = px(Y0P + 24, z)
    svg.append(f'<line class="g" x1="{x0}" y1="{y_}" x2="{x1}" y2="{y_}"/><text class="s" x="6" y="{y_ + 4}">{z} m</text>')
for y in range(16, 39, 2):
    x_, y0_ = px(y, Z0P); _, y1_ = px(y, -5.6)
    svg.append(f'<line class="g" x1="{x_}" y1="{y0_}" x2="{x_}" y2="{y1_}"/><text class="s" x="{x_ - 8}" y="{H - 8}">{y}</text>')
infos = {}
for var, cls in (('A', 'a'), ('D', 'd')):
    cf = descente.config(var); P = cf['P']; pl = descente.plafond_de(cf)
    svg.append(ligne(sol(P), cls)); svg.append(ligne(pl, cls))
    svg.append(ligne([(P.y, P.z), (P.y, pl[-1][1])], cls))
    infos[var] = (P, pl)
    if var == 'D':                                         # les réglettes de D
        y, pas, _ = cf['reglettes']
        while y < pl[-1][0] - 0.5:
            z = descente.interp(pl, y); a, b = px(y - 0.08, z - 0.03), px(y + 0.08, z - 0.03)
            svg.append(f'<line class="lp" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>'); y += pas
# les légendes
PA, plA = infos['A']; PD, plD = infos['D']
pente = lambda p, q: math.degrees(math.atan2(p[1] - q[1], q[0] - p[0]))
xa, ya_ = px(22.0, descente.interp(plA, 22.0)); xd, yd_ = px(27.0, descente.interp(plD, 27.0))
svg.append(f'<text class="t" x="{xa + 14}" y="{ya_ - 10}" style="fill:#8A8A8A">A : le plafond suit l\'escalier ({pente(plA[1], plA[2]):.0f}°)</text>')
svg.append(f'<text class="t" x="{xd + 14}" y="{yd_ - 12}">D : il suit la rampe, puis descend à {pente(plD[2], plD[3]):.0f}°</text>')
xr, yr = px(19.1, 0.15)
svg.append(f'<text class="t" x="{xr - 70}" y="{yr + 30}">la rampe, 5 m à 8 %</text>')
x0, y0_ = px(16.0, 3.3)
svg.append(f'<text class="s" x="{x0}" y="{y0_}">les portiques ↓ (y = 13,9 à 15,35)</text>')
svg.append('</svg>')
coupe = '\n'.join(svg)

def fr(x, n=1): return f'{x:.{n}f}'.replace('.', ',')
def fig(src, w, cap):
    return f'<figure><img src="{e(src)}" style="width:{w}px"><figcaption class="cap" style="width:{w}px">{e(cap)}</figcaption></figure>'
haut_bas = round(plD[-1][1] - PD.z, 2)
page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · la descente D, le mélange</div>
  <div class="snote">09/12/2026 · la pente douce de B, courte, puis le large escalier de A et ses matières · avec la caméra de surveillance retenue · rendu animé</div>
  <div class="txt">Comme demandé : après les portiques, une rampe douce de 5 m (8 %, 40 cm plus bas), un palier, puis les deux volées du large escalier de A (14 marches chacune). Le plafond suit d'abord la rampe, puis descend à 14° au lieu des {pente(plA[1], plA[2]):.0f}° de A : il ne plonge plus avec les marches. La descente fait {fr(PD.y - 16)} m de long ({fr(PA.y - 16)} m pour A), et le bas devient un hall plus haut ({fr(haut_bas, 2)} m sous plafond) ; les panneaux y restent à hauteur d'yeux, suspendus à des tiges. Les réglettes sont plus espacées (tous les 2,40 m) et plus fortes. Sans jaune, comme A.</div>
  <div class="txt">Par la caméra de la référence, sous le panneau Exit 4, les réglettes de D tombent à 124, 137, 155, 171, 183 et 194 px (sur 345 de haut), celles de la référence à 134, 152, 169, 185 et 197 : à une réglette près en haut, la même descente douce. La référence a bien une pente douce.</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-descente.png', 590, "La référence.")}
    {fig('../rendus/27-descente/a-entree.png', 590, "A : les réglettes plongent avec l'escalier.")}
    {fig(f'{REN}/d-entree.png', 590, "D : elles descendent doucement, avec la rampe.")}
  </div>
  <div class="txt">La coupe en long : A en pointillés gris, D en noir, ses réglettes en orange (y : la distance depuis la façade, z : la hauteur, en mètres).</div>
  {coupe}
</section>
<section>
  <div class="stitle">D en images</div>
  {fig(f'{REN}/d-camera.png', 1820, "Par la caméra de la référence (la caméra de surveillance en haut à gauche de l'entrée).")}
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/d-descente.png', 898, "En haut, juste après les portiques : la rampe, puis l'escalier qui plonge au bout.")}
    {fig(f'{REN}/d-descente-bas.png', 898, "En bas, tourné vers la sortie : l'escalier, la rampe tout en haut, « Exit 4 » au-dessus de la dernière marche.")}
  </div>
</section>
<section>
  <div class="stitle">La question</div>
  <ol class="z">
    <li><b>1</b>On retient D ? Ou plus court encore (la rampe à 4 m), ou le plafond un peu plus pentu pour un bas moins haut ?</li>
  </ol>
</section>
</body></html>'''

out = SCENE / 'pages/29-descente-melange.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
