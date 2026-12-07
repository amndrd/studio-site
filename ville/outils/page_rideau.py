# La planche du grand rideau de fer et de son coffre (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/9-rideau.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_rideau.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/7-rideau'
REN = '../rendus/9-rideau'
THEMES = [
    ('1-les-rideaux-au-japon', 'Les rideaux au Japon', "Le soir et le dimanche, les rues se ferment : un rideau par boutique, souvent en deux travées, avec son coffre au-dessus.", (1, 2, 3, 4)),
    ('2-les-galeries-fermees', 'Les galeries fermées', "Dans les galeries souterraines et les passages, les rideaux s'alignent.", (1, 2, 3, 4)),
    ('3-les-lames-de-pres', 'Les lames de près', "Des lames de tôle profilées, au pas de 7 à 8 cm, rayées, peintes et repeintes.", (1, 2, 3, 4)),
    ('4-les-coffres-et-coulisses', 'Les coffres et les coulisses', "Le coffre cache le rouleau ; les lames glissent dans des coulisses en U.", (1, 2, 4, 5)),
    ('5-les-graffitis-en-bulles', 'Les graffitis en bulles', "Le « throw-up » : des lettres en bulles, un contour, parfois un remplissage, fait vite.", (1, 3, 4, 6)),
    ('6-les-rideaux-tagues', 'Les rideaux tagués', "Au Japon aussi, les rideaux fermés attirent les graffitis.", (1, 2, 3, 4)),
    ('7-les-peintures-de-rideau', 'Les peintures de rideau', "Des commerçants font peindre leur rideau : un tableau, leur nom, un clin d'œil.", (1, 3, 5, 6)),
    ('8-les-affiches', 'Les affiches', "Fermé exceptionnellement, à louer, merci de votre fidélité : les avis scotchés sur les lames.", (1, 2, 3, 4)),
]
VARIANTES = [
    ('A', 'Le rideau peint, comme la référence', [
        "Une tôle peinte en brun, salie, avec des coulures ; la face du coffre plus claire, sous la poutre sombre, comme dans la référence.",
        "Sur la travée de gauche, un graffiti en contour seul : MOGU, en grosses lettres en bulles, avec des coulures et une signature. Une petite signature sur la travée de droite.",
        "La barre basse peinte, son joint, deux poignées et une serrure par travée ; le seuil en béton."]),
    ('B', 'La tôle galvanisée, une boutique à louer', [
        "La tôle galvanisée brute, salie et coulée : le rideau le plus courant au Japon.",
        "Le même graffiti, rempli d'un dégradé orange-rose, avec un relief bleu nuit et des reflets.",
        "Sur la travée de droite, une affiche « For rent » scotchée (Hakoniwa Realty) et des autocollants ; un cadenas sur la barre basse. La boutique est vide."]),
    ('C', 'La peinture de rideau', [
        "La quincaillerie a fait peindre son rideau, comme beaucoup de commerçants japonais : Mori Hardware, un coucher de soleil sur la mer, le train de la ligne sur un pont.",
        "Les coulisses, le poteau et le coffre peints en vert ; une boîte aux lettres dans les lames ; une petite signature dans un coin.",
        "La plus colorée, mais elle s'éloigne de la référence."]),
]

# la référence, en bas à droite, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
ref.crop((432, 40, 736, 230)).resize((880, 550), Image.LANCZOS).save(SCENE / 'pages/ref-rideau.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/9-rideau/{v}-scene-camera.png').convert('RGB'); k = r.size[0] / 736
    r.crop((round(432 * k), round(40 * k), r.size[0], round(230 * k))).resize((880, 550), Image.LANCZOS).save(SCENE / f'rendus/9-rideau/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 208, 140, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/7-rideau/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row">
    {fig(f'{REN}/{v}-scene-camera.png', 898, "Dans la scène, par la caméra de la référence : le rideau est en bas à droite, derrière le poteau électrique.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 898, "Dans la scène, depuis le trottoir, face au rideau.")}
  </div>
  <div class="row">
    {fig(f'{REN}/{v}-trois-quarts.png', 898, "Au studio : le rideau et son coffre à leurs mesures, contre un pan de façade.")}
    <div class="col">
      <div class="row tight">{fig(f'{REN}/{v}-face.png', 443, "De face.")}{fig(f'{REN}/{v}-haut.png', 443, "Le coffre, la coulisse, la poutre.")}</div>
      <div class="row tight">{fig(f'{REN}/{v}-detail.png', 443, "De près : la barre basse, une poignée, la serrure, le seuil.")}{fig(f'{REN}/{v}-scene-coin.png', 443, "Le coin de la référence, dans la scène.")}</div>
    </div>
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le grand rideau de fer et son coffre</div>
  <div class="snote">07/12/2026 · 42 photos réelles en 8 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dans la référence, sous l'enseigne rouge et la grappe, l'immeuble de droite est fermé par un grand rideau de fer brun, en deux travées séparées par un poteau. Un graffiti en contour seul, de grosses lettres en bulles, couvre la travée de gauche. Au-dessus, la face plus claire du coffre, puis une poutre sombre. Je l'ai projeté depuis la caméra : les lames de 5,25 à 8,83 m de l'axe, le poteau du milieu vers 7 m, le bas à 0,25 m (sur un seuil de 10 cm), le haut des lames à 2,79 m, le coffre jusqu'à 3,02 m, la poutre jusqu'à 3,15 m. Le rideau est posé devant la façade : des lames profilées au pas de 75 mm, qui glissent dans des coulisses en U, et une barre basse avec son joint, deux poignées et une serrure par travée. Le climatiseur du bas pose maintenant ses jambes de force sur la poutre (avant, elles descendaient dans le coffre). Le graffiti et les noms sont inventés.</div>
  <div class="row">
    {fig('ref-rideau.png', 898, "La référence, en bas à droite : le rideau brun, le graffiti en contour, le coffre et la poutre.")}
    {fig(f'{REN}/A-scene-coin.png', 898, "La même zone dans la scène, avec A.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/7-rideau/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle variante : A, B ou C, ou un mélange (par exemple la tôle galvanisée de B avec le graffiti en contour de A) ?</li>
    <li><b>2</b>Le graffiti (MOGU) et les noms (Hakoniwa Realty, Mori Hardware) : je les garde ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>. C'est la référence : le brun, le contour en bulles, la face claire du coffre sous la poutre sombre. B raconte une boutique vide ; C met de la couleur dans la rue, mais s'éloigne de l'image.</div>
</section>
</body></html>'''

out = SCENE / 'pages/9-rideau.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
