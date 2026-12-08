# La planche du graffiti en bulles du mur de gauche (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio
# et dans la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/19-graffiti.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_graffiti_mur.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/16-graffiti'
REN = '../rendus/19-graffiti'
THEMES = [
    ('1-les-throw-ups-en-bulles', 'Les throw-ups en bulles', "Les lettres gonflées, tracées vite d'un seul contour, remplies ou non ; sur les murs, les rideaux de fer, les parkings.", (1, 2, 3, 4, 5, 6)),
    ('2-les-contours-seuls', 'Les contours seuls', "Le throw-up sans remplissage : le trait du contour sur le mur nu, comme dans la référence.", (1, 2, 3, 4, 5, 6)),
    ('3-les-graffitis-des-rues-japonaises', 'Les graffitis des rues japonaises', "Tokyo et Osaka : sous les voies, sur les rideaux des boutiques, au pied des compteurs.", (1, 2, 3, 4, 5, 6)),
    ('4-les-tags', 'Les tags', "La signature au marqueur ou à la bombe, à côté du throw-up ; souvent d'une autre couleur.", (1, 2, 3, 4, 5, 6)),
    ('5-les-graffitis-passes', 'Les graffitis passés', "Le soleil et la pluie : la bombe qui pâlit, le rouge qui tourne au rose, le trait qui se perd dans le mur.", (1, 2, 3, 4, 5, 6)),
    ('6-les-graffitis-repeints', 'Les graffitis repeints', "La ville efface : une plaque au rouleau, d'un gris qui ne colle jamais tout à fait au mur.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', 'Comme la référence : le contour passé', [
        "Le throw-up relevé trait par trait sur la référence, agrandie 16 fois et filtrée : le contour gris-noir à gauche, rouge violacé sur la droite, les bulles d'un blanc à peine plus clair que le mur.",
        "Le trait épais et franc en bas, fin et pâli en haut, comme dans l'image ; le petit tag rouge (« ml ») dessous, à droite. Sans coulures.",
        "Une décalcomanie à 1 mm du mur : la peinture prend le grain du mur."]),
    ('B', 'Le même throw-up, refait à neuf', [
        "Le même dessin repassé : les bulles remplies de blanc cassé à la bombe, le contour noir franc, le rouge vif avec un reflet décalé.",
        "Le tag repassé au même endroit. On le lit de loin : il attire l'œil vers le coin du distributeur."]),
    ('C', 'Repeint par la ville', [
        "Une plaque grise au rouleau, en passes verticales d'une teinte un peu différente : le throw-up en fantôme dessous.",
        "Le rouleau n'est pas allé jusqu'en bas ni jusqu'au bout : le bas des lettres, le bout rouge et le tag dépassent."]),
]

# le graffiti dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (100, 120, 190, 198)
def coin(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((450, 390), Image.LANCZOS)
coin(ref).save(SCENE / 'pages/ref-graffiti-mur.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/19-graffiti/{v}-scene-camera.png').convert('RGB')
    coin(r, r.size[0] / 736).save(SCENE / f'rendus/19-graffiti/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/16-graffiti/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

PROCHE = {'A': "De près : la bombe passée, le trait qui se perd dans le mur, le tag rouge.",
          'B': "De près : le remplissage à la bombe, le contour noir, le reflet rouge.",
          'C': "De près : les passes du rouleau, le bas des lettres et le tag qui dépassent."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-face.png', 930, "Au studio, de face : le graffiti sous les boîtiers.")}
    {fig(f'{REN}/{v}-proche.png', 930, PROCHE[v])}
  </div>
  <div class="row tight" style="align-items:flex-start">
    {fig(f'{REN}/{v}-biais.png', 700, "De biais, depuis le trottoir.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 700, "Dans la scène, depuis le trottoir.")}
    {fig(f'{REN}/{v}-scene-coin.png', 450, "La même zone que la référence.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le graffiti en bulles du mur de gauche</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Troisième des éléments de l'immeuble de gauche. Sous les boîtiers, la référence montre un throw-up en bulles, juste un contour sans remplissage (gris-noir à gauche, rouge violacé à droite), et un petit tag rouge dessous. J'ai relevé chaque trait sur la référence agrandie et filtrée, puis je l'ai reporté sur le mur : 1,1 m de large, de 0,8 à 1,8 m de haut. Je propose ce graffiti tel quel, passé (A), refait à neuf (B), et repeint par la ville (C). Sans coulures, comme demandé.</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-graffiti-mur.png', 450, "La référence : le graffiti sous les boîtiers.")}
    {fig(f'{REN}/A-scene-coin.png', 450, "La même zone dans la scène, avec A.")}
    {fig(f'{REN}/A-scene-trottoir.png', 900, "A dans la scène, depuis le trottoir.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/16-graffiti/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel graffiti : A, B ou C ?</li>
    <li><b>2</b>Je garde le petit tag rouge dessous, à droite, comme dans la référence ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>, le graffiti de la référence : passé, il fait partie du mur sans attirer l'œil, et on retrouve chaque trait. B est plus vivant, mais il prend le dessus sur le coin. C raconte la ville qui nettoie, mais on perd le dessin. Ensuite : le plan du quartier, puis les panneaux suspendus avec le bandeau brun de la façade.</div>
</section>
</body></html>'''

out = SCENE / 'pages/19-graffiti.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
