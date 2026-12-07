# La planche du pilier sombre et de sa gaine (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans
# la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/11-pilier.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_pilier.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/8-pilier'
REN = '../rendus/11-pilier'
THEMES = [
    ('1-les-sorties-du-metro', 'Les sorties du métro au Japon', "L'entrée est souvent prise dans un immeuble : les piliers qui l'encadrent sont habillés, et portent les panneaux, la sortie de secours, les gaines.", (1, 2, 3, 4, 5, 6)),
    ('2-les-piliers-carreles', 'Les piliers carrelés', "Les carreaux au format brique (227 × 60 mm, les « nichōgake »), striés ou émaillés : la façade japonaise des années 1970 à 1990.", (1, 2, 3, 4, 5, 6)),
    ('3-la-pierre-et-le-metal', 'La pierre et le métal', "Les entrées plus récentes : du granit poli, des cassettes d'aluminium, des panneaux sombres à joints creux.", (1, 2, 3, 4, 5, 6)),
    ('4-les-descentes-d-eau', "Les descentes d'eau", "Un tuyau rond le long du mur : ses colliers, ses manchons, un coude en haut, un pied scellé ; parfois une gargouille.", (1, 2, 3, 4, 5, 6)),
    ('5-les-conduits-sur-les-murs', 'Les conduits sur les murs', "Les câbles passent dehors, dans des conduits et des goulottes en acier, tenus par des selles.", (1, 2, 3, 4, 5, 6)),
    ('6-les-boites-de-raccordement', 'Les boîtes', "Là où les conduits se rejoignent : boîtes de raccordement, de tirage, coffrets ; vissées, numérotées, vieillies.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', 'Comme la référence : les panneaux sombres et la gaine de la clim', [
        "Le pilier est habillé de grands panneaux sombres et mats (deux colonnes, des rangées de 1,25 m, des joints creux de 8 mm), sur un soubassement en granit noir poli de 72 cm coiffé d'un jonc en inox : c'est la ligne claire qui traverse le bas du pilier dans la référence.",
        "La gaine est celle d'une climatisation, comme on en voit partout au Japon : un cache-tuyaux gris clair à face bombée (14 cm de large), qui sort du mur par une pièce d'entrée à 2,31 m et monte jusqu'à 3,70 m, avec un manchon au milieu.",
        "Au-dessus, les tuyaux continuent nus, scotchés en gris foncé et tenus par des colliers, jusqu'à une ventouse dans le mur à 5,8 m ; à côté monte une gaine électrique noire annelée. La référence montre la même chose : la gaine claire, puis du sombre au-dessus."]),
    ('B', 'Le carrelage et la descente d\'eau', [
        "Des carreaux brun foncé, striés, au format brique (227 × 60 mm, les « nichōgake »), posés à joints décalés ; ils tournent l'angle de l'entrée. Une plinthe en mortier de 10 cm.",
        "La gaine est une descente d'eau en PVC gris de Ø 75 mm : elle sort du mur par un coude à 5,9 m et descend jusqu'au trottoir, où elle est scellée. Des colliers à patte tous les mètres, deux manchons.",
        "À sa gauche, un conduit gris foncé sort du trottoir, passe par une boîte (à la hauteur du raccord de la référence) et monte jusqu'à la sortie de secours, qu'il alimente."]),
    ('C', "L'aluminium et la goulotte électrique", [
        "Des cassettes d'aluminium anodisé bronze de 0,9 m de haut, vissées aux angles, à joints creux de 1 cm ; une plinthe en inox brossé de 20 cm.",
        "La gaine est une goulotte électrique en acier peint (150 × 80 mm), avec son couvercle vissé et ses éclisses ; elle monte jusqu'en haut du pilier.",
        "En bas, la boîte de tirage à 2,2 m, avec sa plaque (EP-3 200V). Un conduit en sort vers la sortie de secours, un autre arrive du trottoir."]),
]

# le pilier dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
ref.crop((446, 30, 736, 230)).resize((898, 619), Image.LANCZOS).save(SCENE / 'pages/ref-pilier.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/11-pilier/{v}-scene-camera.png').convert('RGB'); k = r.size[0] / 736
    r.crop((round(446 * k), round(30 * k), r.size[0], round(230 * k))).resize((898, 619), Image.LANCZOS).save(SCENE / f'rendus/11-pilier/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/8-pilier/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-face.png', 520, "Au studio, de face : le pilier entier, la sortie de secours à sa place.")}
    {fig(f'{REN}/{v}-trois-quarts.png', 1280, "Au studio, de trois quarts : l'habillage tourne l'angle de l'entrée sur 25 cm.")}
  </div>
  <div class="row tight">
    {fig(f'{REN}/{v}-detail.png', 600, "De près : le bas de la gaine, vers 2,3 m.")}
    {fig(f'{REN}/{v}-haut.png', 600, "En levant les yeux : la gaine et la sortie de secours.")}
    {fig(f'{REN}/{v}-bas.png', 600, "Le pied du pilier et l'angle de l'entrée.")}
  </div>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-scene-trottoir.png', 898, "Dans la scène, depuis le trottoir.")}
    {fig(f'{REN}/{v}-scene-coin.png', 898, "Le coin de la référence, dans la scène.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le pilier sombre et sa gaine</div>
  <div class="snote">07/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Le « poteau sombre » de ta demande, c'est le pilier qui borde l'entrée à droite, entre l'entrée et l'immeuble au rideau de fer, avec la gaine claire qui y descend juste à droite de la sortie de secours verte (le poteau électrique du trottoir viendra plus tard). Dans la référence, le pilier est sombre, sans joint visible ; une ligne claire le traverse à 0,7 m du trottoir ; la gaine, claire et ronde, va de 2,31 à 3,70 m, et au-dessus on ne voit plus que du sombre. Je l'ai lue comme le cache-tuyaux d'une climatisation (A), et j'en propose deux autres lectures : une descente d'eau sur un pilier carrelé (B), une goulotte électrique sur un pilier en aluminium (C). L'habillage tourne l'angle de l'entrée sur 25 cm, jusqu'au tableau du mur de droite. La gaine est 0,3 m plus à droite que dans la référence : la sortie de secours, placée plus à droite pour dépasser de l'auvent, occupe sa place. Le volume gris du haut-parleur est déplacé contre la gaine, comme dans l'image.</div>
  <div class="row">
    {fig('ref-pilier.png', 898, "La référence : le pilier sombre, la sortie de secours, la gaine claire, la ligne claire en bas.")}
    {fig(f'{REN}/A-scene-coin.png', 898, "La même zone dans la scène, avec A.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/8-pilier/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel pilier : A, B ou C, ou un mélange (par exemple les panneaux de A avec la goulotte de C, ou les carreaux de B avec la gaine de A) ?</li>
    <li><b>2</b>La gaine : je la laisse juste à droite de la sortie de secours (0,3 m plus à droite que dans la référence), ou je décale la sortie de secours vers la gauche pour lui rendre sa place exacte ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>. C'est la référence : un pilier sombre et calme, sa ligne claire en bas, la gaine claire puis le sombre au-dessus ; et la gaine d'une clim raconte la vie de l'immeuble. B donne un coin de quartier plus chaud et plus ancien ; C fait plus gare moderne. Ensuite : l'armoire brune, puis la barrière.</div>
</section>
</body></html>'''

out = SCENE / 'pages/11-pilier.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
