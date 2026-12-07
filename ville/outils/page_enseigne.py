# La planche de l'enseigne verticale rouge (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/7-enseigne.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_enseigne.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/5-enseigne'
REN = '../rendus/7-enseigne'
THEMES = [
    ('1-les-rues-du-japon', 'Les rues du Japon', "Les enseignes en drapeau s'empilent le long des façades : on les lit de loin, dans l'axe de la rue.", (1, 2, 3, 6)),
    ('2-les-immeubles-a-etages', 'Les immeubles à étages', "Un immeuble, une enseigne : un bandeau par locataire, avec son étage (2F, 3F…). Bars, karaokés, izakayas.", (1, 2, 3, 5)),
    ('3-les-caissons-lumineux', 'Les caissons lumineux', "Un caisson en tôle, éclairé de l'intérieur, tenu à la façade par des consoles. Le modèle de la référence.", (1, 2, 3, 5)),
    ('4-les-lettres-empilees', 'Les lettres empilées', "En lettres latines, le nom se lit de haut en bas, une lettre sous l'autre.", (1, 2, 3, 4)),
    ('5-le-neon-a-hong-kong', 'Le néon à Hong Kong', "Les grandes enseignes en néon au-dessus de la rue, tenues par des cadres en acier et des tirants.", (1, 2, 3, 6)),
    ('6-le-neon-de-pres', 'Le néon de près', "Des tubes de verre qui suivent le contour des lettres, posés sur un panneau peint, souvent sur deux rangs.", (1, 3, 4, 6)),
    ('7-les-potences', 'Les potences', "Les consoles et les potences qui tiennent une enseigne en drapeau.", (1, 2, 3)),
    ('8-l-usure', "L'usure", "La rouille, la peinture passée, les coulures : une enseigne vit dehors.", (1, 2, 3, 4)),
]
VARIANTES = [
    ('A', 'Un caisson lumineux, comme la référence', [
        "Un caisson de 3,0 × 0,85 × 0,28 m en tôle peinte rouge, avec un chapeau contre la pluie, une trappe de visite au bout et deux anneaux de levage.",
        "Les deux faces sont sombres, avec un filet crème. On y lit Akane en grandes lettres empilées : un kissa, un café à l'ancienne du 2e étage (« akane » est le rouge du ciel au couchant).",
        "Trois consoles en U le tiennent à la façade. C'est la construction de la référence : la face sombre vers l'entrée, le bout rouge."]),
    ('B', 'Le néon de Hong Kong', [
        "Une tôle peinte en noir dans un cadre en tubes carrés, de 3,5 m de haut.",
        "Les lettres RAMEN sont peintes en crème, et leur contour est doublé de tubes de néon rouges, posés sur des supports en verre, avec leurs électrodes. En haut, un rond ambre et le nom du restaurant, Nami (« la vague »).",
        "Deux bras, deux tirants avec leurs ridoirs, et le transformateur du néon sur la façade. La plus vivante le soir, mais elle tire la scène vers Hong Kong."]),
    ('C', "L'enseigne d'un immeuble à étages", [
        "Un caisson rouge de 4,1 m, comme ceux des immeubles à étages de Tokyo : le nom de l'immeuble en haut (Hakoniwa Bldg. No. 2), puis un bandeau lumineux par locataire, du 7e au 2e étage.",
        "Un salon de coiffure (Ame), un mahjong (Sansui), un bar (Moss), un izakaya (Kumo), un karaoké (Tanuki), et le kissa Akane en bas. Tous inventés.",
        "Quatre consoles. Dans le cadre de la référence, on ne voit que les bandeaux du bas."]),
]

# le coin en haut à droite : la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
ref.crop((560, 0, 736, 150)).resize((880, 750), Image.LANCZOS).save(SCENE / 'pages/ref-enseigne.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/7-enseigne/{v}-scene-camera.png').convert('RGB'); k = r.size[0] / 736
    r.crop((round(560 * k), 0, r.size[0], round(150 * k))).resize((880, 750), Image.LANCZOS).save(SCENE / f'rendus/7-enseigne/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 208, 140, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/5-enseigne/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row">
    {fig(f'{REN}/{v}-scene-camera.png', 898, "Dans la scène, par la caméra de la référence : l'enseigne sort du cadre en haut à droite.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 898, "Dans la scène, depuis le trottoir, sous l'enseigne.")}
  </div>
  <div class="row">
    {fig(f'{REN}/{v}-trois-quarts.png', 898, "Au studio : l'enseigne à sa vraie hauteur, le bas à 3,20 m.")}
    <div class="col">
      <div class="row tight">{fig(f'{REN}/{v}-face.png', 443, "De face.")}{fig(f'{REN}/{v}-bout.png', 443, "Depuis la rue : le bout et les fixations.")}</div>
      <div class="row tight">{fig(f'{REN}/{v}-detail.png', 443, "De près : le bas, les consoles.")}{fig(f'{REN}/{v}-scene-coin.png', 443, "Le coin de la référence, dans la scène.")}</div>
    </div>
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · l'enseigne verticale rouge</div>
  <div class="snote">07/12/2026 · 42 photos réelles en 8 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dans la référence, l'enseigne rouge en haut à droite est une enseigne en drapeau, perpendiculaire à la façade de l'immeuble de droite. Je l'ai projetée depuis la caméra : son bas est horizontal, à 3,20 m ; elle avance d'environ 0,9 m et sort du cadre par le haut. On voit sa face sombre, tournée vers l'entrée, et son bout rouge. Dans les trois variantes, des consoles boulonnées la tiennent à la façade, et une gaine électrique rejoint un boîtier sur le mur. Les marques sont inventées, en lettres latines. Le coffre du rideau de fer (encore un volume gris) descend à 3,12 m, comme dans la référence, pour laisser passer l'enseigne.</div>
  <div class="row">
    {fig('ref-enseigne.png', 898, "La référence, en haut à droite : la face sombre, le bout rouge, le bas horizontal.")}
    {fig(f'{REN}/A-scene-coin.png', 898, "La même zone dans la scène, avec A.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/5-enseigne/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle variante : A, B ou C, ou un mélange (par exemple le caisson de A avec un néon, ou C avec d'autres locataires) ?</li>
    <li><b>2</b>Les noms (Akane, Ramen Nami, Hakoniwa Bldg. et ses locataires) : je les garde ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>. C'est la référence : la face sombre et le bout rouge se lisent comme dans l'image, et elle reste discrète à côté du nom de la station. C donne plus de vie à l'immeuble ; B tire la scène vers Hong Kong.</div>
</section>
</body></html>'''

out = SCENE / 'pages/7-enseigne.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
