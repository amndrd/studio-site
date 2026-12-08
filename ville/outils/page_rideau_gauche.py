# La planche du rideau de fer de gauche (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la
# scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/17-rideau-gauche.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_rideau_gauche.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/14-rideau-gauche'
REN = '../rendus/17-rideau-gauche'
THEMES = [
    ('1-les-rideaux-de-quartier', 'Les rideaux de quartier', "Les petites boutiques fermées : un rideau gris par baie, la rue entière en lames.", (1, 2, 3, 4, 5, 6)),
    ('2-les-rideaux-en-applique', 'Les rideaux en applique', "Posés devant la façade : le coffre mince, les coulisses, la barre basse, les lames rayées.", (1, 2, 3, 4, 5, 6)),
    ('3-les-graffitis-effaces', 'Les graffitis effacés', "Repeints au rouleau d'une teinte qui ne colle pas : il reste des bouts de lettres autour.", (1, 2, 3, 4, 5, 6)),
    ('4-les-rideaux-peints', 'Les rideaux peints', "Le nom de la boutique, son métier, un décor : le rideau sert d'enseigne quand c'est fermé.", (1, 2, 3, 4, 5, 6)),
    ('5-les-marchands-de-velos', 'Les marchands de vélos', "Près des gares : les vélos sur le trottoir, le nom en grand, les réparations.", (1, 2, 3, 4, 5, 6)),
    ('6-les-grilles', 'Les grilles', "Des tubes et des maillons : la boutique reste visible derrière, la nuit comme le jour.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', "Comme la référence : le rideau gris, le graffiti repeint", [
        "Une travée de 2,70 m en applique sur la façade, du seuil en béton (6 cm) au coffre mince (de 2,60 à 2,76 m au-dessus du trottoir) ; les lames, les coulisses et la barre basse du kit du rideau de droite.",
        "La tôle gris foncé, salie. Un throw-up rouge passé, que le commerçant a repeint à moitié au rouleau d'un gris qui ne colle pas : il en reste le bout droit, là où la référence montre ses traces rouges. Sans coulures.",
        "La référence n'en montre que les 70 cm de droite : la coulisse, le bout du coffre, les traces rouges."]),
    ('B', 'Le rideau peint du marchand de vélos', [
        "Le même rideau, peint comme une enseigne : Kawase Cycle (inventé), un vélo au trait, les services, le téléphone, les horaires, le jour de fermeture. Le soleil l'a un peu passé.",
        "Le coffre et les coulisses en vert. Il répond au parking à vélos de la scène."]),
    ('C', 'Le rideau à grille et la boutique derrière', [
        "Un rideau à grille galvanisé : des tubes horizontaux tous les 10 cm, des maillons plats en quinconce.",
        "Derrière, une petite boutique fermée dans la pénombre, creusée dans la façade : la vitrine en aluminium et sa porte, le comptoir, l'étagère et ses cartons, la veilleuse verte de la sortie."]),
]

# le rideau dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (0, 60, 130, 240)
def coin(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((390, 540), Image.LANCZOS)
coin(ref).save(SCENE / 'pages/ref-rideau-gauche.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/17-rideau-gauche/{v}-scene-camera.png').convert('RGB')
    coin(r, r.size[0] / 736).save(SCENE / f'rendus/17-rideau-gauche/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/14-rideau-gauche/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

PROCHE = {'A': "Le bout droit, comme dans la référence : la coulisse, le coffre, les traces rouges.", 'B': "Le bandeau, le nom, le vélo ; les lames sous la peinture.",
          'C': "La grille, ses maillons ; la vitrine derrière."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-face.png', 900, "Au studio, de face : la travée entière, le seuil, le coffre.")}
    {fig(f'{REN}/{v}-detail.png', 900, PROCHE[v])}
  </div>
  <div class="row tight" style="align-items:flex-start">
    {fig(f'{REN}/{v}-biais.png', 600, "De biais, depuis le trottoir.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 760, "Dans la scène, derrière la barrière.")}
    {fig(f'{REN}/{v}-scene-coin.png', 390, "Le bord gauche de la référence.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le rideau de fer de gauche</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Premier des éléments de l'immeuble de gauche. Au bord gauche de la référence, on ne voit que le bout droit d'un rideau de fer : des lames grises, quelques traces rouges à demi effacées, une coulisse sombre et un coffre mince qui déborde. Je l'ai fait en entier (une travée de 2,70 m, qui sort de l'image) : le rideau de la référence, gris, avec un vieux graffiti repeint (A) ; un rideau peint par un marchand de vélos (B) ; un rideau à grille, avec une boutique fermée derrière (C).</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-rideau-gauche.png', 390, "La référence : le bout du rideau.")}
    {fig(f'{REN}/A-scene-coin.png', 390, "La même zone dans la scène, avec A.")}
    {fig(f'{REN}/A-scene-trottoir.png', 860, "A dans la scène, derrière la barrière.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/14-rideau-gauche/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel rideau : A, B ou C ?</li>
    <li><b>2</b>Pour A : je garde le bout de graffiti rouge, ou un rideau gris propre ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>, le rideau de la référence. On n'en voit que le bout, et il doit rester calme à côté du distributeur. B donne une vraie boutique au coin, mais il ajoute un grand texte au bord de l'image ; C ouvre la façade et il est plus lourd à rendre. Ensuite : les compteurs, les gaines et les boîtes, puis le graffiti en bulles, le plan du quartier et les panneaux suspendus.</div>
</section>
</body></html>'''

out = SCENE / 'pages/17-rideau-gauche.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
