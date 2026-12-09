# La planche de la scène 5, le quai du métro (référence 16) : la caméra retrouvée, les volumes en gris, le plan et la coupe.
# Écrit ville/scenes/5-quai-du-metro/pages/1-volumes.html et l'exporte en PNG avec hero/synthese/export.mjs.
# usage : python3 ville/outils/page_quai_volumes.py [échelle]
import html, math, subprocess, sys, types
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/5-quai-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)
def fr(x, n=1): return f'{x:.{n}f}'.replace('.', ',')

# la géométrie, tirée du kit lui-même (sans Blender : ses modules sont remplacés par des coquilles vides)
for m in ('bpy', 'bmesh', 'mathutils', 'murs', 'panneaux'): sys.modules[m] = types.ModuleType(m)
sys.modules['mathutils'].Vector = lambda *a: a
sys.modules['murs'].XG, sys.modules['murs'].XD = -2.92, 3.29
sys.path.insert(0, str(RACINE / 'ville/outils/blender'))
import descente, quai
g = quai.geometrie(); XG, XD = descente.XG, descente.XD
Y_FIN, Z, XE, XT, XF, YE, ZR, XP = (g[k] for k in ('Y_FIN', 'Z', 'XE', 'XT', 'XF', 'YE', 'ZR', 'XP'))
CR = quai.CAMERA_REF

# ── le plan : y de gauche à droite (de la rue vers le fond du quai), x de haut (le mur) en bas (la voie) ──
K = 16.5; Y0P, X0P = 12.0, -4.6
W, H = round((YE + 14 - Y0P) * K) + 40, round((XF + 1.6 - X0P) * K) + 70
def P(y, x): return (20 + (y - Y0P) * K, 30 + (x - X0P) * K)
def rect(y0, y1, x0, x1, cls):
    a, b = P(y0, x0), P(y1, x1)
    return f'<rect class="{cls}" x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}"/>'
def ligne(pts, cls):
    return f'<polyline class="{cls}" fill="none" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in (P(*p) for p in pts))}"/>'
def texte(y, x, t, cls='t', ancre='start'):
    a = P(y, x); return f'<text class="{cls}" x="{a[0]:.1f}" y="{a[1]:.1f}" text-anchor="{ancre}">{e(t)}</text>'
pl = ['<svg width="%d" height="%d" xmlns="http://www.w3.org/2000/svg">' % (W, H),
      '<style>.mur{fill:#555}.quai{fill:#E9E9E9}.bord{fill:#E0B04A}.voie{fill:#2B2B2B}.rail{stroke:#9A9A9A;stroke-width:1}'
      '.esc{fill:#C9CFE0}.marche{stroke:#8E96AE;stroke-width:1}.pil{fill:#111}.cam{fill:#2F6FDE}.cone{fill:rgba(47,111,222,.13);stroke:#2F6FDE;stroke-width:1}'
      '.rame{fill:none;stroke:#2E9E5B;stroke-width:3}.fl{fill:#2E9E5B}.cote{stroke:#6B6B6B;stroke-width:1}'
      '.t{fill:#111;font-size:13px;font-family:Inter,sans-serif}.s{fill:#6B6B6B;font-size:12px;font-family:Inter,sans-serif}'
      '.b{fill:#fff;font-size:12px;font-family:Inter,sans-serif}</style>']
pl.append(rect(Y_FIN - 22, YE + 12, XE, XF, 'voie'))                                        # la voie et ses tunnels
for s in (-1, 1): pl.append(ligne([(Y_FIN - 22, XT + s * quai.ECART / 2), (YE + 12, XT + s * quai.ECART / 2)], 'rail'))
pl.append(rect(Y_FIN, YE, XG, XE - quai.BANDE, 'quai')); pl.append(rect(Y_FIN, YE, XE - quai.BANDE, XE, 'bord'))
pl.append(rect(descente.Y0, Y_FIN, XG, XD, 'esc'))                                          # la descente D
for sg in descente.config('D')['P'].seg:
    if sg[0] == 'volee':
        _, ya, yb, zt, zb, n, h, gg = sg
        for k in range(n): pl.append(ligne([(ya + k * gg, XG), (ya + k * gg, XD)], 'marche'))
