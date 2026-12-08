# La planche de l'armoire brune (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène,
# les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/12-armoire.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_armoire.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/9-armoire'
REN = '../rendus/12-armoire'
THEMES = [
    ('1-les-distributeurs-du-parking', 'Les distributeurs des parkings', "Au Japon, des armoires étroites en tôle, souvent coiffées d'une visière : l'écran dessous, le clavier, les fentes, le reçu.", (1, 2, 3, 4, 5, 6)),
    ('2-les-parkings-a-velos', 'Les parkings à vélos des gares', "Des centaines de vélos devant chaque gare, des râteliers à serrure et leur distributeur, au pied des immeubles.", (1, 2, 3, 4, 5, 6)),
    ('3-les-telephones-publics', 'Les téléphones publics', "Les téléphones verts et gris, à carte et à pièces, dans une niche, une cabine ou sur une tablette.", (1, 2, 3, 4, 5, 6)),
    ('4-les-armoires-a-incendie', 'Les armoires à incendie', "Le tuyau, le dévidoir et la lance dans une armoire, vitrée ou non ; une lampe rouge, un numéro, une vignette de contrôle.", (1, 2, 3, 4, 5, 6)),
    ('5-les-distributeurs-de-la-rue', 'Les distributeurs de la rue', "Les distributeurs collés aux façades : la tôle peinte, les visières, les autocollants, l'usure.", (1, 2, 3, 4, 5, 6)),
    ('6-les-bornes-de-paiement', 'Les bornes de paiement', "Ailleurs : les caisses automatiques, leurs abris, leurs écrans protégés sous une visière.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', 'Comme la référence : le distributeur du parking à vélos', [
        "Une armoire en tôle brune de 0,46 × 0,34 m, haute de 1,67 m, sur un socle sombre en retrait et quatre pattes boulonnées au trottoir, à 2 cm du mur. La visière plus claire avance de 7 cm ; elle porte la plaque du parking (CYCLE PARKING, la sortie 4 de Hakoniwa).",
        "Sous la visière, la fenêtre sombre de la référence : une niche vitrée, l'écran à cristaux liquides au fond (le numéro de l'emplacement, le tarif : ¥100 la journée, ¥1 800 le mois).",
        "Sur la porte, le triangle rouge de la référence devient le START du mode d'emploi ; dessous, le clavier à membrane, les boutons, la fente à billets et ses témoins verts, la fente à pièces, le lecteur de cartes, la fente du reçu, le bac à monnaie, la plaque de l'exploitant. Une serrure, deux charnières ; sur le flanc que voit la rue, des ouïes et l'autocollant bleu."]),
    ('B', 'Le téléphone public', [
        "La même armoire ; la fenêtre sombre devient une niche haute et ouverte, éclairée par un tube sous la visière, qui porte la plaque verte PUBLIC PHONE.",
        "Dedans, le téléphone vert à carte et à pièces : l'afficheur, le clavier en relief, le bouton d'urgence, le combiné sur sa fourche, le cordon armé ; au fond, le mode d'emploi et le numéro ; une tablette en inox.",
        "Dessous, la porte du coffre à pièces, sa serrure et sa plaque. Il n'y a plus de triangle rouge : le rouge est sur le bouton d'urgence."]),
    ('C', "L'armoire à incendie", [
        "Un poteau d'incendie extérieur, peint comme l'immeuble. La visière porte la plaque FIRE HYDRANT et la lampe rouge allumée, comme sur les armoires à incendie japonaises.",
        "La fenêtre sombre est la vitre de la porte : derrière, le dévidoir rouge, le tuyau semi-rigide enroulé en deux couches, la lance en laiton couchée sur son agrafe.",
        "Le triangle rouge de la référence marque l'armoire ; dessous, FIRE HOSE, le numéro, la vignette de contrôle, la plaque des pompiers, une poignée ; le numéro 3 peint au pochoir sur le flanc."]),
]

# l'armoire dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (530, 95, 680, 240)
ref.crop(C).resize((898, 868), Image.LANCZOS).save(SCENE / 'pages/ref-armoire.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/12-armoire/{v}-scene-camera.png').convert('RGB'); k = r.size[0] / 736
    r.crop(tuple(round(c * k) for c in C)).resize((898, 868), Image.LANCZOS).save(SCENE / f'rendus/12-armoire/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/9-armoire/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-face.png', 520, "Au studio, de face : 1,67 m de haut, la visière, la porte.")}
    {fig(f'{REN}/{v}-trois-quarts.png', 1280, "Au studio, de trois quarts, contre le mur de l'immeuble : le flanc que voit la rue.")}
  </div>
  <div class="row tight">
    {fig(f'{REN}/{v}-detail.png', 600, "De près, à hauteur de main.")}
    {fig(f'{REN}/{v}-haut.png', 600, "En levant les yeux : la visière et la fenêtre sombre.")}
    {fig(f'{REN}/{v}-flanc.png', 600, "Le flanc : l'autocollant, les ouïes, le socle et ses pattes.")}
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
  <div class="stitle">Scène 1, l'entrée du métro · l'armoire brune</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">L'armoire brune, c'est le meuble étroit au pied de l'immeuble de droite, entre le pilier sombre et le rideau de fer. Dans la référence : environ 0,46 m de large et 1,67 m de haut ; une visière plus claire qui avance ; dessous, une fenêtre sombre ; un triangle rouge pointe en bas vers 1,15 m ; un socle sombre en retrait. Je l'ai lue comme le distributeur du parking à vélos de la gare (A), et j'en propose deux autres lectures : un téléphone public (B), une armoire à incendie (C). Les trois sont brunes, à la même place et aux mêmes mesures ; tout ce qui s'y lit est inventé, en anglais, comme les panneaux de la station.</div>
  <div class="row">
    {fig('ref-armoire.png', 898, "La référence : la visière claire, la fenêtre sombre, le triangle rouge, le socle.")}
    {fig(f'{REN}/A-scene-coin.png', 898, "La même zone dans la scène, avec A.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/9-armoire/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle armoire : A, B ou C, ou un mélange (par exemple le distributeur de A avec la lampe rouge de C sur sa visière) ?</li>
    <li><b>2</b>L'autocollant du flanc (le P bleu, le téléphone vert, le numéro 3) se voit depuis la caméra, mais pas dans la référence, où le flanc est uni dans l'ombre : je le garde, ou je laisse le flanc uni ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>. C'est la référence, point par point : la visière claire, la fenêtre sombre dessous, le triangle rouge à la même hauteur ; et un distributeur de parking à vélos est exactement ce qu'on trouve au pied d'une sortie de métro au Japon. B est plus attendrissant, mais sa niche ouverte et claire ne donne plus la fenêtre sombre ; C est plus graphique, avec sa lampe allumée. Le pilier attend toujours ton choix (je propose A, c'est lui dans ces rendus). Ensuite : la barrière.</div>
</section>
</body></html>'''

out = SCENE / 'pages/12-armoire.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
