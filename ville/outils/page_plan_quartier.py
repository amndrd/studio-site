# La planche du plan du quartier (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène,
# les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/20-plan-quartier.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_plan_quartier.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/17-plan-quartier'
REN = '../rendus/20-plan-quartier'
THEMES = [
    ('1-les-plans-des-gares', 'Les plans des gares', "Le plan du quartier à la sortie d'une gare japonaise : la carte, les sorties numérotées, l'index des lieux.", (1, 2, 3, 4, 5, 6)),
    ('2-les-vitrines-sur-pieds', 'Les vitrines sur pieds', "Le plan sous verre dans un cadre d'aluminium, sur deux pieds, au bord du trottoir.", (1, 2, 3, 4, 5, 6)),
    ('3-les-totems', 'Les totems', "Le plan sur un totem posé au sol, sombre, souvent éclairé de l'intérieur.", (1, 2, 3, 4, 5, 6)),
    ('4-les-plans-peints-des-quartiers', 'Les plans peints des quartiers', "Le vieux plan de l'association du quartier : la tôle peinte, les poteaux, le petit toit ; passé.", (1, 2, 3, 4, 5, 6)),
    ('5-les-cartes', 'Les cartes', "Les îlots, les parcelles, les rues nommées, le quadrillage de repérage, le nord, l'échelle.", (1, 2, 3, 4, 5, 6)),
    ('6-les-index-et-les-pictogrammes', 'Les index et les pictogrammes', "Les listes des lieux par couleur, les pictogrammes des services de la gare.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', 'Comme la référence : la vitrine sur pieds', [
        "Relevé sur la référence : un panneau perpendiculaire à la façade, la face vers l'entrée, à l'angle de l'immeuble ; son chant gauche, sombre, se voit (7 cm de profondeur). 2,37 × 0,97 m, de 1,22 à 2,19 m de haut, dont 1,08 m devant l'angle, sur le trottoir.",
        "Une vitrine d'aluminium : le fond, le cadre, la vitre tenue par une lèvre, deux serrures, un chapeau ; deux pieds de tube carré sur leurs platines boulonnées, à 2 cm du mur de l'entrée.",
        "Le plan de la station Hakoniwa vu de la sortie 4 : les rues, les îlots et leurs parcelles, les deux lignes, les six sorties, 23 lieux numérotés (dont Kawase Cycle et Kissa Akane, à côté de la sortie), l'index par couleur, le quadrillage, le nord, l'échelle, « You are here »."]),
    ('B', 'Le totem lumineux', [
        "Le même plan rétroéclairé, dans un totem gris sombre qui descend jusqu'au trottoir ; la face du socle porte le nom de la station, la sortie 4 et les services (ascenseurs, toilettes, consignes, bus, taxi).",
        "Plus moderne et plus visible le soir ; il ferme le coin sous le plan, que la référence laisse ouvert."]),
    ('C', 'Le vieux plan peint du quartier', [
        "Une tôle peinte dans un cadre de cornières vertes, sur deux poteaux ronds scellés, sous un petit toit de tôle ; un peu de rouille.",
        "Le plan de l'association du quartier (1994) : les îlots en couleurs tendres, les petites maisons, les noms peints ; en bas, les plaques des commerçants qui l'ont payé (Kawase Cycle, Kissa Akane, Hoshi Dental…). Passé par le soleil."]),
]

# le plan dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (150, 60, 260, 240)
def coin(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((330, 540), Image.LANCZOS)
coin(ref).save(SCENE / 'pages/ref-plan-quartier.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/20-plan-quartier/{v}-scene-camera.png').convert('RGB')
    coin(r, r.size[0] / 736).save(SCENE / f'rendus/20-plan-quartier/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/17-plan-quartier/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

DETAIL = {'A': "De près : la carte sous la vitre, « You are here » à la sortie 4, l'index.",
          'B': "De près : la carte rétroéclairée, l'index.",
          'C': "De près : la peinture passée, les noms, les plaques des commerçants."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-face.png', 900, "Au studio, de face, depuis l'entrée.")}
    {fig(f'{REN}/{v}-detail.png', 900, DETAIL[v])}
  </div>
  <div class="row tight" style="align-items:flex-start">
    {fig(f'{REN}/{v}-biais.png', 690, "Au studio, depuis le trottoir.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 690, "Dans la scène, depuis le trottoir.")}
    {fig(f'{REN}/{v}-scene-coin.png', 330, "La même zone que la référence.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le plan du quartier</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Quatrième des éléments de l'immeuble de gauche. À l'angle de l'entrée, la référence montre un panneau blanc à bandeau sombre, de biais : ses bords fuient vers le point de fuite, il est donc perpendiculaire à la façade, la face tournée vers l'entrée. Je l'ai relevé au pixel et j'ai dessiné le plan du quartier autour de la station Hakoniwa, avec les lieux déjà posés dans la scène. Je propose la vitrine sur pieds de la référence (A), un totem lumineux (B) et le vieux plan peint de l'association du quartier (C).</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-plan-quartier.png', 330, "La référence : le plan à l'angle de l'entrée.")}
    {fig(f'{REN}/A-scene-coin.png', 330, "La même zone dans la scène, avec A.")}
    {fig(f'{REN}/A-scene-trottoir.png', 1000, "A dans la scène, depuis le trottoir.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/17-plan-quartier/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel plan : A, B ou C ?</li>
    <li><b>2</b>Je le laisse dépasser de l'angle sur le trottoir (1,08 m), comme dans la référence, ou je le recule entièrement dans l'entrée ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>, la vitrine de la référence : la bonne silhouette, et on lit le plan de près. B est plus lumineux le soir, mais il ferme le coin sous le plan. C est le plus attachant (les commerçants du quartier), mais moins « gare ». Ensuite : les panneaux suspendus, avec le bandeau brun de la façade.</div>
</section>
</body></html>'''

out = SCENE / 'pages/20-plan-quartier.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
