# La planche des objets de la rue (scène 1, l'entrée du métro) : cinq modèles Sketchfab des onglets du 09/12, remis à leur vraie
# taille et posés par ville/outils/blender/rue.py ; avant / après par la caméra de la référence, deux vues depuis la chaussée,
# chaque objet avec son auteur et sa licence, ceux qu'on laisse de côté ; la question.
# Écrit ville/scenes/1-entree-du-metro/pages/28-rue.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre les vignettes des modèles (ville/modeles/sketchfab/planche.png, hors du dépôt) : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_rue.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
SKF = RACINE / 'ville/modeles/sketchfab'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REN = '../rendus/28-rue'
OBJETS = [   # (dossier, ce que c'est, sa taille, où)
    ('14-sacs-poubelle', 'Deux sacs-poubelle', '65 cm de haut', "Au pied du mur de gauche, entre le distributeur et le graffiti : leur haut s'arrête au bas du graffiti."),
    ('03-poubelle', 'Deux poubelles à roulettes', '240 L, 1,07 m (le couvercle vert ouvert)', "Devant le rideau de fer de gauche, devant son seuil. Au bord du cadre de la référence, on les voit depuis la chaussée."),
    ('07-chaise-monobloc', 'Une chaise de jardin en plastique', '77 cm', "Entre les poubelles et le distributeur, tournée vers l'entrée : la chaise du commerçant d'à côté."),
    ('06-range-velos', 'Un range-vélos en serpentin', '2,12 × 0,76 m', "Devant le rideau DON'T DIE WONDERING, à côté de l'horodateur des vélos (l'armoire brune)."),
    ('08-camera-surveillance', 'Une caméra de surveillance', '44 cm', "Au mur gauche de l'entrée, sous le plafond, au-dessus du plan du quartier, tournée vers la rue."),
]
ECARTES = [
    ('20-vasque-pierre', "La vasque en pierre : un vase de jardin à l'européenne, rien de Tokyo ni de Hong Kong."),
    ('12-borne-beton', "La borne en béton : la seule place utile serait au bord du trottoir devant l'entrée, en plein premier plan de la référence."),
    ('09-plaque-egout', "La plaque d'égout : tu ne la voulais pas sans le demander."),
    ('05-distributeur-de-billets', "Le distributeur de billets : il porte « ATM » en grand, une marque à effacer ; et la rue a déjà son distributeur."),
    ('04-panneaux-routiers-coreens', "Les panneaux routiers coréens : leur texte est en coréen."),
    ('17-portique-myki', "Le portique Myki (Melbourne) : les portiques de l'entrée sont déjà faits."),
    ('16-climatiseur', "Le climatiseur, les compteurs (10), l'armoire électrique (11), la barrière (01) : la scène a déjà les siens, modelés."),
]

# les vignettes, découpées dans la planche des modèles (5 colonnes ; les dossiers dans l'ordre)
dossiers = sorted(p.name for p in SKF.iterdir() if p.is_dir())
pl = Image.open(SKF / 'planche.png').convert('RGB')
def vignette(d):
    i = dossiers.index(d); c, r = i % 5, i // 5
    out = SCENE / f'pages/rue-{d}.png'
    pl.crop((c * 401 + 5, r * 479 + 5, c * 401 + 395, r * 479 + 395)).resize((220, 220), Image.LANCZOS).save(out)
    return out.name
liste = {x['dossier']: x for x in json.loads((SKF / 'liste.json').read_text()) if x.get('dossier')}

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'
def fig(src, w, cap, h=None):
    return f'<figure>{img(src, w, h, "th" if h else "")}<figcaption class="cap" style="width:{w}px">{e(cap)}</figcaption></figure>'

lignes = ''.join(f'''<tr><td style="width:240px">{img(vignette(d), 220)}</td>
  <td><b>{e(nom)}</b><br>{e(taille)}<br><span class="cap">« {e(liste[d]['nom'])} », {e(liste[d]['auteur'])} · {e(liste[d]['licence'])}</span></td>
  <td>{e(ou)}</td></tr>''' for d, nom, taille, ou in OBJETS)
ecartes = ''.join(f'<li>{e(t)}</li>' for _, t in ECARTES)

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .th{{object-fit:cover}} td{{font-size:14px}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · la rue, avec les modèles de tes onglets Sketchfab</div>
  <div class="snote">09/12/2026 · 5 modèles sur 21, remis à leur vraie taille, posés sans rien traverser · rendus en animé · avec la descente A, en attendant ton choix</div>
  <div class="txt">Les modèles arrivent à n'importe quelle échelle : les poubelles en centimètres, la caméra à 2 m de long, les deux sacs sur près de 2 m. Chacun est remis à sa vraie taille et posé sur le trottoir ou au mur. Leurs textures sont traitées comme leur matière : le dessin animé les lisse comme le reste, au lieu de les garder nettes comme une affiche.</div>
  <div class="row" style="align-items:flex-start">
    {fig('../rendus/27-descente/a-camera.png', 898, "Avant, par la caméra de la référence.")}
    {fig(f'{REN}/camera.png', 898, "Après : les sacs au pied du mur de gauche, la caméra sous le plafond de l'entrée, le range-vélos au bord droit.")}
  </div>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/rue-gauche.png', 898, "Depuis la chaussée, à gauche : les poubelles et la chaise devant le rideau, les sacs, la caméra au-dessus du plan.")}
    {fig(f'{REN}/rue-droite.png', 898, "Depuis la chaussée, à droite : le range-vélos devant le rideau, à côté de l'horodateur des vélos.")}
  </div>
</section>
<section>
  <div class="stitle">Les cinq objets</div>
  <table>{lignes}</table>
  <div class="txt">Laissés de côté :</div>
  <ul class="list">{ecartes}</ul>
  <div class="cap">Les modèles restent hors du dépôt (ville/modeles/sketchfab) ; leurs auteurs et leurs licences sont dans liste.json, à créditer sur le site.</div>
</section>
<section>
  <div class="stitle">La question</div>
  <ol class="z">
    <li><b>1</b>On garde les cinq ? Ou lesquels enlever, ou déplacer ?</li>
  </ol>
  <div class="txt">Ma préférence : les garder tous les cinq, ils restent discrets dans la vue de la référence. Le plus visible, ce sont les sacs noirs : à Tokyo, on les voudrait plutôt translucides (blancs ou bleutés) ; je peux les teinter.</div>
</section>
</body></html>'''

out = SCENE / 'pages/28-rue.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
