# La planche de la descente derrière les portiques (scène 1, l'entrée du métro) : la référence, l'état actuel et les trois
# variantes (A comme la référence, B la pente douce, C les paliers), par la caméra de la référence puis du haut et du bas de la
# descente, rendues en animé ; les panneaux et les affiches ; la question.
# Écrit ville/scenes/1-entree-du-metro/pages/27-descente.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Pinterest, Wikimedia Commons) : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_descente.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/22-descente'
REN = '../rendus/27-descente'
TEX = '../../../textures/descente/A'
PHOTOS = [('5-apres-les-portiques/06.jpg', "A · Après les portiques, un large escalier, la rampe au milieu, le panneau des quais au-dessus."),
          ('2-les-escaliers-de-sortie/06.jpg', "A · Une longue volée droite, les mains courantes sur les deux murs."),
          ('1-les-descentes-en-pente/04.jpg', "B · Une rampe douce le long d'un mur carrelé de blanc, les lumières dans la longueur."),
          ('0-pinterest/33.jpg', "B · Un couloir carrelé, la bande de guidage jaune, les réglettes dans la longueur."),
          ('2-les-escaliers-de-sortie/07.jpg', "C · Le plafond descend par ressauts avec l'escalier, une ligne de lumière à chacun."),
          ('3-les-couloirs-du-metro/08.jpg', "C · Des volées courtes, les dalles d'éveil en haut et en bas de chacune.")]
VARIANTES = [
    ('a', 'A · Comme la référence : un large escalier, le plafond sombre en pente', [
        "Deux volées de 16 marches (16 × 32 cm), un palier de 1,80 m entre elles : 5,12 m plus bas, un palier de 3 m devant le mur du fond. 15,60 m de long, toute la largeur de l'entrée (6,21 m).",
        "Le plafond sombre suit la pente, 2,85 m au-dessus des nez de marche ; une réglette de 3,70 m en travers tous les 1,40 m. Ce sont elles qui descendent derrière les portiques dans la référence : par sa caméra, elles tombent presque aux mêmes hauteurs.",
        "Les murs en panneaux bleu nuit de 90 × 60 cm, un soubassement de granit noir ; les marches grises, le nez plus clair à fleur ; une main courante double au milieu, sur ses poteaux. Pas de jaune."]),
    ('b', 'B · La pente douce : un couloir en rampe, puis un court escalier', [
        "Une rampe de 14 m qui descend de 1,40 m (10 %), un palier de 2 m, puis 10 marches jusqu'au fond : 3 m plus bas en tout, 21,90 m de long. On voit loin, jusqu'au panneau des quais.",
        "Le carrelage blanc de 20 × 20 cm et sa frise verte en losanges, qui suit la pente ; un plafond à lames d'aluminium dans la longueur, deux lignes de réglettes qui descendent avec lui.",
        "Le jaune japonais : la bande de guidage au milieu de la rampe, les dalles d'éveil avant et après l'escalier, le nez des marches jaune."]),
    ('c', 'C · Les paliers : trois volées douces, le plafond par marches', [
        "Trois volées de 11 marches plus douces (15 × 34 cm), deux paliers de 1,50 m : 4,95 m plus bas, 17 m de long.",
        "Le plafond descend par ressauts, tous les trois girons, à 2,75 m au-dessus des nez. Chaque ressaut porte une ligne de lumière tournée vers qui descend, et un diffuseur dessous qu'on voit en remontant : de la rue, une pile de traits lumineux.",
        "Les murs en pierre claire de 120 × 60 cm, un sol de granito, une rampe double au milieu ; les dalles d'éveil jaunes en haut et en bas de chaque volée, le nez des marches sombre."]),
]
COMMUN = ("Dans les trois : les mains courantes sur les deux murs (à 85 et 65 cm, des consoles tous les mètres), le couloir des quais "
          "en bas à droite, le panneau « Hotaru Line · Platforms 1 · 2 » sur le mur du fond, sa flèche vers le couloir, "
          "« ↑ Exit 4 » suspendu au-dessus de la dernière marche pour qui remonte, et trois affiches lumineuses sur le mur de gauche.")

