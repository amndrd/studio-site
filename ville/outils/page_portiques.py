# Les planches des portiques (scène 1, l'entrée du métro), exportées en PNG avec hero/synthese/export.mjs.
#   (défaut)  pages/2-portiques : la recherche, les trois variantes A, B, C au studio et dans la scène, la question.
#             Elle montre des photos de la recherche (Wikimedia Commons) : le PNG reste hors du dépôt.
#   melange   pages/3-portiques-melange : les trois mélanges M1, M2, M3 (le verre de C, la forme de A et de B, les couleurs de C).
# usage : python3 ville/outils/page_portiques.py [échelle] [melange]
import html, json, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
MELANGE = 'melange' in sys.argv[2:]
def e(s): return html.escape(s, quote=True)

REC = '../recherche/1-portiques'
REN = '../rendus/3-portiques-melange' if MELANGE else '../rendus/2-portiques'
THEMES = [
    ('1-japon-la-rangee-de-face', 'Japon : la rangée, vue de face', "C'est notre vue. Les caissons sont longs et bas (1 m). Un écran à chaque bout : une flèche verte ou un sens interdit rouge.", (1, 3, 5, 8)),
    ('2-japon-les-details', 'Japon : les détails', "Le lecteur de carte est sur le pan incliné, avec la fente à billets à côté. Les portillons en demi-lune sortent des flancs.", (3, 4, 5, 8)),
    ('3-ailes-rouges', 'Taipei, Hong Kong : les ailes rouges', "Des caissons en inox, et des ailes triangulaires en plastique rouge qui se rejoignent au milieu de l'allée.", (2, 5, 6, 8)),
    ('4-vantaux-et-portillons', 'Hong Kong récent, Londres : les vantaux', "Des caissons fins et sombres, et des vantaux plus hauts que les caissons (verre, ou caoutchouc à Londres).", (1, 2, 3, 5)),
    ('5-la-lumiere', 'La lumière', "Un hall plus sombre que la rue. Le soleil rasant entre par l'ouverture et pose des bandes au sol, comme dans la référence.", (2, 3, 4, 6)),
]
VARIANTES = [
    ('A', 'Japon', [
        "Des caissons de 1,45 m, avec une tête en résine bleu-gris (celui des anciennes lignes de Tokyo) sur un corps en inox brossé.",
        "Sur le pan incliné : le lecteur de carte (une cible bleue) et la fente à billets (cadre jaune).",
        "Au bout : un écran avec une flèche, ou un sens interdit, et une petite lampe d'état sur le dessus.",
        "Les portillons en demi-lune sont montrés fermés. Au Japon, ils restent rentrés au repos : l'allée est ouverte, et ils ne sortent que si la carte est refusée."]),
    ('B', 'Ailes rouges', [
        "Des caissons de 1,25 m tout en inox brossé, avec un dessus en caoutchouc noir et un lecteur jaune sur le pan avant.",
        "Sur la face avant : l'écran, et sous lui une plaque de consignes jaune.",
        "Des ailes triangulaires en plastique rouge translucide sont fermées au milieu de l'allée. C'est la plus graphique des trois : le rouge ressort sur le bleu de l'ombre."]),
    ('C', 'Vantaux de verre', [
        "Des caissons fins (24 cm) laqués bleu nuit, avec la face avant penchée et un chapeau en inox. Le lecteur est sur le dessus.",
        "Un liseré lumineux court le long de chaque allée, aux couleurs de la ligne (ici orange).",
        "Les vantaux de verre montent à 1,30 m, avec une bande sablée pour qu'on les voie. Le plus récent des trois, et le plus sobre."]),
]

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 208, 140, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:860px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/1-portiques/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

