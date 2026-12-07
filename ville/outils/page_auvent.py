# La planche de l'auvent et de son garde-corps (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/6-auvent.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_auvent.py [échelle]
import html, json, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/4-auvent'
REN = '../rendus/6-auvent'
THEMES = [
    ('1-les-entrees-au-japon', 'Les entrées au Japon', "Un toit plat en porte-à-faux, un bandeau de rive épais où s'affichent le nom et le numéro de sortie, des poteaux fins ou pas de poteau du tout.", (1, 2, 4, 5)),
    ('2-le-bandeau-et-ses-panneaux', 'Le bandeau et ses panneaux', "Les panneaux sont vissés sur le bandeau ou posés dessus. C'est ce que montre la référence : les petits panneaux ne pendent plus sous l'auvent.", (1, 2, 3, 5)),
    ('3-hong-kong', 'Hong Kong', "L'auvent devient un grand avant-toit, avec un bandeau sombre et une sous-face en lames.", (1, 2, 3, 4)),
    ('4-les-poutres-en-treillis', 'Les poutres en treillis', "La poutre Warren : deux membrures, des diagonales en W, parfois des montants. C'est le zigzag qu'on voit sous le nom de la station, dans la référence.", (2, 3, 5, 6)),
    ('5-les-treillis-croises', 'Les treillis croisés', "Le treillis des vieux ponts et des passerelles : des fers plats à 45°, rivetés à chaque croisement.", (1, 3, 4, 5)),
    ('6-les-assemblages', 'Les assemblages', "Goussets, boulons, rivets, cornières : ce sont les nœuds qui rendent une structure crédible de près.", (1, 2, 3, 4)),
    ('7-les-garde-corps', 'Les garde-corps', "Poteaux, main courante, lisse et plinthe : 1,10 m de haut, la règle dès qu'on peut marcher derrière.", (1, 2, 3, 5)),
    ('8-les-tirants', 'Les tirants', "Des auvents tenus par des tirants accrochés à la façade : une chape en bas, une platine en haut.", (1, 2, 3)),
]
VARIANTES = [
    ('A', 'Treillis Warren, comme la référence', [
        "Un bandeau de rive en acier peint brun-gris, de 2,81 à 3,13 m, avec sa couvertine et ses retours jusqu'à la façade.",
        "Au-dessus, une poutre en treillis de 35 cm : deux cornières, des montants, des diagonales en W, des goussets boulonnés. Elle fait le tour de la plateforme des climatiseurs.",
        "C'est le zigzag de la référence : la plus fidèle des trois."]),
    ('B', 'Treillis croisé', [
        "Le même auvent, peint en vert, avec un treillis croisé de 40 cm : des fers plats à 45°, rivetés à chaque croisement, et un poteau tous les 2 m.",
        "L'esprit des vieilles passerelles de chemin de fer. Plus dense et plus décoratif que A."]),
    ('C', 'Garde-corps et tirants', [
        "Un bandeau et une sous-face en aluminium (des lames). Un garde-corps réglementaire de 1,10 m : poteaux, main courante, lisse et plinthe.",
        "Deux tirants en inox, avec leurs ridoirs, tiennent l'auvent à la façade, de part et d'autre du nom de la station.",
        "La plus moderne et la plus juste techniquement, mais le garde-corps passe devant le bas des climatiseurs : le haut de l'image change."]),
]

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 208, 140, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/4-auvent/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row">
    {fig(f'{REN}/{v}-scene-camera.png', 898, "Dans la scène, par la caméra de la référence.")}
    {fig(f'{REN}/{v}-scene-entree.png', 898, "Dans la scène, depuis la route, face à l'entrée.")}
  </div>
  <div class="row">
    {fig(f'{REN}/{v}-scene-trottoir.png', 898, "Dans la scène, depuis le trottoir : le bord de l'auvent et la plateforme des climatiseurs.")}
    <div class="col">
      <div class="row tight">{fig(f'{REN}/{v}-trois-quarts.png', 443, "Au studio : un tronçon de 3,6 m, avec deux petits panneaux vissés sur le bandeau.")}{fig(f'{REN}/{v}-face.png', 443, "De face.")}</div>
      <div class="row tight">{fig(f'{REN}/{v}-dessus.png', 443, "D'en haut : la dalle et le bord qui en fait le tour.")}{fig(f'{REN}/{v}-detail.png', 443, "Un nœud, de près.")}</div>
    </div>
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · l'auvent et son garde-corps</div>
  <div class="snote">07/12/2026 · 41 photos réelles en 8 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dans la référence, l'auvent n'est pas une simple dalle : il a un bandeau de rive épais, sur lequel les petits panneaux de direction sont fixés, et au-dessus, une poutre en treillis qui borde la plateforme des climatiseurs. J'ai projeté leurs hauteurs depuis la caméra : le bandeau va de 2,81 à 3,13 m, le treillis de 3,13 à 3,45 m environ. Dans les trois variantes, les petits panneaux sont maintenant vissés sur le bandeau, et la sortie de secours verte est décalée vers la droite pour rester visible au bout de l'auvent.</div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/4-auvent/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle variante : A, B ou C, ou un mélange (par exemple le bandeau en aluminium de C avec le treillis de A) ?</li>
    <li><b>2</b>La hauteur : dans la référence, le bord est bas (environ 35 cm). Un vrai garde-corps ferait 1,10 m, comme dans C. Je garde la hauteur de la référence ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>. C'est la référence ; le treillis bas laisse voir les climatiseurs et le nom de la station, et le brun-gris tiendra bien dans la lumière chaude de fin d'après-midi.</div>
</section>
</body></html>'''

out = SCENE / 'pages/6-auvent.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
