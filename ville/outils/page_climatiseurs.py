# La planche des climatiseurs (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène, la question.
# Écrit ville/scenes/1-entree-du-metro/pages/4-climatiseurs.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_climatiseurs.py [échelle]
import html, json, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/2-climatiseurs'
REN = '../rendus/4-climatiseurs'
THEMES = [
    ('1-l-unite-de-pres', "L'unité, de près", "Un caisson de tôle peinte, le ventilateur à gauche derrière sa grille, la batterie (les ailettes) sur le côté, et à droite le capot qui cache les vannes et les tuyaux.", (1, 2, 3, 7)),
    ('2-sur-consoles-en-facade', 'Sur consoles, en façade', "Deux consoles en cornière, une jambe de force, des patins en caoutchouc. Les tuyaux partent dans une goulotte, ou pendent, scotchés.", (1, 2, 3, 4)),
    ('3-les-grappes', 'Les grappes : Hong Kong, Taipei', "Des dizaines d'unités les unes au-dessus des autres, de toutes les marques et de tous les âges. C'est ce qui fera la densité de la ruelle.", (1, 2, 4, 6)),
    ('4-au-dessus-des-boutiques', 'Au-dessus des boutiques', "Au-dessus des rideaux de fer et des enseignes, comme dans la référence : les unités suivent les fenêtres, pas un alignement.", (1, 2, 3, 5)),
    ('5-les-grosses-unites-et-les-toits', 'Les grosses unités, les toits', "Pour la supérette et le bar, plus tard : des unités à deux ventilateurs, sur les toits et dans les cours.", (1, 3, 4, 6)),
    ('6-les-climatiseurs-de-fenetre', 'Les climatiseurs de fenêtre', "Les anciens blocs encastrés dans les fenêtres, à Hong Kong. Pour la ruelle, plus tard.", (1, 2, 3, 4)),
]
VARIANTES = [
    ('A', 'Japon', [
        "Une petite unité de 70 × 55 cm, ivoire, comme celles de la référence. Le ventilateur a quatre pales, derrière une grille en spirale vissée par quatre pattes.",
        "Sur le flanc gauche, la batterie derrière des barreaux. À droite, le capot des vannes ; les tuyaux et le câble entrent dans une goulotte crème qui monte le long du mur.",
        "La marque est inventée : « soyogi » (la brise, en japonais), sur une petite plaque. Les consoles sont en acier galvanisé, à peine salies."]),
    ('B', 'Taïwan, Hong Kong', [
        "Un caisson plus blanc et plus sale, avec des coulures. Une grille à mailles carrées sur presque toute la hauteur, devant trois pales.",
        "Une étiquette rouge verticale (« REIKA », inventée) et un autocollant. Les tuyaux, scotchés, font une boucle puis remontent le long du mur.",
        "Les consoles sont rouillées. C'est la plus vivante des trois, celle des ruelles."]),
    ('C', "L'ancienne", [
        "Un caisson beige-gris et, devant le ventilateur, des lames horizontales inclinées dans un cadre. Trois rainures en relief, et une petite plaque « TOHMA » (inventée).",
        "Les tuyaux, gainés de noir, entrent directement dans le mur. Les consoles sont peintes en noir, et la rouille perce.",
        "La plus sobre et la plus fermée : on devine à peine le ventilateur."]),
]

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 208, 140, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:860px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/2-climatiseurs/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row tight">
    <figure>{img(f'{REN}/{v}-trois-quarts.png', 1000)}<figcaption class="cap">Au studio : l'unité sur ses deux consoles, contre un pan de mur.</figcaption></figure>
    <div class="col">
      <figure>{img(f'{REN}/{v}-face.png', 496)}<figcaption class="cap">De face.</figcaption></figure>
      <figure>{img(f'{REN}/{v}-detail.png', 496)}<figcaption class="cap">La grille, le capot des vannes et les tuyaux.</figcaption></figure>
    </div>
  </div>
  <div class="row tight">
    <figure>{img(f'{REN}/{v}-dessous.png', 496)}<figcaption class="cap">D'en dessous, comme depuis le trottoir.</figcaption></figure>
    <figure>{img(f'{REN}/{v}-scene-trottoir.png', 560)}<figcaption class="cap">Dans la scène, depuis le trottoir, au-dessus de l'auvent.</figcaption></figure>
    <figure>{img(f'{REN}/{v}-scene-camera.png', 728)}<figcaption class="cap">Dans la scène, par la caméra de la référence (le haut de l'image).</figcaption></figure>
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · les climatiseurs</div>
  <div class="snote">07/12/2026 · 37 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dans la référence, il y a six unités extérieures : deux de chaque côté du nom de la station, au-dessus de l'auvent, et deux empilées sur l'immeuble de droite. Ce sont de petites unités d'environ 70 × 55 cm, posées à 10 cm du mur sur deux consoles. Je les ai placées là où la référence les montre, et je propose trois façons de les faire. Le kit servira aussi pour la ruelle (référence 12).</div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/2-climatiseurs/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">La question</div>
  <ol class="z">
    <li><b>1</b>Quelle variante pour la scène : A, B ou C, ou un mélange (par exemple A au-dessus de l'auvent et B sur l'immeuble de droite) ?</li>
    <li><b>2</b>Je garde les trois dans le kit pour la ruelle, où la variété fera la densité. D'accord ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b> pour les quatre unités au-dessus de l'auvent (c'est celle de la référence : ivoire, le ventilateur bien visible, la goulotte), et <b>B</b> pour les deux de l'immeuble de droite, plus vieilles et plus sales.</div>
</section>
</body></html>'''

out = SCENE / 'pages/4-climatiseurs.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