pl.append(rect(Y_FIN - 22, YE + 12, XG - 0.30, XG, 'mur')); pl.append(rect(Y_FIN - 22, YE + 12, XF, XF + 0.30, 'mur'))
pl.append(rect(descente.Y0, Y_FIN, XD, XD + 0.30, 'mur')); pl.append(rect(Y_FIN - 0.3, Y_FIN, XD + 0.3, XE, 'mur'))
pl.append(rect(YE, YE + 0.30, XG - 0.3, XG + 1.2, 'mur')); pl.append(rect(YE, YE + 0.30, XG + 4.2, XE, 'mur'))
for yp in g['piliers']: pl.append(rect(yp - 0.18, yp + 0.18, XP - 0.18, XP + 0.18, 'pil'))
pl.append(texte((descente.Y0 + Y_FIN) / 2, (XG + XD) / 2 + 0.35, 'la descente D', 't', 'middle'))
pl.append(texte((Y_FIN + YE) / 2, XG + 1.6, f'le quai : {fr(quai.LARGEUR)} m du mur au bord, {fr(quai.LONG, 0)} m de long', 't', 'middle'))
pl.append(texte(Y_FIN - 12, XT + 0.35, 'la voie', 'b', 'middle'))
pl.append(texte(YE + 0.7, XG + 2.7, 'la sortie fermée (grille)', 's'))
pl.append(texte(g['piliers'][0] + 1.0, XP + 1.05, f'les piliers, tous les {fr(quai.PAS)} m', 's'))
pl.append(texte(Y_FIN - 21, XG - 0.9, 'le mur de gauche continue celui de la descente', 's'))
# la caméra de la référence et son champ (90°), tournée de 38° vers le mur
yc, xc = YE - CR['recul'], XT; lac = math.radians(CR['lacet'])
d0 = lambda a: (math.cos(a), -math.sin(a))                                                  # (dy, dx) : +y tourné vers −x
def bout(a):                                                                                # le rayon, jusqu'au mur ou au fond
    dy, dx = d0(a); t = min([(XG - xc) / dx] if dx < 0 else [99] + [(YE - yc) / dy] if dy > 0 else [99])
    t = min(t, (YE - yc) / dy if dy > 0 else 99)
    return (yc + t * dy, xc + t * dx)
p1, p2 = bout(lac - math.pi / 4), bout(lac + math.pi / 4)
pts = [(yc, xc), p1] + ([(YE, XG)] if abs(p1[0] - YE) < 1e-6 and abs(p2[1] - XG) < 1e-6 else []) + [p2]
pl.append('<polygon class="cone" points="%s"/>' % ' '.join(f'{P(*p)[0]:.1f},{P(*p)[1]:.1f}' for p in pts))
a = P(yc, xc); pl.append(f'<circle class="cam" cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="5"/>')
pl.append(texte(yc, XF + 1.05, 'la caméra de la référence (au-dessus de la voie, 38° vers le mur)', 's', 'middle'))
# la caméra d'arrivée, au pied de l'escalier
ya_, xa_ = Y_FIN - 2.4, (XG + XD) / 2 + 0.3; a = P(ya_, xa_); pl.append(f'<circle class="cam" cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="5"/>')
pl.append(texte(ya_ + 0.6, xa_ - 0.55, "l'arrivée", 's'))
# la rame qui arrive, du fond vers nous
pl.append(ligne([(YE + 11, XT), (YE - 30, XT)], 'rame'))
b = P(YE - 30, XT); pl.append(f'<polygon class="fl" points="{b[0] - 14:.1f},{b[1]:.1f} {b[0] + 2:.1f},{b[1] - 7:.1f} {b[0] + 2:.1f},{b[1] + 7:.1f}"/>')
pl.append(texte(YE - 40, XT + 0.25, 'le train arrive du fond, vers nous', 'b', 'end'))
# l'échelle
a, b = P(Y0P + 1, XF + 1.2), P(Y0P + 11, XF + 1.2)
pl.append(f'<line class="cote" x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}"/>' + texte(Y0P + 12, XF + 1.35, '10 m', 's'))
pl.append('</svg>'); plan = '\n'.join(pl)

# ── la coupe en travers (à un pilier), x de gauche (le mur) à droite (le mur d'en face), z vers le haut ──
Kc = 62; xa, za = XG - 1.5, Z + quai.H_PLAFOND + 0.7
Wc, Hc = round((XF + 1.6 - xa) * Kc), round((za - (ZR - 0.9)) * Kc) + 20
def C(x, z): return ((x - xa) * Kc, (za - z) * Kc)
def crect(x0, x1, z0, z1, cls):
    a, b = C(x0, z1), C(x1, z0); return f'<rect class="{cls}" x="{a[0]:.1f}" y="{a[1]:.1f}" width="{b[0] - a[0]:.1f}" height="{b[1] - a[1]:.1f}"/>'
