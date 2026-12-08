# La planche du poteau du trottoir (scène 1, l'entrée du métro) : la recherche, les trois variantes au studio et dans la scène,
# les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/14-poteau.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_poteau.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/11-poteau'
REN = '../rendus/14-poteau'
THEMES = [
    ('1-les-poteaux-des-rues', 'Les poteaux des rues japonaises', "Le paysage des rues : les poteaux de béton, leurs fils en grappes, leurs transformateurs ; à côté d'eux, des mâts d'acier plus minces.", (1, 2, 3, 4, 5, 6)),
    ('2-les-lampadaires-des-trottoirs', 'Les lampadaires des trottoirs', "Des mâts d'acier minces, souvent bruns ou gris, qui se courbent en haut pour porter la tête vers la rue.", (1, 2, 3, 4, 5, 6)),
    ('3-les-lampadaires-des-rues-commercantes', 'Les lampadaires des rues commerçantes', "Chaque rue commerçante a son lampadaire : un col de cygne, une lanterne, l'enseigne de la rue, des bannières, un haut-parleur.", (1, 2, 3, 4, 5, 6)),
    ('4-les-mats-minces', 'Les mâts minces', "Les panneaux de route et de rue sur des tubes d'acier : le mât étagé de la référence en est un cousin.", (1, 2, 3, 4, 5, 6)),
    ('5-les-fils-et-les-arrivees', 'Les fils et les arrivées', "Les câbles qui arrivent aux maisons : l'isolateur, la boucle d'égouttage, la crosse où le câble entre.", (1, 2, 3, 4, 5, 6)),
    ('6-ce-qu-on-accroche-aux-poteaux', "Ce qu'on accroche aux poteaux", "Les numéros, les adresses, les publicités, les consignes, les plaques de danger.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', 'Comme la référence : le lampadaire du trottoir', [
        "Le mât étagé de la référence, peint brun-noir satiné : Ø 114,3 mm jusqu'à 1,33 m au-dessus du trottoir, un cône de raccord, puis Ø 76,3 mm. Il est scellé dans le trottoir, à 33 cm de la bordure.",
        "À 4 m, il se courbe vers la rue et porte une tête LED plate de 52 cm, sa vasque dessous, sa cellule (l'allumage au crépuscule) dessus ; la tête est à 4,35 m.",
        "Au dos, tourné à l'opposé de la caméra : la trappe de visite et la plaque du numéro de l'arrondissement (inventé), sur deux colliers."]),
    ('B', 'Le lampadaire de la rue commerçante', [
        "Le même mât, jusqu'à 4,3 m ; au-dessus, un col de cygne et une lanterne carrée pendue, ses vitres dépolies, sa goutte de laiton.",
        "L'enseigne verticale de la rue (Ekimae Ginza, inventée) sur deux consoles, lisible des deux côtés, au-dessus de l'image ; un haut-parleur à pavillon pour la musique de la rue, tourné le long du trottoir.",
        "La plaque de l'association des commerçants au dos, comme celle de A."]),
    ('C', "Le petit poteau d'arrivée électrique", [
        "Le même mât, jusqu'à 5,6 m. Le fil de branchement arrive de l'autre côté de la rue, s'amarre sur un isolateur en bobine, fait une boucle d'égouttage et entre dans le mât par une crosse ; il descend dedans jusqu'à la trappe et repart sous le trottoir.",
        "À 4,25 m, un éclairage de sécurité (un « bōhan-tō ») sur une console, comme on en voit sur les poteaux des petites rues.",
        "Au dos : la plaque de la compagnie (Hakoniwa Power, inventée) et la plaque jaune « danger, haute tension »."]),
]

# le poteau dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (560, 0, 736, 280)
def coin(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((440, 700), Image.LANCZOS)
coin(ref).save(SCENE / 'pages/ref-poteau.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/14-poteau/{v}-scene-camera.png').convert('RGB')
    coin(r, r.size[0] / 736).save(SCENE / f'rendus/14-poteau/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/11-poteau/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

TETE = {'A': "La tête LED, sa vasque et sa cellule.", 'B': "Le col de cygne, la lanterne, l'enseigne de la rue ; le haut-parleur derrière.",
        'C': "L'amarrage, la boucle d'égouttage, la crosse ; l'éclairage de sécurité."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-entier.png', 540, "Au studio : le poteau entier, la rue à gauche.")}
    {fig(f'{REN}/{v}-tete.png', 1300, TETE[v])}
  </div>
  <div class="row tight" style="align-items:flex-start">
    {fig(f'{REN}/{v}-bas.png', 600, "Le dos : la trappe, la plaque, le cône de raccord.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 860, "Dans la scène, depuis la rue.")}
    {fig(f'{REN}/{v}-scene-coin.png', 380, "Le bord droit de la référence.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le poteau du trottoir</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dans la référence, le poteau de droite est un mât d'acier mince et sombre, pas un poteau électrique en béton (ceux-là font 30 à 40 cm) : 11 cm à la base, puis 7,5 cm au-dessus d'un cône de raccord, à 1,33 m du trottoir. Son pied le place à 33 cm de la bordure ; le volume gris était 30 cm plus loin et près de trois fois trop gros. Son haut sort de l'image, au-dessus de 3 m : les trois variantes gardent le même mât et changent ce qu'il porte. Je l'ai lu comme un lampadaire du trottoir (A), et j'en propose deux autres lectures : le lampadaire de la rue commerçante (B), le petit poteau d'arrivée électrique (C). Dans l'image de la référence, les trois sont identiques.</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-poteau.png', 440, "La référence : le mât étagé, à droite.")}
    {fig(f'{REN}/A-scene-coin.png', 440, "La même zone dans la scène, avec A.")}
    {fig(f'{REN}/A-scene-trottoir.png', 940, "A dans la scène, depuis la rue.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/11-poteau/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel poteau : A, B ou C, ou un mélange (par exemple la tête de A avec l'enseigne de B) ?</li>
    <li><b>2</b>Dans ta liste, c'était le « poteau électrique » : la référence montre un mât de lampadaire. Je garde un lampadaire (A ou B), ou tu préfères qu'il porte des fils (C) ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>. Le mât étagé de la référence est celui d'un lampadaire de trottoir, et la tête plate reste sobre au-dessus de l'entrée. B donne une rue commerçante, avec son enseigne et sa musique ; C raconte les fils de la ville, mais un vrai poteau de béton aurait été plus épais. Ensuite : le distributeur de gauche.</div>
</section>
</body></html>'''

out = SCENE / 'pages/14-poteau.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
