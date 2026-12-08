# La planche des barrières du trottoir (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène,
# les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/13-barriere.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_barriere.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/10-barriere'
REN = '../rendus/13-barriere'
THEMES = [
    ('1-les-barrieres-des-trottoirs', 'Les barrières des trottoirs', "Au Japon, une barrière sépare souvent le trottoir de la rue, un peu en retrait de la bordure : un tube, des barreaux, des poteaux scellés.", (1, 2, 3, 4, 5, 6)),
    ('2-les-barrieres-vertes-de-tokyo', 'Les barrières vertes de Tokyo', "Le vert sombre des trottoirs de Tokyo, ses arcs qui montent des poteaux, ses plaques d'arrondissement.", (1, 2, 3, 4, 5, 6)),
    ('3-devant-les-boutiques-et-les-gares', 'Devant les boutiques et les gares', "Les vélos appuyés contre elles, les distributeurs derrière, les entrées de gare : la barrière fait partie de la rue.", (1, 2, 3, 4, 5, 6)),
    ('4-les-tubes-blancs', 'Les tubes blancs', "Les glissières en tubes horizontaux, blanches, sur des poteaux à chapeau ; des bandes rouges et des catadioptres aux bouts.", (1, 2, 3, 4, 5, 6)),
    ('5-ce-qu-on-y-accroche', "Ce qu'on y accroche", "Des plaques, des affiches électorales, des consignes, des panneaux d'arrêt de bus : tout s'attache aux barrières.", (1, 2, 3, 4, 5, 6)),
    ('6-les-pieds-et-les-bouts', 'Les pieds et les bouts', "Les bouts cintrés, les poteaux scellés, les arceaux : là où on voit comment c'est fait.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', 'Comme la référence : le tube gris clair et ses barreaux', [
        "Un cadre en tube d'acier galvanisé peint gris clair (Ø 42,7 mm) : la main courante à 1 m au-dessus du trottoir, à hauteur d'œil comme dans la référence, qui se cintre aux deux bouts pour descendre en poteau.",
        "Des poteaux tous les 2 m, une lisse basse à 12 cm, des barreaux ronds (Ø 21,7 mm) tous les 15 cm ; les poteaux sont scellés dans le trottoir, un collier de mortier au pied.",
        "Deux barrières, placées par leurs pieds dans la référence : à gauche devant le distributeur (son bout cintré à 3,9 m de l'axe), à droite à côté du poteau électrique, qui sort par le bord de l'image."]),
    ('B', 'La barrière verte de Tokyo', [
        "Le vert sombre des trottoirs de Tokyo, plus bas (0,8 m) : dans chaque travée, deux arcs montent des poteaux vers la main courante, des barreaux au milieu.",
        "La plaque de l'arrondissement (inventé) est accrochée à la main courante par deux colliers, dans la travée qu'on voit : HAKONIWA WARD, les cyclistes priés de descendre de vélo, le numéro de la barrière.",
        "Les mêmes bouts cintrés, les mêmes scellements ; un peu de rouille sur la peinture verte."]),
    ('C', 'La glissière en tubes blancs', [
        "Une glissière de bord de route : des poteaux de Ø 60,5 mm à chapeau tous les 2 m, trois tubes horizontaux (Ø 48,6 mm) côté rue, sur des pattes boulonnées, cintrés vers le poteau au bout.",
        "Les poteaux des bouts portent des bandes rouges et blanches réfléchissantes et un catadioptre orange.",
        "Plus basse (0,8 m) et sans barreaux : elle laisse voir le distributeur derrière, mais elle ne répond plus aux barreaux de la référence."]),
]

# les deux barrières dans la référence (le bord gauche, le bord droit), et les mêmes zones dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
CG, CD = (0, 125, 170, 275), (566, 125, 736, 275)
def deux(im, k=1.0):
    g = im.crop(tuple(round(c * k) for c in CG)).resize((440, 388), Image.LANCZOS); d = im.crop(tuple(round(c * k) for c in CD)).resize((440, 388), Image.LANCZOS)
    out = Image.new('RGB', (898, 388), 'white'); out.paste(g, (0, 0)); out.paste(d, (458, 0)); return out
deux(ref).save(SCENE / 'pages/ref-barriere.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/13-barriere/{v}-scene-camera.png').convert('RGB')
    deux(r, r.size[0] / 736).save(SCENE / f'rendus/13-barriere/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/10-barriere/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-face.png', 1824, "Au studio, de face : une barrière de 4 m, deux travées.")}
  </div>
  <div class="row tight">
    {fig(f'{REN}/{v}-trois-quarts.png', 600, "De trois quarts, depuis la rue.")}
    {fig(f'{REN}/{v}-detail.png', 600, "La travée du bout, de près.")}
    {fig(f'{REN}/{v}-bout.png', 600, "Le bout cintré.")}
  </div>
  <div class="row tight">
    {fig(f'{REN}/{v}-pied.png', 600, "Le pied : le scellement dans le trottoir.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 1212, "Dans la scène, depuis la rue : la barrière de gauche, devant le distributeur.")}
  </div>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-scene-coin.png', 898, "Les deux bords de la référence, dans la scène.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · les barrières du trottoir</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">La référence montre deux barrières, chacune au bord de l'image : à gauche, devant le distributeur, une barrière en tube gris clair, dont la main courante se courbe pour descendre en poteau ; à droite, à côté du poteau électrique, le même bout cintré, qui repart hors de l'image. La main courante est à hauteur d'œil, 1 m au-dessus du trottoir ; des barreaux verticaux tous les 15 cm environ. Leurs pieds les placent à environ 1 m derrière la bordure (les volumes gris étaient au milieu du trottoir : je les ai avancés). J'en propose trois lectures : le tube gris et ses barreaux, comme la référence (A) ; la barrière verte de Tokyo et sa plaque (B) ; la glissière en tubes blancs (C). La même variante sert aux deux barrières.</div>
  <div class="row">
    {fig('ref-barriere.png', 898, "La référence : le bord gauche (la barrière devant le distributeur) et le bord droit (à côté du poteau).")}
    {fig(f'{REN}/A-scene-coin.png', 898, "Les mêmes zones dans la scène, avec A.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/10-barriere/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle barrière : A, B ou C, ou un mélange (par exemple le tube gris de A avec la plaque de B) ?</li>
    <li><b>2</b>Je les ai avancées à environ 1 m de la bordure, là où leurs pieds tombent dans la référence (les volumes gris étaient au milieu du trottoir). Ça te va ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>. C'est la référence : le tube clair, la main courante à hauteur d'œil, le bout cintré, les barreaux serrés ; elle reste discrète devant le distributeur. B raconte Tokyo, mais son vert et sa plaque attirent l'œil au bord de l'image ; C fait plus route que trottoir. Le pilier et l'armoire attendent aussi ton choix (je propose A pour les deux, ce sont eux dans ces rendus).</div>
</section>
</body></html>'''

out = SCENE / 'pages/13-barriere.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