def ct(x, z, t, cls='s', ancre='start'):
    a = C(x, z); return f'<text class="{cls}" x="{a[0]:.1f}" y="{a[1]:.1f}" text-anchor="{ancre}">{e(t)}</text>'
def cote(x0, z0, x1, z1, t, dx=6, dy=-4):
    a, b = C(x0, z0), C(x1, z1)
    return (f'<line class="cote" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>'
            f'<text class="s" x="{(a[0] + b[0]) / 2 + dx:.1f}" y="{(a[1] + b[1]) / 2 + dy:.1f}">{e(t)}</text>')
ZB = ZR - 0.32
cp = ['<svg width="%d" height="%d" xmlns="http://www.w3.org/2000/svg">' % (Wc, Hc), pl[1]]
cp.append(crect(XG - 0.3, XF + 0.3, Z + quai.H_PLAFOND, Z + quai.H_PLAFOND + 0.3, 'mur'))
cp.append(crect(XG - 0.3, XG, ZB - 0.3, Z + quai.H_PLAFOND, 'mur')); cp.append(crect(XF, XF + 0.3, ZB - 0.3, Z + quai.H_PLAFOND, 'mur'))
cp.append(crect(XG, XE - quai.BANDE, Z - 0.4, Z, 'quai')); cp.append(crect(XE - quai.BANDE, XE, Z - 0.4, Z, 'bord'))
cp.append(crect(XE - 0.6, XE, ZB, Z - 0.4, 'mur')); cp.append(crect(XE, XF, ZB - 0.3, ZB, 'voie'))
for s in (-1, 1): cp.append(crect(XT + s * quai.ECART / 2 - 0.035, XT + s * quai.ECART / 2 + 0.035, ZR - 0.17, ZR, 'pil'))
cp.append(crect(XT - 1.2, XT + 1.2, ZB, ZR - 0.17, 'voie'))
cp.append(crect(XP - 0.18, XP + 0.18, Z, Z + quai.H_POUTRE, 'pil'))
cp.append(crect(XP - 0.22, XP + 0.22, Z + quai.H_POUTRE, Z + quai.H_PLAFOND, 'mur'))
cp.append(crect(XG, XP - 0.22, Z + quai.H_TRAVERSE, Z + quai.H_PLAFOND, 'esc')); cp.append(crect(XP + 0.22, XF, Z + quai.H_TRAVERSE, Z + quai.H_PLAFOND, 'esc'))
cp.append(crect(XG, XG + 0.12, Z + 2.75, Z + 2.90, 'mur'))
cp.append(crect(XP - 0.07, XP + 0.07, Z + quai.H_POUTRE - 0.085, Z + quai.H_POUTRE - 0.07, 'bord'))
xm = (XG + XP) / 2; cp.append(crect(xm - 0.62, xm + 0.62, Z + 3.285, Z + 3.38, 'bord'))
a = C(XT, Z + CR['hauteur']); cp.append(f'<circle class="cam" cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="6"/>')
cp.append(ct(XT - 0.25, Z + CR['hauteur'] + 0.15, 'la caméra de la référence', 's', 'end'))
cp.append(ct(XT - 0.25, Z + CR['hauteur'] - 0.15, '1 m au-dessus du quai', 's', 'end'))
cp.append(cote(XG, Z - 0.6, XE, Z - 0.6, f'{fr(quai.LARGEUR)} m', -20, 16))
cp.append(cote(XE, ZR - 0.55, XT, ZR - 0.55, f'{fr(quai.BORD_VOIE, 2)} m', -18, 16))
cp.append(cote(XG - 0.55, Z, XG - 0.55, Z + quai.H_PLAFOND, f'{fr(quai.H_PLAFOND, 2)} m', -42, 40))
cp.append(cote(XE + 0.25, ZR, XE + 0.25, Z, f'{fr(quai.QUAI_RAIL, 2)} m', 6, 4))
cp.append(cote(XP + 0.45, Z, XP + 0.45, Z + quai.H_POUTRE, f'{fr(quai.H_POUTRE)} m', 6, 30))
cp.append(ct(XG + 0.2, Z + 2.45, 'le carrelage, jusqu’à 2,75 m')); cp.append(ct(xm, Z + 3.12, 'une lampe par caisson', 's', 'middle'))
cp.append(ct(XP + 0.35, Z + 2.75, 'les tubes, sous la poutre')); cp.append(ct((XE + XF) / 2 + 0.3, Z + 2.2, 'le noir', 't', 'middle'))
cp.append('</svg>'); coupe = '\n'.join(cp)

