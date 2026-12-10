# La planche de la scène 5, le quai du métro, élément 3 : la voie. La référence, la recherche, les trois variantes (A comme
# la référence et la ligne Ginza, B la voie sur dalle de Tokyo, C le ballast), chacune par la caméra de la référence, le bord
# du quai, la voie de près, l'entrée du tunnel, rendues en animé ; les questions.
# Écrit ville/scenes/5-quai-du-metro/pages/4-la-voie.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Pinterest, Wikimedia Commons) : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_quai_voie.py [échelle]
import html, json, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/5-quai-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/3-la-voie'
REN = '../rendus/4-la-voie'
PHOTOS = [('1-les-voies-du-metro-de-tokyo/02.jpg', "A · Ueno, ligne Ginza : la voie sombre au pied du quai, le troisième rail le long du mur d'en face."),
          ('2-le-troisieme-rail/01.jpg', "A · Des traverses de bois, le troisième rail sur ses isolateurs, sa planche par-dessus."),
          ('4-la-dalle-et-les-traverses/06.jpg', "B · La voie sur dalle : les blocs de béton dans leurs bottes de caoutchouc, avant le coulage."),
          ('3-la-catenaire-rigide/05.jpg', "B · Le rail de courant rigide, suspendu sous la voûte par des potences."),
          ('2-le-troisieme-rail/04.jpg', "C · Milan : une voie de métro sur ballast, ses traverses de béton."),
          ('2-le-troisieme-rail/09.jpg', "C · Vienne : le troisième rail moderne, pris par-dessous, sous son capot jaune.")]
VARIANTES = [
    ('a', 'A · Comme la référence et la ligne Ginza : le bois, le troisième rail sous sa planche', [
        "Des traverses de bois de 20 × 15 cm, serrées (une tous les 55 cm), sur une dalle sombre. Les rails de 50 kg/m sont posés sur des selles d'acier tenues par quatre crampons ; ils sont rouillés, sauf le dessus, poli par les roues.",
        "Le courant passe par un troisième rail, du côté du mur d'en face, comme sur la ligne Ginza. Il est posé sur des isolateurs de porcelaine (une traverse sur cinq, plus longue, les porte) et couvert d'une planche de bois sur ses pattes.",
        "Le mur d'en face est en béton sombre, avec deux rangées de câbles sur des consoles. C'est la plus proche de l'image : sombre, ancienne, un peu sale."]),
    ('b', 'B · La voie sur dalle de Tokyo : des blocs de béton, le rail de courant au plafond', [
        "Pas de traverses : des blocs de béton par paires, tous les 62,5 cm, noyés au ras d'une dalle claire dans leurs bottes de caoutchouc, avec une semelle et deux attaches sous chaque rail. Une rigole court au milieu pour l'eau.",
        "Le courant vient d'en haut, par un rail rigide en aluminium et son fil de cuivre, suspendu sous les poutres en travers et, dans les tunnels, tous les 5 m sous la voûte.",
        "Sous le bord du quai, un refuge de 30 cm (on s'y glisse si on tombe sur la voie). Le mur d'en face est en panneaux de béton, avec un chemin de câbles. C'est la plus récente et la plus claire."]),
    ('c', 'C · Le ballast : des traverses de béton, le troisième rail sous un capot ocre', [
        "Une voie sur ballast : des traverses de béton tous les 60 cm, des pierres de 4 à 5 cm entre elles et en talus jusqu'aux murs. Chaque rail est posé sur une semelle, avec deux attaches.",
        "Le troisième rail est moderne : pris par-dessous, sur des isolateurs pendus à des consoles, tous les 2,50 m, sous un capot ocre.",
        "Le mur d'en face est carrelé comme celui du quai, avec une rangée sombre au pied. C'est la plus « ferroviaire », et la plus texturée."]),
]
COMMUN = ("Dans les trois : l'écartement de 1,435 m, à 1,10 m sous le quai, comme sur la ligne Ginza. Les rails ont leur vrai profil. La voie file dans les "
          "deux tunnels, sur 40 m, avec une lampe chaude tous les 10 m. Pour qu'on la voie, une réglette penchée vers la voie, sur le mur d'en face, "
          "éclaire chaque travée (une vraie lampe, avec ses ombres). Le quai est celui que tu as retenu : le mur et le sol A, les piliers et le "
          "plafond A, les plaques vertes ; le mobilier reste en volumes gris.")

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'
def fig(src, w, cap, h=None):
    return f'<figure>{img(src, w, h, "th" if h else "")}<figcaption class="cap" style="width:{w}px">{e(cap)}</figcaption></figure>'

src = {s['fichier']: s for s in json.loads((SCENE / 'recherche/3-la-voie/sources.json').read_text())}
photos = ''.join(fig(f'{REC}/{f}', 282, cap, 330) for f, cap in PHOTOS)
lic = sorted({src[f]['licence'] for f, _ in PHOTOS if not f.startswith('0-pinterest')})

tete = (fig('../../../references/16-quai-de-metro-max-payne-tribute.jpeg', 436, "La référence 16.") +
        ''.join(fig(f'{REN}/{p}-reference.png', 436, nom.split(' : ')[0]) for p, nom, _ in VARIANTES))
sections = []
for p, nom, notes in VARIANTES:
    sections.append(f'''<section>
  <div class="stitle">{e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  {fig(f'{REN}/{p}-reference.png', 1820, "Par la caméra de la référence.")}
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{p}-bord.png', 590, "Du quai : le bord, la face du quai, la voie.")}
    {fig(f'{REN}/{p}-voie.png', 590, "De près : les rails, leurs attaches, le courant.")}
    {fig(f'{REN}/{p}-tunnel.png', 590, "Au bout du quai : l'entrée du tunnel, ses lampes.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 5, le quai du métro · élément 3 : la voie</div>
  <div class="snote">10/12/2026 · 3 variantes, à la vraie échelle · rendues en animé, éclairées par les vraies lampes du quai et de la voie</div>
  <div class="txt">Le troisième élément couvre la voie (les rails, les traverses, leurs attaches), la manière dont le courant arrive au train, la face du quai sur la voie, le mur d'en face, et l'intérieur des deux tunnels.</div>
  <div class="row" style="align-items:flex-start">{tete}</div>
  <div class="txt">Dans la recherche (4 épingles Pinterest, 31 photos de Wikimedia Commons : les voies du métro de Tokyo, le troisième rail, le rail de courant rigide, la voie sur dalle, les voies de Hong Kong), deux photos pour chaque variante.</div>
  <div class="row" style="align-items:flex-start">{photos}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}) ; les épingles Pinterest servent de référence seulement. Les liens sont dans recherche/3-la-voie/sources.json.</div>
  <div class="txt">{e(COMMUN)}</div>
</section>
{''.join(sections)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle voie : A, B ou C ? Ou un mélange, par exemple les traverses de bois de A avec le mur carrelé de C ?</li>
    <li><b>2</b>Les réglettes sur le mur d'en face : on les garde ? Elles sont hors du cadre, on ne voit que leur lumière sur la voie. Sans elles, la voie retombe dans le noir. La lumière sera reprise à l'élément 6.</li>
  </ol>
  <div class="txt">Ma préférence : A. Le bois serré, le troisième rail sous sa planche et le mur sombre font la voie de la référence, et ils vont avec les piliers et les caissons retenus. B est juste pour un métro récent, mais sa dalle claire et son rail au plafond éclairent trop le bas de l'image. C est belle de près, mais le ballast fait plus train de banlieue que métro de Tokyo.</div>
</section>
</body></html>'''

out = SCENE / 'pages/4-la-voie.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
