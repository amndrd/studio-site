# La planche de la scène 5, le quai du métro, élément 1 : le mur carrelé et le sol. La référence, la recherche, les trois
# variantes (A comme la référence, B la descente continue, C les quais de Nagoya), chacune par la caméra de la référence, à
# l'arrivée au pied de l'escalier, et de près (le mur, le bord du quai), rendues en animé ; les questions.
# Écrit ville/scenes/5-quai-du-metro/pages/2-mur-et-sol.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Pinterest, Wikimedia Commons) : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_quai_mur_sol.py [échelle]
import html, json, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/5-quai-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/1-mur-et-sol'
REN = '../rendus/2-mur-et-sol'
PHOTOS = [('0-pinterest/12.jpg', "A · La nuit : les carreaux clairs du mur prennent la lumière froide, le sol reste sombre."),
          ('4-le-bord-du-quai/01.jpg', "A · Le carrelage blanc, le bord du quai au-dessus du noir de la voie."),
          ('2-les-quais-de-tokyo/06.jpg', "B · Tokyo, Akabanebashi : un mur sombre et brillant, la lumière tombe sur le quai."),
          ('3-les-murs-de-hong-kong/05.jpg', "B · Hong Kong, Ngau Tau Kok : un mur bleu-gris sombre ; chaque station a sa couleur."),
          ('1-les-quais-lateraux-du-japon/05.jpg', "C · Nagoya : de petits carreaux clairs, la bande à la couleur de la ligne, la ligne d'éveil jaune."),
          ('1-les-quais-lateraux-du-japon/07.jpg', "C · Nagoya : le même quai latéral, un mur et une voie, un banc contre le carrelage.")]
VARIANTES = [
    ('a', 'A · Comme la référence : le carrelage blanc, la bordure chaude', [
        "Au mur, des carreaux blancs émaillés de 20 × 20 cm jusqu'à 2,75 m, aux joints gris foncé, et une rangée de carreaux presque noirs au pied, comme dans la référence.",
        "Au sol, des dalles grises de 60 × 60 cm. Avant le bord, une bande d'éveil gris foncé de 60 cm (deux rangées de plots), puis la bordure : des pierres de 35 × 90 cm, claires et chaudes. C'est la seule couleur chaude de la référence, et la seule ici.",
        "C'est la plus proche de l'image : le mur blanc est ce qu'il y a de plus clair, la voie reste dans le noir."]),
    ('b', 'B · La descente continue : les panneaux bleu nuit jusqu\'au bout du quai', [
        "Les panneaux émaillés bleu nuit de la descente (90 × 60 cm) et son soubassement de granit noir continuent sur tout le quai, dans les mêmes rangées. On ne change pas de matière en arrivant en bas.",
        "Au sol, les dalles sombres de 30 cm de la descente. Une rangée de plots gris clair avant le bord, puis une bordure de granit clair (35 × 60 cm).",
        "C'est la plus mystérieuse : le mur ne renvoie presque plus la lumière, seul le sol est clair. Mais on perd le mur blanc qui fait la référence."]),
    ('c', 'C · Les quais de Nagoya : la bande vert Hotaru, la ligne d\'éveil jaune', [
        "Au mur, de petits carreaux crème de 15 × 15 cm, une rangée grise au pied, et une bande de deux rangées vert Hotaru à 1,50 m, sur toute la longueur. C'est ainsi qu'on reconnaît sa ligne dans les quais de Nagoya et de Tokyo. Le nom de la station viendra s'y poser.",
        "Au sol, des dalles claires de 30 cm. La ligne d'éveil jaune est à 1 m du bord, avec la barre côté quai des quais japonais. La bordure est en pierre grise.",
        "C'est la plus japonaise et la plus lisible. Le jaune et le vert sont les deux seules couleurs."]),
]
COMMUN = ("Dans les trois : au-dessus des carreaux, le mur est peint sombre jusqu'au plafond, sous une corniche. Le carrelage fait aussi le retour au pied de "
          "l'escalier et le mur du fond, autour de la sortie. Pour l'usure (une station en service, déserte, la nuit), quelques carreaux "
          "ont été changés pour un blanc un peu différent, un peu de crasse monte au pied du mur, et les dalles ont de légères différences de teinte. Rien n'est cassé. "
          "Le reste (le plafond, les piliers, la voie, le mobilier) reste en volumes gris : ce sont les éléments suivants.")

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'
def fig(src, w, cap, h=None):
    return f'<figure>{img(src, w, h, "th" if h else "")}<figcaption class="cap" style="width:{w}px">{e(cap)}</figcaption></figure>'

src = {s['fichier']: s for s in json.loads((SCENE / 'recherche/1-mur-et-sol/sources.json').read_text())}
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
    {fig(f'{REN}/{p}-mur.png', 590, "De près : le mur, à 3 m, au milieu du quai.")}
    {fig(f'{REN}/{p}-bord.png', 590, "De près : la bande d'éveil, la bordure, la voie en contrebas.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 5, le quai du métro · élément 1 : le mur carrelé et le sol</div>
  <div class="snote">09/12/2026 · 3 variantes, à la vraie échelle · rendues en animé, éclairées par les vraies lampes du quai</div>
  <div class="txt">Le premier élément couvre le mur de gauche (carrelé jusqu'à 2,75 m), ses deux bouts, le sol, la bande d'éveil et la bordure du quai. Comme décidé, c'est une station en service, déserte, la nuit, avec un peu d'usure seulement.</div>
  <div class="txt">J'ai aussi corrigé le rendu animé du quai. Il éclairait les matières sombres autant que les claires : le pied noir du mur sortait blanc, et le sol gris aussi clair que le carrelage. Maintenant le mur blanc est le plus clair, le sol gris est plus sombre, et le plafond au-dessus de la voie reste noir, comme dans la référence.</div>
  <div class="row" style="align-items:flex-start">{tete}</div>
  <div class="txt">Dans la recherche (18 épingles Pinterest, 36 photos de Wikimedia Commons : les quais latéraux de Nagoya, ceux de Tokyo, les murs de Hong Kong, le bord du quai, les carreaux blancs), deux photos pour chaque variante.</div>
  <div class="row" style="align-items:flex-start">{photos}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}) ; les épingles Pinterest servent de référence seulement. Les liens sont dans recherche/1-mur-et-sol/sources.json.</div>
  <div class="txt">{e(COMMUN)}</div>
</section>
{''.join(sections)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel mur et quel sol : A, B ou C ? Ou un mélange, par exemple le carrelage blanc et la bordure chaude de A avec la bande vert Hotaru de C ?</li>
    <li><b>2</b>La bande d'éveil : sombre comme dans la référence (A), grise (B), ou jaune comme au Japon (C) ? Tu n'as pas voulu de jaune sur le trottoir ; dans le métro, la question reste ouverte.</li>
  </ol>
  <div class="txt">Ma préférence : A, avec la bande vert Hotaru de C. A garde ce qui fait la référence : le mur blanc qui prend la lumière, la voie dans le noir, la bordure chaude comme seule couleur. La bande verte dit sur quelle ligne on est, et le nom de la station viendra s'y poser. B est plus sombre mais perd le mur blanc ; le jaune de C est juste pour le Japon, mais il attire l'œil plus que tout le reste.</div>
</section>
</body></html>'''

out = SCENE / 'pages/2-mur-et-sol.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
