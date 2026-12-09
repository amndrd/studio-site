# La planche de la scène 5, le quai du métro, élément 2 : les piliers et le plafond. La référence, la recherche, les trois
# variantes (A comme la référence, B l'acier riveté de la ligne Ginza, C le Japon moderne), chacune par la caméra de la
# référence, à l'arrivée au pied de l'escalier, un pilier de près, le plafond, rendues en animé ; les questions.
# Écrit ville/scenes/5-quai-du-metro/pages/3-piliers-et-plafond.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Pinterest, Wikimedia Commons) : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_quai_piliers_plafond.py [échelle]
import html, json, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/5-quai-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/2-piliers-et-plafond'
REN = '../rendus/3-piliers-et-plafond'
PHOTOS = [('2-les-piliers-d-osaka-et-nagoya/02.jpg', "A · Osaka : des piliers carrés en béton peint, une ligne de tubes nus le long du quai."),
          ('3-les-plafonds-de-quai/01.jpg', "A · Les poutres de béton en travers, les réglettes de tubes nus entre elles."),
          ('1-les-piliers-de-la-ligne-ginza/06.jpg', "B · La ligne Ginza : des piliers d'acier riveté, peints vert sombre, sur un quai en courbe."),
          ('1-les-piliers-de-la-ligne-ginza/08.jpg', "B · La ligne Ginza : les profilés rivetés, les arcs d'acier entre les deux voies."),
          ('2-les-piliers-d-osaka-et-nagoya/08.jpg', "C · Osaka : des piliers ronds gainés d'inox, un plafond suspendu clair."),
          ('0-pinterest/04.jpg', "C · Un quai japonais récent : le plafond suspendu, une ligne de lumière continue, le noir sur la voie.")]
VARIANTES = [
    ('a', 'A · Comme la référence : le béton peint, les tubes nus, les caissons', [
        "Des piliers carrés de 36 cm en béton enduit, peints grège, aux arêtes chanfreinées, un peu de crasse au pied. Sur deux faces, à 2,10 m, une plaque sombre porte le numéro du pilier en vert Hotaru, de 1 au pied de l'escalier à 12 au fond, comme le « 5 » de la référence.",
        "Ils portent une poutre de béton de 44 cm. Dessous, dans une goulotte, courent des réglettes de deux tubes nus, quatre par travée. Entre le mur et la poutre, des caissons gris clair séparés par les poutres en travers, et dans chacun une lampe en tôle suspendue. Au-dessus de la voie, tout est peint en noir.",
        "C'est la plus proche de l'image, et la plus simple."]),
    ('b', "B · L'acier riveté de la ligne Ginza", [
        "Des piliers en H peints vert bouteille, rivetés, posés sur une platine boulonnée, avec un gousset de chaque côté sous la poutre. C'est la construction de la ligne Ginza (1927), la plus ancienne de Tokyo.",
        "La poutre est elle aussi en acier, à âme pleine avec ses raidisseurs, et des poutres en I partent vers le mur et vers la voie. Des réglettes nues courent sous la poutre, et dans chaque travée une autre pend sur deux chaînettes. Les numéros sont sur des plaques émaillées blanches à quatre rivets.",
        "C'est la plus ancienne et la plus chargée. L'acier sombre ajoute du mystère, et son vert rappelle celui de la ligne Hotaru."]),
    ('c', 'C · Le Japon moderne : des piliers ronds en inox, un plafond suspendu', [
        "Des piliers ronds de 50 cm gainés d'inox, avec une bague sombre en haut et en bas, comme à Osaka. Leurs numéros sont sur des plaques vert Hotaru aux coins arrondis, posées dos à dos.",
        "Un plafond suspendu de panneaux de 60 cm, à 2,99 m, cache la poutre. Deux lignes de lumière encastrées le parcourent sur toute la longueur. Côté voie, un bandeau blanc à filet vert le ferme ; au-delà, c'est le noir de la voie.",
        "C'est la plus propre et la plus claire, mais aussi la plus loin de la référence : plus de tubes nus, plus de caissons, et moins de mystère."]),
]
COMMUN = ("Dans les trois : douze piliers, un tous les 6,80 m, à 2,37 m du bord, comme dans la référence. Les lumières sont de vraies lampes : "
          "ce sont elles qui éclairent le rendu animé et font les ombres. Le mur et le sol sont ceux de A (élément 1), en attendant ta réponse. "
          "Le mobilier reste en volumes gris ; je l'ai seulement raccroché sous chaque plafond, sans que rien ne traverse.")

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'
def fig(src, w, cap, h=None):
    return f'<figure>{img(src, w, h, "th" if h else "")}<figcaption class="cap" style="width:{w}px">{e(cap)}</figcaption></figure>'

src = {s['fichier']: s for s in json.loads((SCENE / 'recherche/2-piliers-et-plafond/sources.json').read_text())}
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
    {fig(f'{REN}/{p}-arrivee.png', 590, "À l'arrivée, au pied de l'escalier.")}
    {fig(f'{REN}/{p}-pilier.png', 590, "De près : le pilier 9, sa plaque, ce qu’il porte au-dessus.")}
    {fig(f'{REN}/{p}-plafond.png', 590, "Le plafond, en levant les yeux le long du quai.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 5, le quai du métro · élément 2 : les piliers et le plafond</div>
  <div class="snote">09/12/2026 · 3 variantes, à la vraie échelle · rendues en animé, éclairées par les vraies lampes du quai</div>
  <div class="txt">Le deuxième élément couvre la file de piliers, la poutre qu'ils portent, les poutres en travers, le plafond au-dessus du quai et de la voie, et les luminaires. Les numéros des piliers suivent la charte des panneaux de la station (la police, le brun-noir, le crème, le vert Hotaru).</div>
  <div class="row" style="align-items:flex-start">{tete}</div>
  <div class="txt">Dans la recherche (7 épingles Pinterest, 22 photos de Wikimedia Commons : les piliers rivetés de la ligne Ginza, les piliers d'Osaka et de Nagoya, des plafonds de quai), deux photos pour chaque variante.</div>
  <div class="row" style="align-items:flex-start">{photos}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}) ; les épingles Pinterest servent de référence seulement. Les liens sont dans recherche/2-piliers-et-plafond/sources.json.</div>
  <div class="txt">{e(COMMUN)}</div>
</section>
{''.join(sections)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quels piliers et quel plafond : A, B ou C ? Ou un mélange, par exemple les piliers d'acier riveté de B sous les caissons et les lampes de A ?</li>
    <li><b>2</b>Les plaques des numéros : sombres au chiffre vert (A), émaillées blanches (B) ou vertes (C) ?</li>
  </ol>
  <div class="txt">Ma préférence : B, avec les plaques sombres de A. L'acier riveté vert sombre donne une histoire au quai, celle d'une vieille ligne comme Ginza. Il ajoute du mystère sans toucher à la lumière de la référence : les tubes nus sous la poutre, une lampe par travée, le noir au-dessus de la voie. Les plaques sombres au chiffre vert suivent la charte des panneaux de la station ; les blanches de B se voient plus, mais elles crient un peu. A est la plus fidèle mais aussi la plus banale. C est propre, mais elle perd le mystère.</div>
</section>
</body></html>'''

out = SCENE / 'pages/3-piliers-et-plafond.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
