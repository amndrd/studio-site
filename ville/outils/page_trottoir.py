# La planche du trottoir (scène 1, l'entrée du métro) : la recherche, les trois variantes dans la scène, rendues dans le style
# retenu (l'animé, rendu_2d.py style 1), les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/23-trottoir.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_trottoir.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/19-trottoir'
REN = '../rendus/23-trottoir'
THEMES = [
    ('1-les-trottoirs-japonais', 'Les trottoirs japonais', "Devant les gares et dans les rues commerçantes : de grandes dalles grises, des pavés, et la bande jaune qui mène à chaque entrée.", (1, 2, 6, 10, 12, 13)),
    ('2-les-dalles-de-beton', 'Les dalles', "Des dalles de 30 à 60 cm, adoucies ou brutes ; des joints fins ; des dalles remplacées, plus claires que les autres.", (1, 3, 5, 6, 7, 8)),
    ('3-les-paves-autobloquants', 'Les pavés', "Les pavés de béton posés à joints décalés, gris mêlés de beige : le trottoir le plus courant des quartiers de Tokyo.", (1, 2, 3, 4, 5, 6)),
    ('4-les-bandes-podotactiles', 'Les bandes podotactiles', "Jaunes, à barrettes pour guider, à plots pour avertir : elles longent le trottoir, tournent vers l'entrée et s'arrêtent devant les portiques.", (1, 4, 7, 9, 11, 13)),
    ('5-les-bordures', 'Les bordures et les avaloirs', "La bordure de pierre ou de béton, en éléments de 60 à 100 cm ; l'avaloir : une grille dans le caniveau, une bouche dans la bordure.", (1, 2, 3, 5, 6, 7)),
    ('6-les-plaques-et-regards', 'Les plaques', "Les plaques d'égout japonaises, rondes et dessinées ; les plaques de câbles, carrées, à damier.", (2, 4, 5, 6, 8, 12)),
    ('7-les-trottoirs-uses', 'Les trottoirs usés', "Des dalles fendues, soulevées, reprises.", (1, 2)),
]
VARIANTES = [
    ('A', "Comme la référence : le granit", [
        "Des dalles de granit gris de 60 × 60 cm, adoucies, un peu brillantes, aux joints fins ; chacune a sa nuance. Elles entrent sous l'auvent jusqu'aux portiques, sur la même grille : les joints du trottoir continuent dans l'entrée.",
        "La bordure de granit clair, en éléments de 90 cm, l'arête côté route arrondie.",
        "Les deux avaloirs de la référence, à gauche et à droite de l'entrée : la grille de fonte dans le caniveau, la bouche ouverte dans la face de la bordure."]),
    ('B', 'Le trottoir de Tokyo : les pavés et les bandes jaunes', [
        "Des pavés de béton de 20 × 10 cm posés à joints décalés, gris mêlés de quelques beiges.",
        "La bande de guidage jaune, à barrettes, longe le trottoir ; au croisement, une dalle à plots ; la branche tourne vers l'allée du milieu des portiques et finit par une rangée de plots devant eux. Les pavés sont coupés autour.",
        "La bordure de béton en blocs de 60 cm ; une plaque d'égout ronde au dessin inventé (le blason de Hakoniwa, un petit jardin carré) et une plaque de câbles à damier près du pilier."]),
    ('C', 'Le vieux trottoir', [
        "Des dalles de béton de 30 × 30 cm, fatiguées : quelques-unes remplacées, plus claires ; d'autres ont bougé ; des fentes qui courent sur deux ou trois dalles ; des chewing-gums écrasés, plus nombreux près de la bordure.",
        "Une reprise au bitume entre la bordure et l'entrée, un peu plus haute que les dalles.",
        "La bordure de béton en blocs de 60 cm, écornée par endroits ; un regard de fonte rectangulaire près de la bordure."]),
]

# le sol dans la référence, et la même zone dans le rendu de chaque variante par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (0, 190, 736, 345)
def sol(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((1820, 383), Image.LANCZOS)
sol(ref).save(SCENE / 'pages/ref-trottoir.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/23-trottoir/{v}-camera.png').convert('RGB')
    sol(r, r.size[0] / 736).save(SCENE / f'rendus/23-trottoir/{v}-sol.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

src = json.loads((SCENE / 'recherche/19-trottoir/sources.json').read_text())
rech = []
for dos, titre, note, choix in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in choix)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

PRES = {'A': "Depuis la route, contre la bordure : le granit, la bordure et sa bouche, l'avaloir de droite.",
        'B': "Depuis la route : les pavés, la bordure de béton ; au fond, la bande jaune et la plaque de câbles.",
        'C': "Depuis la route : la reprise au bitume, le regard, les chewing-gums ; la bordure écornée."}
ENTREE = {'A': "Vers les portiques : le granit entre sous l'auvent.", 'B': "Vers les portiques : la bande de guidage, le croisement, les plots.",
          'C': "Vers les portiques : les dalles fatiguées, les fentes."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  {fig(f'{REN}/{v}-sol.png', 1820, "Par la caméra de la référence : la même zone que la référence, en haut de la planche.")}
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-trottoir.png', 900, PRES[v])}
    {fig(f'{REN}/{v}-trottoir-entree.png', 900, ENTREE[v])}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le trottoir</div>
  <div class="snote">09/12/2026 · {len(src)} photos réelles en {len(THEMES)} thèmes · 3 variantes, à la vraie échelle · rendues dans le style retenu, l'animé</div>
  <div class="txt">La première des surfaces. Dans la référence : de grandes dalles grises un peu brillantes, d'environ 60 cm, qui entrent sous l'auvent jusqu'aux portiques ; une bordure de pierre claire en éléments d'environ 90 cm ; deux fentes sombres au pied de la bordure, à gauche et à droite de l'entrée : des avaloirs. Jusqu'ici, le trottoir et la bordure n'étaient que deux blocs lisses. Je propose le trottoir de la référence (A), le trottoir de Tokyo avec ses bandes jaunes (B), et un vieux trottoir de béton (C). La route viendra ensuite, à part.</div>
  {fig('ref-trottoir.png', 1820, "La référence : le sol, de la route aux portiques.")}
  {fig(f'{REN}/A-sol.png', 1820, "La même zone dans la scène, avec A, en animé.")}
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/19-trottoir/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel trottoir : A, B ou C ?</li>
    <li><b>2</b>Les bandes jaunes de B peuvent se poser sur A ou sur C : au Japon, il y en a devant presque toutes les entrées de gare. Je les ajoute ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A avec les bandes jaunes de B</b>. Le granit, c'est la référence ; son reflet donne de la matière à l'animé sans le charger. La bande jaune est un trait graphique qui mène l'œil vers l'entrée, et elle est vraie : on la trouve devant presque toutes les gares. C est plus vivant, mais les taches et les fentes se perdent à la distance de la caméra. Ensuite : la route (l'asphalte, les tirets à refaire comme dans la référence, les plaques), puis les murs.</div>
</section>
</body></html>'''

out = SCENE / 'pages/23-trottoir.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