# l'entrée par la caméra de la référence : la même zone dans chaque image (en pixels de la référence, 736 × 345)
Z = (190, 55, 570, 245)
def zone(im, taille):
    k = im.size[0] / 736
    return im.crop(tuple(round(c * k) for c in Z)).resize(taille, Image.LANCZOS)
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
zone(ref, (898, 449)).save(SCENE / 'pages/ref-descente.png')
zone(Image.open(SCENE / 'rendus/26-plan-angle/retenu-scene-camera.png').convert('RGB'), (898, 449)).save(SCENE / 'pages/avant-descente.png')
for p, _, _ in VARIANTES:
    zone(Image.open(SCENE / f'rendus/27-descente/{p}-camera.png').convert('RGB'), (1180, 590)).save(SCENE / f'rendus/27-descente/{p}-entree.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'
def fig(src, w, cap, h=None):
    return f'<figure>{img(src, w, h, "th" if h else "")}<figcaption class="cap" style="width:{w}px">{e(cap)}</figcaption></figure>'

src = {s['fichier']: s for s in json.loads((SCENE / 'recherche/22-descente/sources.json').read_text())}
photos = ''.join(fig(f'{REC}/{f}', 282, cap, 330) for f, cap in PHOTOS)
lic = sorted({src[f]['licence'] for f, _ in PHOTOS if not f.startswith('0-pinterest')})

entrees = ''.join(fig(f'{REN}/{p}-entree.png', 590, nom.split(' : ')[0]) for p, nom, _ in VARIANTES)
sections = []
for p, nom, notes in VARIANTES:
    sections.append(f'''<section>
  <div class="stitle">{e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  {fig(f'{REN}/{p}-camera.png', 1820, "Par la caméra de la référence.")}
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{p}-descente.png', 898, "En haut, juste après les portiques : la descente.")}
    {fig(f'{REN}/{p}-descente-bas.png', 898, "En bas, tourné vers la sortie : les lumières remontent vers la rue ; le couloir des quais à gauche.")}
  </div>
</section>''')

faces = (fig(f'{TEX}/quais.png', 620, "Sur le mur du fond : les quais de la ligne Hotaru, la flèche vers le couloir.") +
         fig(f'{TEX}/remonter.png', 520, "Au-dessus de la dernière marche, pour qui remonte : la sortie 4, la rue et le parc.") +
         ''.join(fig(f'{TEX}/affiche_{k}.png', 150, c) for k, c in
                 ((1, 'Le marché de nuit du parc Kazemori.'), (2, 'La semaine de la lecture, à la bibliothèque.'), (3, 'Les bonnes manières : ne pas courir dans l\'escalier.'))))

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · la descente derrière les portiques</div>
  <div class="snote">09/12/2026 · 3 variantes, à la vraie échelle, avec les murs A · rendues dans le style retenu, l'animé, l'intérieur à ses propres lampes</div>
  <div class="txt">Derrière les portiques, il n'y avait que les volumes gris de l'ancien escalier, ouverts sur le vide : le dessin animé en faisait une grande tache blanche. La descente est maintenant modelée, du palier après les portiques jusqu'au couloir des quais : les murs, le plafond, les lumières, les marches, les mains courantes, les panneaux. Le rendu animé sait enfin ce qu'est un intérieur : le ciel n'y entre pas, il fait une pénombre bleu nuit, et chaque point est éclairé par les lampes de la descente.</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-descente.png', 898, "La référence : les réglettes du plafond descendent avec le couloir, derrière les portiques.")}
    {fig('avant-descente.png', 898, "Aujourd'hui : l'ancien escalier en volumes gris, le vide blanc au fond.")}
  </div>
  <div class="row" style="align-items:flex-start">{entrees}</div>
  <div class="txt">Dans la recherche (Pinterest et Wikimedia Commons), deux photos pour chaque variante.</div>
  <div class="row" style="align-items:flex-start">{photos}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}) ; les épingles Pinterest servent de référence seulement. Les liens sont dans recherche/22-descente/sources.json.</div>
  <div class="txt">{e(COMMUN)}</div>
</section>
{''.join(sections)}
<section>
  <div class="stitle">Les panneaux et les affiches de la descente</div>
  <div class="txt">Dans le style des panneaux de l'entrée (A) : fond brun-noir, texte crème, ambre pour les directions, la pastille verte de la ligne Hotaru. Des noms inventés, en anglais.</div>
  <div class="row" style="align-items:flex-start;flex-wrap:wrap">{faces}</div>
</section>
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelle descente : A, B ou C ? Ou un mélange (par exemple l'escalier de A sous le plafond par marches de C) ?</li>
    <li><b>2</b>Le jaune : pour le trottoir, tu n'as pas voulu de la bande jaune. A n'en a pas ; B et C ont les dalles podotactiles des gares japonaises. On le garde dans le métro ?</li>
  </ol>
  <div class="txt">Ma préférence : A. C'est la référence : un plafond sombre et des réglettes en travers qui descendent derrière les portiques, presque aux mêmes hauteurs que les siennes. B montre plus loin mais casse la pénombre avec son carrelage blanc ; C est la plus graphique, mais de la rue ses lignes de lumière forment un mur blanc derrière les portiques.</div>
</section>
</body></html>'''

out = SCENE / 'pages/27-descente.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