def fig(src, w, cap):
    return f'<figure><img src="{e(src)}" style="width:{w}px"><figcaption class="cap" style="width:{w}px">{e(cap)}</figcaption></figure>'
CAP = '../captures'
page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}}</style>
</head><body>
<section>
  <div class="stitle">Scène 5, le quai du métro · la référence analysée, la caméra retrouvée, les volumes</div>
  <div class="snote">09/12/2026 · référence 16 · volumes en gris, rendu animé, éclairés par les vraies lampes du quai · le détail de l'analyse : ville/scenes/5-quai-du-metro/mesures.md</div>
  <div class="txt"><b>Ce que dit l'image.</b> C'est une capture de jeu : un grand angle (90°), et une caméra placée bas, à 1 m au-dessus du quai. Elle n'est pas sur le quai : elle flotte au-dessus de la voie, à la place d'un conducteur, et regarde en biais vers le mur (38°). Le quai fait 6,9 m du mur au bord. Une file de piliers, à 2,4 m du bord et tous les 6,8 m, porte une poutre où courent les tubes. Entre le mur et la poutre, des caissons de plafond, avec une lampe suspendue dans chacun. Au bout, à 17 m, le mur du fond, une sortie fermée par une grille, une horloge, un panneau vert.</div>
  <div class="txt"><b>La lumière.</b> C'est l'inverse de l'entrée : ni ciel ni soleil, des tubes d'un blanc froid. Le mur carrelé et le sol à son pied sont clairs. La voie, le plafond au-dessus d'elle et le tunnel sont noirs, car la poutre coupe la lumière, et les piliers posent leurs ombres. Un voile de brume au fond. Trois touches de couleur seulement : la bande chaude du bord, le rouge du distributeur, le vert des écrans. Pour avoir ces ombres, le quai est éclairé par de vraies lampes de Blender, et le rendu animé lit leur lumière.</div>
  <div class="row" style="align-items:flex-start">
    {fig('../../../references/16-quai-de-metro-max-payne-tribute.jpeg', 898, "La référence 16.")}
    {fig(f'{CAP}/1-volumes-reference.png', 898, "Les volumes, par la caméra retrouvée : 1 m au-dessus du quai, au-dessus de la voie, 90°, tournée de 38° vers le mur.")}
  </div>
  {fig(f'{CAP}/1-volumes-superposition.png', 898, "En haut, les deux images fondues. En bas, les contours de nos volumes (en rose) posés sur la référence : les piliers, le bord, la poutre et ses tubes, la lampe du caisson, le panneau suspendu, l'horloge et le fond tombent à leur place.")}
</section>
<section>
  <div class="stitle">Le quai au pied de la descente</div>
  <div class="txt">Le quai prolonge la descente D : son mur de gauche continue celui de l'escalier, le mur de droite s'arrête au pied des marches, et le quai s'ouvre sur la voie. Il fait 80 m de long, de quoi recevoir une rame de quatre voitures (le modèle Sketchfab, repeint). Le train arrive du fond, par la droite, vers nous. La caméra de la référence est 17 m avant le mur du fond.</div>
  {plan}
  <div class="row" style="align-items:flex-start;gap:60px">
    {coupe}
    {fig(f'{CAP}/1-volumes-arrivee.png', 880, "Au pied de l'escalier : le quai s'ouvre devant nous, la voie à droite, en contrebas.")}
  </div>
</section>
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>La référence a un quai latéral : un mur à gauche, une seule voie à droite. Le quai central de ton idée mettrait une seconde voie à la place du mur, et avec lui les téléphones, le distributeur et les bancs. Je suis la référence : ça te va ?</li>
    <li><b>2</b>La référence montre une station abandonnée : graffitis, déchets, téléphones à pièces. On garde cet abandon, ou une station en service mais déserte, la nuit (propre, quelques traces d'usure, la même lumière) ?</li>
    <li><b>3</b>Ensuite, les éléments un par un, comme pour l'entrée. Je propose cet ordre : le mur carrelé et le sol, les piliers et le plafond, la voie, puis le mobilier (bancs, distributeur, téléphones, panneaux, tableau des départs, horloge), le fond et sa grille, et enfin la brume et la lumière.</li>
  </ol>
</section>
</body></html>'''
out = SCENE / 'pages/1-volumes.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
