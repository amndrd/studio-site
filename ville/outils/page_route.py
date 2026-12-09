# La planche de la route (scène 1, l'entrée du métro) : la recherche, les trois variantes dans la scène, rendues dans le style
# retenu (l'animé, rendu_2d.py style 1), les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/24-route.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_route.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/20-route'
REN = '../rendus/24-route'
THEMES = [
    ('1-les-rues-de-tokyo', 'Les rues de Tokyo', "Les petites rues : un enrobé fin, une ligne au milieu ou au bord, des plaques partout, des reprises.", (1, 2, 3, 4, 5, 6)),
    ('2-l-asphalte', "L'asphalte", "De près : les gravillons clairs dans le liant noir ; l'enrobé neuf presque noir, le vieil enrobé gris clair.", (1, 3, 4, 6, 8, 9)),
    ('3-les-marquages', 'Les marquages', "La peinture thermocollée, un peu en relief ; les tirets, les lignes de rive, usés au passage des roues.", (1, 2, 3, 4, 5, 6)),
    ('4-les-caniveaux', 'Les caniveaux', "Le caniveau de béton en L, en éléments, le long de la bordure ; les grilles d'avaloir dedans.", (1, 2, 3, 4)),
    ('5-les-pistes-cyclables', 'Les voies cyclables', "Les marques de Tokyo : le vélo blanc et la flèche, sur un fond bleu ou avec des chevrons bleus, dans le sens de la circulation.", (1, 2, 3, 4, 5)),
    ('6-les-reprises', 'Les reprises et les fissures', "Les tranchées rebouchées des réseaux, plus sombres ; les fissures pontées au bitume, noires et brillantes.", (1, 2, 3, 4, 5)),
    ('7-les-plaques-de-chaussee', 'Les plaques de chaussée', "Les plaques d'égout dans la chaussée, souvent dans un carré d'enrobé plus neuf.", (1, 2, 3, 4, 5, 6)),
    ('8-l-asphalte-drainant', "L'enrobé drainant", "Poreux, sombre, mat : l'eau le traverse ; il ne brille pas sous la pluie.", (1, 2)),
]
VARIANTES = [
    ('A', "Comme la référence : l'enrobé fin", [
        "Un enrobé fin gris bleuté, un peu brillant, au grain clair ; des nappes plus claires ou plus sombres, comme la pose les laisse ; les traces polies des roues dans la voie ; la crasse qui s'amasse contre la bordure.",
        "La ligne discontinue de la référence, mesurée sur l'image : des tirets de 77 cm pour 88 cm d'espace, larges de 14 cm, en peinture thermocollée de 3 mm, à peine usée. (Jusqu'ici : des tirets de 3 m.)",
        "Deux fissures pontées au bitume. Les avaloirs du trottoir sont maintenant ouverts dans la chaussée : on voit le noir sous la grille."]),
    ('B', 'La rue de Tokyo : le caniveau et la voie cyclable', [
        "Un enrobé drainant, poreux, plus sombre et mat : celui des rues de Tokyo refaites depuis vingt ans.",
        "Le caniveau de béton en L le long de la bordure, 50 cm, en éléments de 2 m ; les grilles d'avaloir dedans.",
        "Les marques bleues de la voie cyclable tous les 8 m, dans le sens de la circulation (on roule à gauche) : la flèche et le vélo blanc."]),
    ('C', 'La rue rapiécée', [
        "Un vieil enrobé, éclairci par le soleil ; une tranchée rebouchée en enrobé neuf, de la bordure vers le milieu, qui a coupé un tiret.",
        "Une plaque d'égout dans son carré d'enrobé neuf ; des fissures pontées qui serpentent et se ramifient ; trois rustines ; une tache d'huile.",
        "Les tirets passés, usés par plaques."]),
]

# la chaussée dans la référence, et la même zone dans le rendu de chaque variante par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (0, 215, 736, 345)
def sol(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((1820, 321), Image.LANCZOS)
sol(ref).save(SCENE / 'pages/ref-route.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/24-route/{v}-camera.png').convert('RGB')
    sol(r, r.size[0] / 736).save(SCENE / f'rendus/24-route/{v}-sol.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

src = json.loads((SCENE / 'recherche/20-route/sources.json').read_text())
rech = []
for dos, titre, note, choix in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in choix)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

PRES = {'A': "Depuis le milieu de la route : la voie, les tirets courts, les traces des roues, la bordure.",
        'B': "Depuis le milieu de la route : le caniveau en L, les marques cyclables.",
        'C': "Depuis le milieu de la route : la tranchée, la plaque dans son carré neuf, les fissures."}
ENTREE = {'A': "Contre la bordure : l'avaloir de droite, ouvert dans la chaussée ; le bord sali.",
          'B': "Contre la bordure : le caniveau, ses éléments, la grille dedans.",
          'C': "Contre la bordure : les fissures pontées, la tache d'huile."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  {fig(f'{REN}/{v}-sol.png', 1820, "Par la caméra de la référence : la même zone que la référence, en haut de la planche.")}
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-route.png', 900, PRES[v])}
    {fig(f'{REN}/{v}-route-bordure.png', 900, ENTREE[v])}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · la route</div>
  <div class="snote">09/12/2026 · {len(src)} photos réelles en {len(THEMES)} thèmes · 3 variantes, à la vraie échelle · rendues dans le style retenu, l'animé</div>
  <div class="txt">La deuxième surface. Dans la référence : un enrobé fin gris bleuté au grain clair, un peu brillant ; une ligne blanche discontinue de tirets courts, que j'ai mesurés sur l'image (77 cm de tiret pour 88 cm d'espace, à 2,2 m de la bordure) ; les deux avaloirs au pied de la bordure ; pas de caniveau visible. Jusqu'ici, la route n'était qu'un bloc lisse, avec des tirets de 3 m. Je propose la route de la référence (A), une rue de Tokyo avec son caniveau et sa voie cyclable (B), et une rue rapiécée (C). Le trottoir est maintenant celui retenu, le granit.</div>
  {fig('ref-route.png', 1820, "La référence : la chaussée, de la ligne discontinue à la bordure.")}
  {fig(f'{REN}/A-sol.png', 1820, "La même zone dans la scène, avec A, en animé.")}
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/20-route/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle route : A, B ou C ?</li>
    <li><b>2</b>On peut mêler : le caniveau en L de B sous la route de A, ou une tranchée et une plaque de C dans A. Tu en veux ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>, la route de la référence : l'enrobé bleuté prend bien la lumière du soir dans l'animé, et les tirets courts font le rythme du bas de l'image. J'y ajouterais volontiers la plaque d'égout de C, dans son carré d'enrobé neuf : un détail de Tokyo, sans charger. B change le bas de l'image (le bleu, le béton clair) ; C le salit beaucoup. Ensuite : les murs.</div>
</section>
</body></html>'''

out = SCENE / 'pages/24-route.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
