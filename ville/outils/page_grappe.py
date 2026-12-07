# La planche de la grappe de petites enseignes (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/8-grappe.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_grappe.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/6-grappe'
REN = '../rendus/8-grappe'
THEMES = [
    ('1-les-panneaux-de-gare', 'Les panneaux de gare', "Le nom de la station, sa ligne et son numéro (G19, D06, A01), les directions avec leurs flèches.", (1, 2, 3, 4)),
    ('2-les-sorties-du-metro', 'Les sorties du métro', "Dans la rue, les panneaux de la gare sont accrochés au-dessus des escaliers et des ascenseurs.", (1, 2, 3, 5)),
    ('3-les-pictogrammes', 'Les pictogrammes', "Les sorties en jaune, l'ascenseur, les toilettes : des caissons lumineux à pictogrammes, lisibles de loin.", (1, 2, 3, 5)),
    ('4-les-grappes-d-enseignes', "Les grappes d'enseignes", "Dans les rues de quartier, les petites enseignes en drapeau s'accumulent sur les façades, chacune sur ses consoles.", (1, 2, 4, 6)),
    ('5-les-enseignes-du-quartier', 'Les enseignes du quartier', "La pharmacie, le dentiste, la laverie : des caissons simples, une couleur et un mot.", (1, 3, 4, 6)),
    ('6-les-treillis', 'Les treillis', "Les poteaux et les poutres en treillis, avec leurs croix et leurs diagonales : la construction de la potence.", (1, 2, 3, 4)),
    ('7-le-soir', 'Le soir', "Allumées, les enseignes deviennent des taches de couleur au-dessus de la rue.", (1, 2, 3, 4)),
]
VARIANTES = [
    ('A', 'Les panneaux de la gare, comme la référence', [
        "Une potence en treillis : un poteau contre la façade (deux montants et des croix), un bras de 1,7 m à deux membrures, une jambe de force dessous, deux tirants avec leurs ridoirs.",
        "Elle porte une rangée de quatre caissons lumineux (l'ascenseur, la sortie 4 en jaune, la ligne Hotaru H07 en vert, le nom de la station), un panneau vert sombre suspendu au bout (Subway, sortie 4) et un panneau sarcelle contre le poteau (la descente, l'ascenseur, les toilettes).",
        "C'est la référence : la rangée de carreaux de couleur qui monte vers la rue, le panneau vert dessous, le treillis brun. Un boîtier et un câble l'alimentent depuis la façade."]),
    ('B', 'Les enseignes des locataires', [
        "La même potence, mais avec les enseignes de l'immeuble : un snack (Mimi), un bar (Ito), un curry au 3e (Hinata), un massage au 4e (Kusunoki).",
        "Dessous, un izakaya du rez-de-chaussée (Torimaru) ; en haut, un karaoké au 5e (Uta). Tous inventés.",
        "La construction de la référence, avec une vie de quartier : elle ne répète pas la signalétique de la gare, déjà sur l'auvent."]),
    ('C', 'Les petites enseignes du quartier', [
        "Pas de potence : cinq caissons gris clair, chacun sur sa console en U boulonnée à la façade, l'un au-dessus de l'autre.",
        "Une pharmacie (Sakura), un dentiste au 2e (Hoshi), un cordonnier-serrurier (Keys · Hanko), une laverie ouverte 24 h, un tabac. Tous inventés.",
        "La plus simple et la plus japonaise de près, mais elle perd le treillis de la référence."]),
]

# le coin en haut à droite : la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
ref.crop((540, 0, 736, 110)).resize((880, 494), Image.LANCZOS).save(SCENE / 'pages/ref-grappe.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/8-grappe/{v}-scene-camera.png').convert('RGB'); k = r.size[0] / 736
    r.crop((round(540 * k), 0, r.size[0], round(110 * k))).resize((880, 494), Image.LANCZOS).save(SCENE / f'rendus/8-grappe/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 208, 140, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/6-grappe/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row">
    {fig(f'{REN}/{v}-scene-camera.png', 898, "Dans la scène, par la caméra de la référence : la grappe est en haut à droite, sous le cadre.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 898, "Dans la scène, depuis le trottoir, sous la grappe.")}
  </div>
  <div class="row">
    {fig(f'{REN}/{v}-trois-quarts.png', 898, "Au studio : la grappe à sa vraie hauteur, contre un pan de façade.")}
    <div class="col">
      <div class="row tight">{fig(f'{REN}/{v}-face.png', 443, "De face.")}{fig(f'{REN}/{v}-bout.png', 443, "Depuis la rue : le bout du bras.")}</div>
      <div class="row tight">{fig(f'{REN}/{v}-detail.png', 443, "De près : les fixations à la façade.")}{fig(f'{REN}/{v}-scene-coin.png', 443, "Le coin de la référence, dans la scène.")}</div>
    </div>
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · la grappe de petites enseignes</div>
  <div class="snote">07/12/2026 · 38 photos réelles en 7 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dans la référence, en haut à droite, à gauche de l'enseigne rouge, une potence en treillis brun sort de la façade de l'immeuble de droite. Elle porte une rangée de petits caissons de couleur (blanc, jaune, vert, blanc) qui monte vers la rue, et dessous un panneau vert sombre aux lettres turquoise. Je l'ai projetée depuis la caméra : le plan des enseignes est à 4,70 m de l'axe, le bras avance de 1,7 m, la rangée est entre 3,86 et 4,20 m, le panneau vert entre 3,10 et 3,50 m. Chaque enseigne est un caisson lumineux à deux faces, avec un cadre en aluminium et un chapeau. Les noms sont inventés, en lettres latines.</div>
  <div class="row">
    {fig('ref-grappe.png', 898, "La référence, en haut à droite : la potence, la rangée de carreaux, le panneau vert.")}
    {fig(f'{REN}/A-scene-coin.png', 898, "La même zone dans la scène, avec A.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/6-grappe/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle variante : A, B ou C, ou un mélange (par exemple la potence de A avec les enseignes de B) ?</li>
    <li><b>2</b>Les noms (Hakoniwa Sta., Mimi, Ito, Hinata, Kusunoki, Torimaru, Uta, Sakura, Hoshi) : je les garde ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>. C'est la référence : la rangée de carreaux de couleur au-dessus du panneau vert, sur le treillis brun ; et elle annonce la station depuis la rue. B garde la potence et donne de la vie à l'immeuble ; C est la plus simple, mais perd le treillis.</div>
</section>
</body></html>'''

out = SCENE / 'pages/8-grappe.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
