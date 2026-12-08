# La planche des boîtiers, des gaines et des câbles du mur de gauche (scène 1, l'entrée du métro) : la recherche, les trois
# variantes au studio et dans la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/18-compteurs.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_compteurs.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/15-compteurs'
REN = '../rendus/18-compteurs'
THEMES = [
    ('1-les-murs-techniques', 'Les murs techniques', "Les compteurs, les coffrets et leurs tubes, côte à côte sur le mur d'une boutique ou d'un immeuble.", (1, 2, 3, 4, 5, 6)),
    ('2-les-compteurs-electriques', 'Les compteurs électriques', "Les compteurs communicants : l'afficheur, les voyants, le cache-bornes scellé, les plaques.", (1, 2, 3, 4, 5, 6)),
    ('3-les-compteurs-de-gaz', 'Les compteurs de gaz', "Le compteur japonais, gris ou crème, pendu à ses tuyaux ; la touche de réarmement.", (1, 2, 3, 4, 5, 6)),
    ('4-les-chauffe-eau-et-leurs-tuyaux', 'Les chauffe-eau et leurs tuyaux', "Le chauffe-eau à gaz dehors, sa grille d'évacuation, son cache-tuyaux, les tuyaux calorifugés.", (1, 2, 3, 4, 5, 6)),
    ('5-les-cables-et-leurs-boucles', 'Les câbles et leurs boucles', "Les câbles qui arrivent d'en haut, les boucles d'égouttage, les crochets et les potelets.", (1, 2, 3, 4, 5, 6)),
    ('6-les-boites-et-les-coffrets', 'Les boîtes et les coffrets', "Les boîtes de jonction, les coffrets d'acier gris, leurs presse-étoupes et leurs câbles.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', "Comme la référence : les coffrets gris et les câbles qui pendent", [
        "Chaque pièce relevée sur la référence et posée à sa place : le coffret du haut (fente sombre, bas rouillé, évent), le coffret du bas (fente et voyant vert), la petite boîte dessous, la boîte au pied de la grande gaine, les trois petites boîtes sous le coffret du haut.",
        "Les gaines d'acier sombre à 2,5 cm du mur, sur leurs selles vissées ; la boucle d'égouttage du câble à gauche du coffret du haut ; les deux câbles noirs qui pendent devant la gaine, posés sur des crochets au-dessus de l'image.",
        "Des étiquettes d'aluminium du gestionnaire (Minato Power, inventé) sur les deux coffrets."]),
    ('B', 'Les compteurs électriques', [
        "Le coffret du haut devient le panneau de deux compteurs communicants (Minato Keiki, inventé), avec leurs cache-bornes scellés ; le coffret du bas devient le tableau électrique beige, ses ouïes et son voyant.",
        "Les boîtes et les gaines en PVC gris ; les câbles tenus plus court, sans boucle devant la gaine."]),
    ('C', 'Le gaz : le chauffe-eau et son compteur', [
        "Le coffret du haut devient un chauffe-eau à gaz (Nagi, inventé), sa grille d'évacuation et son cache-tuyaux ; les tuyaux d'eau calorifugés rentrent dans le mur.",
        "Le compteur de gaz (Hotaru Gas) pend à sa colonne jaune, qui monte du trottoir avec son robinet ; la prise étanche du chauffe-eau à droite.",
        "Les câbles du haut font leur boucle et entrent dans le mur par un fourreau."]),
]

# les boîtiers dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (78, 0, 182, 175)
def coin(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((416, 700), Image.LANCZOS)
coin(ref).save(SCENE / 'pages/ref-compteurs.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/18-compteurs/{v}-scene-camera.png').convert('RGB')
    coin(r, r.size[0] / 736).save(SCENE / f'rendus/18-compteurs/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/15-compteurs/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

HAUT = {'A': "Le coffret du haut, ses tubes, l'évent, la boucle d'égouttage ; les câbles qui pendent.",
        'B': "Les deux compteurs, leurs cache-bornes ; les câbles qui sortent des tubes.",
        'C': "Le chauffe-eau, sa grille, son cache-tuyaux ; les câbles vers le fourreau."}
BAS = {'A': "Le coffret du bas, la boîte de la gaine et son crochet, les petites boîtes et leur boucle.",
       'B': "Le tableau électrique, ses ouïes, son voyant ; les boîtes de PVC.",
       'C': "Le compteur de gaz, sa colonne jaune ; la prise du chauffe-eau."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-ensemble.png', 560, "Au studio : tout, des crochets au pied du flexible.")}
    <div class="col" style="gap:20px">
      {fig(f'{REN}/{v}-haut.png', 1100, HAUT[v])}
    </div>
  </div>
  <div class="row tight" style="align-items:flex-start">
    {fig(f'{REN}/{v}-bas.png', 640, BAS[v])}
    {fig(f'{REN}/{v}-scene-trottoir.png', 760, "Dans la scène, depuis le trottoir.")}
    {fig(f'{REN}/{v}-scene-coin.png', 330, "La même zone que la référence.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · les boîtiers, les gaines et les câbles du mur de gauche</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Deuxième des éléments de l'immeuble de gauche. Sur le mur, entre le distributeur et l'angle, la référence montre deux coffrets gris à fente sombre, quatre petites boîtes, des gaines qui montent au-dessus de l'image, des câbles qui pendent en boucle. J'ai relevé chaque pièce au pixel et je l'ai posée à sa place, sur le plan de sa face. Je propose ce mur comme dans la référence (A), un mur de compteurs électriques (B), et un mur du gaz, avec un chauffe-eau et son compteur (C).</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-compteurs.png', 416, "La référence : le mur, entre le distributeur et l'angle.")}
    {fig(f'{REN}/A-scene-coin.png', 416, "La même zone dans la scène, avec A.")}
    {fig(f'{REN}/A-scene-trottoir.png', 860, "A dans la scène, depuis le trottoir.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/15-compteurs/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel mur : A, B ou C ?</li>
    <li><b>2</b>Je garde les deux câbles qui pendent en boucle devant la gaine, comme dans la référence ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>, le mur de la référence : on lit chaque pièce au bon endroit, et les câbles qui pendent font la vie du coin. B est plus propre et plus lisible de près ; C raconte une boutique (le kissa), mais la colonne jaune traverse le graffiti. Ensuite : le graffiti en bulles du mur, puis le plan du quartier et les panneaux suspendus. Le bandeau brun de la façade (à 4,2 m) viendra avec les panneaux : il devra laisser passer les gaines.</div>
</section>
</body></html>'''

out = SCENE / 'pages/18-compteurs.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
