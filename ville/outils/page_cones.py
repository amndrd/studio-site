# La planche des cônes (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène,
# les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/16-cones.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_cones.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/13-cones'
REN = '../rendus/16-cones'
THEMES = [
    ('1-les-cones-des-rues-japonaises', 'Les cônes des rues japonaises', "Devant les parkings, les camions, les chantiers : des cônes partout, souvent par deux ou trois, contre la bordure.", (1, 2, 3, 4, 5, 6)),
    ('2-les-cones-orange-unis', 'Les cônes orange unis', "Comme ceux de la référence : un PVC orange moulé d'une pièce, une base carrée, sans bande ; ils se salissent et se décolorent.", (1, 2, 3, 4, 5, 6)),
    ('3-les-cones-rouges-a-bandes', 'Les cônes rouges à bandes', "Le cône japonais le plus courant : rouge, deux bandes blanches réfléchissantes.", (1, 2, 3, 4, 5, 6)),
    ('4-les-lests-et-les-barres', 'Les lests et les barres', "Un anneau de caoutchouc noir sur la base, pour le vent ; des barres rayées entre deux cônes.", (1, 2, 3, 4, 5, 6)),
    ('5-les-panneaux-sur-cone', 'Les panneaux sur cône', "Une plaque glissée sur le sommet : stationnement interdit, vélos interdits, une flèche.", (1, 2, 3, 4, 5, 6)),
    ('6-les-cones-fatigues', 'Les cônes fatigués', "Écrasés, salis, décolorés ; le trou du sommet ; la nuit, une lampe.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', "Comme la référence : les cônes orange unis", [
        "Trois cônes de PVC orange moulés d'une pièce : la base carrée aux coins arrondis et son rebord, le bourrelet au pied du cône, le flanc lisse, le trou du sommet ; salis par la rue.",
        "Deux sur la route, hauts de 0,48 m (base de 32 cm), la base à 1 cm de la bordure ; un plus petit sur le trottoir, haut de 0,41 m : dans la référence, il est plus petit de 14 %, en largeur comme en hauteur.",
        "Tournés un peu de travers, comme posés à la main."]),
    ('B', 'Les cônes japonais rouges à bandes', [
        "Le même cône, rouge, avec deux bandes blanches réfléchissantes : le cône le plus courant dans les rues japonaises.",
        "Chacun porte son lest, un anneau de caoutchouc noir posé sur la base, pour le vent."]),
    ('C', 'Les cônes à panneau', [
        "Le cône orange de A, avec une bande blanche, coiffé d'un panneau sur cône : la plaque penche comme le flanc, à 2 cm de lui, tenue par un collier.",
        "Sur la route : NO PARKING, devant l'entrée de la station ; sur le trottoir : NO BICYCLES, vers le parking à vélos. Les trois sont tournés vers la caméra de la référence.",
        "Une lampe clignotante ambre sur le cône du trottoir."]),
]

# les cônes dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (0, 200, 130, 300)
def coin(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((520, 400), Image.LANCZOS)
coin(ref).save(SCENE / 'pages/ref-cones.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/16-cones/{v}-scene-camera.png').convert('RGB')
    coin(r, r.size[0] / 736).save(SCENE / f'rendus/16-cones/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/13-cones/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

PROCHE = {'A': "De près : la base, son rebord, le bourrelet, le trou du sommet.", 'B': "Les bandes réfléchissantes, le lest de caoutchouc.",
          'C': "Le panneau sur cône, son collier ; la lampe derrière."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-ensemble.png', 920, "Au studio : la route, la bordure, le trottoir, comme dans la scène.")}
    {fig(f'{REN}/{v}-proche.png', 920, PROCHE[v])}
  </div>
  <div class="row tight" style="align-items:flex-start">
    {fig(f'{REN}/{v}-dessus.png', 600, "D'au-dessus : les bases contre la bordure.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 760, "Dans la scène, depuis la route.")}
    {fig(f'{REN}/{v}-scene-coin.png', 480, "Le bas gauche de la référence.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · les cônes</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dans la référence, en bas à gauche : trois cônes orange unis, sans bande claire, sur une base carrée large. Deux sont sur la route, la base contre la bordure ; le troisième est sur le trottoir, derrière, et il est plus petit (0,41 m contre 0,48 m). Je les ai recalés par leur pied : les deux de la route étaient dans la bordure. Je propose les cônes de la référence (A), les cônes japonais rouges à bandes et leur lest (B), et des cônes coiffés d'un panneau (C).</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-cones.png', 520, "La référence : les trois cônes.")}
    {fig(f'{REN}/A-scene-coin.png', 520, "La même zone dans la scène, avec A.")}
    {fig(f'{REN}/A-scene-trottoir.png', 760, "A dans la scène, depuis la route.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/13-cones/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quels cônes : A, B ou C ?</li>
    <li><b>2</b>Je garde le petit cône du trottoir plus petit que les deux autres, comme dans la référence ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>, les cônes de la référence, orange et unis : ils tiennent leur place sans attirer l'œil. B est plus japonais, C raconte la station mais ajoute du texte au premier plan. Ensuite : les éléments de l'immeuble de gauche (le rideau de fer et son coffre, les compteurs, les gaines, le plan du quartier, les panneaux suspendus).</div>
</section>
</body></html>'''

out = SCENE / 'pages/16-cones.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
