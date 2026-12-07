# La planche des panneaux (scène 1, l'entrée du métro) : la recherche, les panneaux à faire, les trois styles au studio et dans la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/5-panneaux.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_panneaux.py [échelle]
import html, json, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/3-panneaux'
REN = '../rendus/5-panneaux'
TEX = '../../../textures/panneaux'
THEMES = [
    ('1-le-nom-sombre', 'Le nom, sombre (Kyoto)', "Le modèle de la référence : un caisson lumineux à cadre d'aluminium, le nom en grand sur fond brun-noir, la pastille de la ligne, puis une bande claire avec les stations voisines.", (1, 3, 5, 6)),
    ('2-le-nom-clair', 'Le nom, clair (Tokyo)', "Le même panneau en blanc : la couleur de la ligne en bandeau, le nom en noir, les stations voisines de part et d'autre.", (1, 2, 4, 5)),
    ('3-les-numeros-de-station', 'Les numéros de station', "Une lettre pour la ligne, un numéro pour la station, dans un cercle de la couleur de la ligne. D'où H07 pour Hakoniwa.", (1, 2, 3, 4)),
    ('4-les-sorties', 'Les sorties (Japon)', "Le jaune des sorties : une flèche, « Exit », le numéro, puis les rues et les lieux où elle mène.", (1, 2, 3, 6)),
    ('5-hong-kong-les-sorties-lettrees', 'Les sorties lettrées (Hong Kong)', "« EXIT » en vert, une lettre en blanc (B, B2), puis le nom de la rue. Plus graphique, plus sombre.", (1, 2, 3, 4)),
    ('6-les-panneaux-suspendus-et-les-ecrans', 'Les panneaux suspendus', "Pendus au plafond par des tiges, les directions en lettres ambre ou blanches sur fond noir, comme dans la référence.", (1, 2, 3, 5)),
    ('7-les-entrees-dans-la-rue', 'Les entrées dans la rue', "Comment le nom et le numéro de sortie s'annoncent depuis le trottoir : au-dessus de l'ouverture, ou sur le côté.", (2, 3, 4, 5)),
    ('8-la-sortie-de-secours', 'La sortie de secours', "Le personnage qui court vers une porte, en blanc sur vert : le même partout.", (1, 2, 3)),
]
PANNEAUX = [
    ('Le nom de la station', '1,92 × 0,71 m', "Devant le garde-corps de l'auvent, entre deux échelles en acier boulonnées à la rive, tenues en haut par deux bras jusqu'à la façade."),
    ('Le bandeau de sortie', '3,99 × 0,54 m', "Suspendu au plafond de l'entrée par trois tiges."),
    ('Les quatre petits panneaux de direction', '0,30 à 1,18 × 0,20 m', "Suspendus sous le bord de l'auvent : « ← Exit 3 », « Kaigan Line → », « Bus », « Sora Arcade → »."),
    ('Le numéro de sortie et ses destinations', '1,96 × 0,78 m', "Suspendu au-dessus de l'escalier, derrière les portiques."),
    ('Le tableau', '1,30 × 0,95 m', "Le plan de la station et ses six sorties, sur le mur de droite de l'entrée, avant les portiques."),
    ('La sortie de secours', '0,56 × 0,22 m', "Sur la façade, à droite de l'auvent. La même dans les trois styles : c'est une norme."),
]
VARIANTES = [
    ('A', 'Sombre, comme la référence', [
        "Le nom en crème sur fond brun-noir, avec la pastille verte de la ligne Hotaru et la bande claire des stations voisines : la construction du panneau de la référence.",
        "Les petits panneaux en lettres ambre sur noir, comme des diodes. Le bandeau : « Exit 4 » sur jaune, la correspondance sur fond crème.",
        "Le « 4 » en carré jaune, à côté de la liste des destinations. Cadres en aluminium champagne, boîtiers noirs."]),
    ('B', 'Tokyo, clair', [
        "Des caissons blancs ; la ligne Hotaru en violet, en bandeau en haut et en bas du nom, et la pastille H07 cerclée de violet.",
        "Les directions en blanc sur bleu marine, « Exit 3 » en pastille jaune. Le bandeau : la sortie sur jaune, la correspondance sur bleu marine avec la pastille K12 de la ligne Kaigan.",
        "Cadres en aluminium brossé. Le plus lisible de près, le plus loin de la référence : le haut de l'image devient blanc."]),
    ('C', 'Hong Kong', [
        "Tout en anthracite. Le nom prend un aplat vermillon pour la ligne Hotaru, avec le code H07 en blanc.",
        "Les sorties deviennent lettrées : « EXIT B », puis la rue (Hakoniwa Road). Au-dessus de l'escalier, un grand « B2 » vert.",
        "La ligne Kaigan en barre bleue. Cadres et boîtiers anthracite : le plus graphique des trois."]),
]

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 208, 140, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/3-panneaux/sources.json').read_text())
lic = sorted({s['licence'] for s in src})
table = ''.join(f'<tr><td><b>{e(n)}</b></td><td>{e(t)}</td><td>{e(o)}</td></tr>' for n, t, o in PANNEAUX)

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
    {fig(f'{REN}/{v}-ensemble.png', 898, "Au studio : tous les panneaux du style, à la vraie échelle. Le nom est posé sur ses échelles.")}
    <div class="col">
      <div class="row tight">{fig(f'{REN}/{v}-trois-quarts.png', 443, "Le nom, son cadre et ses échelles.")}{fig(f'{REN}/{v}-detail.png', 443, "Les directions et le bandeau de sortie.")}</div>
      <div class="row tight">{fig(f'{REN}/{v}-tableau.png', 443, "Le tableau : le plan de la station.")}{fig(f'{TEX}/{v}/nom.png', 443, "La face du nom, à plat : l'image dans le caisson.")}</div>
    </div>
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}} td:first-child{{width:330px}} td:nth-child(2){{width:190px;white-space:nowrap}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · les panneaux</div>
  <div class="snote">07/12/2026 · 39 photos réelles en 8 thèmes · 6 panneaux · 3 styles, à la vraie échelle</div>
  <div class="txt">La station s'appelle Hakoniwa (« le jardin miniature » en japonais). Elle porte le numéro H07 sur la ligne Hotaru (la luciole), entre Shiomachi et Kazemori, avec une correspondance pour la ligne Kaigan (le bord de mer). Tous ces noms sont inventés. Chaque panneau est un caisson lumineux : un boîtier en tôle, un cadre en aluminium, et une face dessinée qui s'éclaire de l'intérieur. Les panneaux sont posés là où la référence les montre.</div>
  <table><tr><th>Panneau</th><th>Taille</th><th>Où</th></tr>{table}</table>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/3-panneaux/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel style pour la station : A, B ou C, ou un mélange (par exemple le nom de A et les sorties de C) ?</li>
    <li><b>2</b>La langue : je les ai écrits en anglais, comme les noms romanisés de Tokyo ou de Hong Kong (« Exit », « Transfer »). Je peux les passer en français (« Sortie 4 », « Correspondance ligne Kaigan »), ou mettre les deux.</li>
    <li><b>3</b>Les noms (Hakoniwa, Hotaru, Kaigan, Shiomachi, Kazemori) : je les garde ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>, en anglais. C'est la construction de la référence, et les panneaux sombres aux lettres ambre et crème tiendront le mieux dans la lumière chaude de fin d'après-midi. B blanchit tout le haut de l'image ; C est très beau, mais il tire la scène vers Hong Kong.</div>
</section>
</body></html>'''

out = SCENE / 'pages/5-panneaux.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
