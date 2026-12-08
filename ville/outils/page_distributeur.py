# La planche du distributeur de gauche (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène,
# les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/15-distributeur.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_distributeur.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/12-distributeur'
REN = '../rendus/15-distributeur'
THEMES = [
    ('1-les-automates-des-gares', 'Les automates des gares', "Les billets, la recharge des cartes : des machines grises en rang, l'écran au milieu, les fentes et le bac en bas, le fronton au-dessus.", (1, 2, 3, 4, 5, 6)),
    ('2-dehors-sous-une-visiere', 'Dehors, sous une visière', "Sur les quais et devant les gares, la machine s'abrite : une visière, des joues, parfois une petite cabane.", (1, 2, 3, 4, 5, 6)),
    ('3-les-distributeurs-de-boissons', 'Les distributeurs de boissons', "Partout dans la rue : le bandeau, la vitrine éclairée des factices, les prix, les boutons, la trappe en bas, la poubelle de tri à côté.", (1, 2, 3, 4, 5, 6)),
    ('4-les-consignes', 'Les consignes', "Les casiers à pièces devant les gares : des portes numérotées, un bandeau rouge, parfois un toit.", (1, 2, 3, 4, 5, 6)),
    ('5-les-casiers-et-les-billets-de-banque', 'Les casiers à colis, les distributeurs de billets', "Les casiers récents ont un panneau de paiement à écran ; les distributeurs de billets, une niche et un écran.", (1, 2, 3, 4, 5, 6)),
    ('6-les-details', 'Les détails', "Les lecteurs de cartes, les fentes, les écrans, les modes d'emploi, les boîtiers des quais.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', "Comme la référence : l'automate de la gare", [
        "Une machine grise de 0,83 × 0,30 × 2,33 m, à 1,5 cm du mur, sur un socle en retrait et ses pattes. Le chapeau déborde ; sous le trait clair, le fronton porte le nom de la station et « Tickets », en gris clair à demi transparent : discret de loin, comme le fronton presque uni de la référence.",
        "À 1,42 m, la visière avance de 25 cm entre deux joues ; dessous, l'écran tactile au fond de sa niche, aux lignes vert d'eau ; sous la niche, à droite, le lecteur de cartes et sa diode ; au-dessus de la visière, à droite, la lampe d'appel rouge.",
        "La porte du bas, cachée par la barrière dans l'image : le mode d'emploi, l'interphone, la fente à pièces, la fente à billets, le bac des billets et de la monnaie, la serrure, les charnières ; l'étiquette du numéro sur le flanc droit, les ouïes sur le gauche."]),
    ('B', 'Le distributeur de boissons', [
        "Un distributeur de boissons de 0,83 × 0,60 × 1,83 m (Sorakaze, une marque inventée) : plus profond, il avance de 30 cm de plus que A sur le trottoir.",
        "Le bandeau lumineux ; la vitrine éclairée en trois rangées : dix-huit factices (des bouteilles, des canettes), leurs prix rouges, leurs boutons bleus ; le panneau des paiements (les pièces, les billets, la carte) ; la trappe de sortie et son volet fumé, le gobelet de la monnaie.",
        "Les flancs habillés à la marque ; à droite, la poubelle de tri des bouteilles et des canettes, sous les compteurs."]),
    ('C', 'La consigne automatique', [
        "Une consigne de 0,93 × 0,52 × 1,95 m, un peu plus large que A : elle reste à 20 cm du rideau de fer.",
        "Dix portes de trois tailles, numérotées de 101 à 110 : leur verrou électrique et sa diode (verte libre, rouge occupée), leur poignée, leurs fentes d'aération.",
        "Au milieu, le panneau de paiement : l'écran allumé où l'on choisit sa porte, les pièces, les billets, la carte ; le bandeau rouge lumineux en haut, les tarifs sur le flanc."]),
]

# la machine dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (0, 60, 150, 240)
def coin(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((500, 600), Image.LANCZOS)
coin(ref).save(SCENE / 'pages/ref-distributeur.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/15-distributeur/{v}-scene-camera.png').convert('RGB')
    coin(r, r.size[0] / 736).save(SCENE / f'rendus/15-distributeur/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/12-distributeur/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

DETAIL = {'A': "La visière et ses joues, l'écran dans sa niche, le lecteur de cartes, la lampe d'appel.",
          'B': "La vitrine : les factices, les prix, les boutons ; le panneau des paiements.",
          'C': "Le panneau de paiement, son écran ; les portes, leurs numéros, leurs verrous."}
BAS = {'A': "La porte du bas : le mode d'emploi, l'interphone, les fentes, le bac, la serrure.",
       'B': "La trappe de sortie, le gobelet de la monnaie, la poubelle de tri.",
       'C': "Les portes : les diodes, les poignées, les fentes d'aération."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-entier.png', 560, "Au studio, contre un mur : la machine entière.")}
    {fig(f'{REN}/{v}-detail.png', 1280, DETAIL[v])}
  </div>
  <div class="row tight" style="align-items:flex-start">
    {fig(f'{REN}/{v}-bas.png', 600, BAS[v])}
    {fig(f'{REN}/{v}-scene-trottoir.png', 860, "Dans la scène, depuis le trottoir, derrière la barrière.")}
    {fig(f'{REN}/{v}-scene-coin.png', 380, "Le bord gauche de la référence.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le distributeur de gauche</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dans la référence, à gauche, contre l'immeuble, entre le rideau de fer et les compteurs : une machine grise étroite, 0,83 m de large et 2,33 m de haut ; on voit son flanc droit, d'une trentaine de centimètres. Sous un chapeau qui déborde, un fronton gris presque uni, un trait clair ; à 1,42 m, une visière qui avance entre deux joues, et dessous un écran sombre en retrait, aux lignes vert d'eau ; un petit lecteur noir sous l'écran, une lampe rouge à droite. Le bas est caché par la barrière. Le volume gris était posé à 1,6 m du mur et 1 m trop à droite : la machine est recalée contre le mur. Je l'ai lue comme l'automate de la gare (A) ; je propose deux autres machines de rue à la même place : le distributeur de boissons (B), la consigne automatique (C).</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-distributeur.png', 500, "La référence : la machine grise, derrière la barrière.")}
    {fig(f'{REN}/A-scene-coin.png', 500, "La même zone dans la scène, avec A.")}
    {fig(f'{REN}/A-scene-trottoir.png', 860, "A dans la scène, depuis le trottoir.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/12-distributeur/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle machine : A, B ou C ?</li>
    <li><b>2</b>Pour A : je garde le fronton imprimé discret (le nom de la station, « Tickets »), ou je le laisse uni, comme dans la référence ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>. Sa silhouette est celle de la référence (le chapeau, la visière entre ses joues, l'écran en retrait, la lampe rouge) et elle raconte la gare ; B et C changent la silhouette et avancent sur le trottoir. B apporte la lumière et la couleur des rues japonaises ; C, la vie autour de la gare. Ensuite : les cônes.</div>
</section>
</body></html>'''

out = SCENE / 'pages/15-distributeur.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
