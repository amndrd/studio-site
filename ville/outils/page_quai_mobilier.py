# La planche de la scène 5, le quai du métro, élément 4 : le mobilier. La référence, la recherche, les trois variantes (A comme la
# référence dans notre ville, B Tokyo, C Hong Kong), chacune par la caméra de la référence et trois vues de près (les téléphones et
# le distributeur ; l'affichage, le nom de la station et le premier banc ; le tableau des départs, l'horloge et la poubelle),
# rendues en animé ; les questions.
# Écrit ville/scenes/5-quai-du-metro/pages/5-le-mobilier.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Pinterest, Wikimedia Commons) : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_quai_mobilier.py [échelle]
import html, json, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/5-quai-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/4-le-mobilier'
REN = '../rendus/5-le-mobilier'
PHOTOS = [('0-pinterest/08.jpg', "A · New York : le nom de la station au mur, un long banc, comme dans la référence."),
          ('0-pinterest/07.jpg', "A · Un tableau à diodes dans le noir du quai."),
          ('3-les-telephones/08.jpg', "B · Le téléphone vert japonais, son combiné, son lecteur de cartes."),
          ('6-les-poubelles-et-le-panneau/02.jpg', "B · Les trois poubelles de tri d'une gare japonaise, leurs fenêtres."),
          ('3-les-telephones/06.jpg', "C · Hong Kong : le téléphone public, sous son auvent."),
          ('5-le-tableau-et-l-horloge/02.jpg', "B, C · Le tableau des départs suspendu au-dessus du quai ; C le remplace par deux écrans.")]
VARIANTES = [
    ('a', "A · Comme la référence, dans notre ville", [
        "Deux téléphones muraux Namitel (une marque inventée), en tôle sombre, sur leur plaque ; le combiné à la fourche, son cordon armé ; leurs gaines montent jusqu'à la corniche, comme dans la référence.",
        "Le distributeur rouge à vitrine des sodas Hibana, son affiche rétroéclairée (elle éclaire le sol devant), sa colonne de boutons ; une poubelle ronde en tôle à côté. Un cadre d'aluminium vide, à ses quatre pinces.",
        "Le nom de la station sur un panneau sombre suspendu (Hakoniwa, entre Shiomachi et Kazemori). Deux bancs à lattes de bois sombre sur des pieds de fonte. Le tableau des départs à diodes vertes, une horloge ronde.",
        "C'est la plus proche de l'image : sombre, un peu ancienne, le rouge du distributeur comme seule touche vive."]),
    ('b', "B · Tokyo", [
        "Une tablette d'inox et ses cloisons : le téléphone vert et le téléphone gris, l'enseigne lumineuse TELEPHONE au-dessus.",
        "Le distributeur Sorakaze (celui du kit de la rue), sa vitrine éclairée, sa poubelle. Un caisson lumineux vide, au format des affiches des gares japonaises.",
        "Le nom de la station sur un caisson blanc lumineux, le numéro H 07 dans son cercle vert Hotaru, la bande de la ligne. Des sièges coques bleus sur une poutre. Le tableau des départs à diodes orange sous son bandeau, une horloge blanche, trois poubelles de tri.",
        "C'est la plus claire et la plus japonaise, mais aussi la plus loin de la référence : beaucoup de lumières et de couleurs."]),
    ('c', "C · Hong Kong", [
        "Deux auvents d'inox, chacun avec son enseigne bleue et un téléphone Portline (une marque inventée) sur sa tablette.",
        "Un distributeur sombre à écran tactile (les boissons Sorakaze), un filet lumineux en haut. Un cadre d'inox, le fond bleu nuit, vide.",
        "Le nom de la station sur un panneau noir suspendu à une barre. Des bancs d'inox perforé sur des pieds ronds. Deux écrans des départs, une horloge numérique rouge, une poubelle d'inox à volet.",
        "C'est la plus moderne et la plus froide : l'inox et les écrans."]),
]
COMMUN = ("Dans les trois : chaque meuble est à la place de son volume gris, celle de la référence (le panneau « sol glissant » "
          "s'écarte un peu du mur, pour ne pas toucher les téléphones). Les marques et les textes sont inventés, en lettres latines. "
          "Le tableau des départs donne les disponibilités du studio : « Next : Feb project, 2 places ; Then : Mar project, open ». "
          "L'horloge marque 17 h 42, l'heure de la rue. Le quai est celui que tu as retenu : le mur et le sol A, les piliers et le "
          "plafond A, les plaques vertes, la voie A. Le panneau vert de sortie, au fond, viendra avec le mur du fond (élément 5).")

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'
def fig(src, w, cap, h=None):
    return f'<figure>{img(src, w, h, "th" if h else "")}<figcaption class="cap" style="width:{w}px">{e(cap)}</figcaption></figure>'

src = {s['fichier']: s for s in json.loads((SCENE / 'recherche/4-le-mobilier/sources.json').read_text())}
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
    {fig(f'{REN}/{p}-telephones.png', 590, "Les téléphones, le panneau « sol glissant », le distributeur.")}
    {fig(f'{REN}/{p}-bancs.png', 590, "L'affichage, le nom de la station, le premier banc.")}
    {fig(f'{REN}/{p}-tableau.png', 590, "Le tableau des départs, l'horloge, la poubelle, le second banc.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 5, le quai du métro · élément 4 : le mobilier</div>
  <div class="snote">11/12/2026 · 3 variantes, à la vraie échelle · rendues en animé, éclairées par les vraies lampes du quai</div>
  <div class="txt">Le quatrième élément couvre le mobilier de la référence : deux téléphones, le panneau « sol glissant », le distributeur de boissons, un panneau d'affichage vide, le nom de la station suspendu, deux bancs, le tableau des départs, l'horloge, et une poubelle (une station en service en a).</div>
  <div class="row" style="align-items:flex-start">{tete}</div>
  <div class="txt">Dans la recherche (9 épingles Pinterest, 44 photos de Wikimedia Commons : les bancs, les distributeurs, les téléphones du Japon et de Hong Kong, les panneaux de station, les tableaux et les horloges, les poubelles de tri), deux photos pour chaque variante.</div>
  <div class="row" style="align-items:flex-start">{photos}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}) ; les épingles Pinterest servent de référence seulement. Les liens sont dans recherche/4-le-mobilier/sources.json.</div>
  <div class="txt">{e(COMMUN)}</div>
</section>
{''.join(sections)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel mobilier : A, B ou C ? Ou un mélange, meuble par meuble (par exemple les téléphones de B avec le reste de A) ?</li>
    <li><b>2</b>Le tableau des départs et le panneau d'affichage serviront au site (les disponibilités, plus tard des affiches) : leur place te va-t-elle ?</li>
  </ol>
  <div class="txt">Ma préférence : A, avec le téléphone vert de B. A garde la composition et la lumière de la référence : le rouge du distributeur, le panneau sombre de la station, le vert du tableau. Le téléphone vert sur sa tablette dit tout de suite « Japon », sans charger l'image. B est la plus vivante mais ses caissons blancs éclairent trop le quai ; C est propre, mais l'inox refroidit tout.</div>
</section>
</body></html>'''

out = SCENE / 'pages/5-le-mobilier.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