MELANGES = [
    ('M1', 'La tête de A', [
        "La forme de A : un corps de 1,45 m et une tête posée dessus, avec l'écran sur la face avant et le lecteur sur le pan incliné. Corps et tête sont laqués bleu nuit, séparés par une bande d'inox.",
        "De A encore : la grille d'aération en bas, la fente à billets à côté du lecteur, et la petite lampe d'état sur le dessus.",
        "De B : la plaque de consignes sur la face avant, ici en inox.",
        "De C : le chapeau d'inox sur le dessus, le liseré orange le long des allées, le lecteur sombre à cible bleue, et les vantaux de verre."]),
    ('M2', 'Le bloc de B', [
        "Le profil de B : un seul bloc de 1,35 m, avec un long pan incliné à l'avant pour le lecteur, et l'arrière coupé en biais. Il est laqué bleu nuit.",
        "De A : le joint entre le corps et la tête devient une bande d'inox qui fait le tour du bloc. La fente à billets est à côté du lecteur.",
        "De C : le chapeau d'inox (à la place du caoutchouc de B), le liseré orange et les vantaux de verre.",
        "C'est le plus simple des trois : ni grille, ni lampe."]),
    ('M3', 'La tête de A, le corps en inox', [
        "La même forme que M1, mais le corps reste en inox brossé, comme dans A et B. Seule la tête est laquée bleu nuit, et le joint noir de A la sépare du corps.",
        "C'est le plus clair des trois : dans l'ombre de l'entrée, l'inox prend la lumière et le bleu nuit ne reste qu'en haut."]),
]
if MELANGE: VARIANTES = MELANGES

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row tight">
    <figure>{img(f'{REN}/{v}-trois-quarts.png', 1000)}<figcaption class="cap">Au studio, de trois quarts : trois unités de deux caissons, et deux allées.</figcaption></figure>
    <div class="col">
      <figure>{img(f'{REN}/{v}-face.png', 496)}<figcaption class="cap">De face, comme depuis la rue.</figcaption></figure>
      <figure>{img(f'{REN}/{v}-detail.png', 496)}<figcaption class="cap">Le lecteur et l'écran.</figcaption></figure>
    </div>
  </div>
  <div class="row tight">
    <figure>{img(f'{REN}/{v}-allee.png', 496)}<figcaption class="cap">Depuis l'allée, côté quais.</figcaption></figure>
    <figure>{img(f'{REN}/{v}-scene-trottoir.png', 560)}<figcaption class="cap">Dans la scène, depuis le trottoir, sous l'auvent.</figcaption></figure>
    <figure>{img(f'{REN}/{v}-scene-camera.png', 728)}<figcaption class="cap">Dans la scène, par la caméra de la référence (détail).</figcaption></figure>
  </div>
</section>''')

if MELANGE:
    entete = f'''<section>
  <div class="stitle">Scène 1, l'entrée du métro · les portiques, le mélange</div>
  <div class="snote">07/12/2026 · ta demande : garder le verre de C, mélanger la forme de A et de B, garder les couleurs de C · 3 mélanges</div>
  <div class="txt">Les trois gardent de C les vantaux de verre, le bleu nuit, l'inox et le liseré orange. Ils changent par la forme : M1 et M3 prennent la tête de A, M2 prend le bloc de B. M1 et M3 ne diffèrent que par le corps, laqué ou en inox. Le lecteur est celui de C, sombre avec une cible bleue, mais posé sur le pan incliné comme dans A et B.</div>
</section>'''
    question = '''<section>
  <div class="stitle">La question</div>
  <ol class="z">
    <li><b>1</b>Quel mélange : M1, M2 ou M3, ou un détail à changer ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>M1</b>. Il garde le plus de A, donc de Tokyo, et le bleu nuit de C d'un bout à l'autre ; dans l'ombre de l'entrée, la bande d'inox et le liseré orange dessinent les caissons. M3 est le plus lisible de loin, M2 le plus calme.</div>
</section>'''
    page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}}</style>
</head><body>
{entete}
{''.join(vars_)}
{question}
</body></html>'''
    out = SCENE / 'pages/3-portiques-melange.html'
    out.write_text(page); print('écrit', out)
    subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
    sys.exit()

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · les portiques</div>
  <div class="snote">07/12/2026 · 36 photos réelles en 5 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dans la référence, quatre unités de deux caissons accolés ferment le fond de l'entrée. J'ai gardé cette disposition, et je propose trois façons de faire les caissons. Chaque caisson sert l'allée de son côté : le lecteur d'entrée est à droite de celui qui entre, et celui de sortie à droite de celui qui sort. Les allées font entre 0,55 et 1 m.</div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/1-portiques/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">La question</div>
  <ol class="z">
    <li><b>1</b>Quelle variante : A, B ou C, ou un mélange (par exemple la tête de A avec les ailes de B) ?</li>
    <li><b>2</b>Pour A : les portillons rentrés, comme au Japon au repos, ou fermés ?</li>
  </ol>
  <div class="txt">Le nom de la station, puisque tu me laisses choisir : <b>Hakoniwa</b>, « le jardin miniature » en japonais (une ville en modèle réduit, comme le site). La ligne et ses couleurs viendront avec les panneaux.</div>
</section>
</body></html>'''

out = SCENE / 'pages/2-portiques.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
