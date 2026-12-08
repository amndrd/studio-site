# La planche des enseignes suspendues et du bandeau brun (scène 1, l'entrée du métro) : la recherche, les trois variantes au
# studio et dans la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/21-panneaux-suspendus.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_panneaux_suspendus.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/18-panneaux-suspendus'
REN = '../rendus/21-panneaux-suspendus'
THEMES = [
    ('1-les-enseignes-en-drapeau', 'Les enseignes en drapeau', "Perpendiculaires à la façade, au-dessus du trottoir : une par locataire, les étages, les sous-sols.", (1, 2, 3, 4, 5, 6)),
    ('2-les-afficheurs-a-led', 'Les afficheurs à LED', "Les points, les rangées, les pare-soleil ; une seule couleur, des textes courts, des flèches.", (1, 2, 3, 4, 5, 6)),
    ('3-les-caissons-lumineux', 'Les caissons lumineux', "L'acrylique imprimé, éclairé de l'intérieur, dans son cadre d'aluminium.", (1, 2, 3, 4, 5, 6)),
    ('4-les-rues-d-enseignes', "Les rues d'enseignes", "Tokyo, Osaka, Hong Kong : les enseignes en enfilade le long des façades, le soir.", (1, 2, 3, 4, 5, 6)),
    ('5-les-enseignes-peintes', 'Les enseignes peintes', "La tôle peinte et lettrée à la main, son cadre, ses rivets ; passée par le soleil.", (1, 2, 3, 4, 5, 6)),
    ('6-les-potences', 'Les potences', "Les bras et les treillis qui tiennent les enseignes, leurs platines, leurs boulons.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A', 'Comme la référence : les afficheurs à LED', [
        "Relevé sur la référence : trois enseignes de 2,15 × 0,31 m, à 3,60 m du sol, de 0,67 à 2,82 m de la façade ; la première à x = −4,86, puis tous les 0,85 m vers la gauche (la troisième est hors de l'image de la référence).",
        "Chacune au bout d'une potence : un bloc contre le mur (l'alimentation, sur une platine chevillée), un treillis de fers ronds galvanisés, une plaque boulonnée au bout de la caisse ; le câble passe sous la membrure basse.",
        "Des afficheurs à LED cyan dans des caisses d'acier brun sombre (le dessous brun de la référence) : 262 × 32 points au pas de 8 mm, une police de 5 × 7 points, les pare-soleil au-dessus de chaque rangée ; la même image des deux côtés. Karaoke Utage (2e), Bar Kurage (sous-sol : la flèche vers le bas de la référence), Mahjong Haku (3e).",
        "Le bandeau brun, le même dans les trois : une bavette de tôle de 8 cm à 4,13 m du sol, en saillie de 4,5 cm, le dessus en pente contre le mur ; des couvre-joints tous les 1,82 m ; coupée net où passent les gaines des boîtiers, jusqu'à l'angle."]),
    ('B', 'Les caissons lumineux', [
        "Les mêmes potences ; des caissons d'aluminium, l'acrylique imprimé éclairé de l'intérieur, aux couleurs de chaque locataire : le rouge et jaune du karaoké, le bleu nuit et la méduse du bar, le blanc et vert du mahjong.",
        "Plus lisibles et plus colorés, mais ils perdent le noir et cyan de la référence."]),
    ('C', 'Les vieilles enseignes peintes', [
        "Les mêmes potences ; des tôles peintes double face, plus minces (6 cm), dans un cadre de cornières vertes rivetées, sans lumière.",
        "La peinture crème lettrée à la main, passée par le soleil, piquée, des coulures de rouille : le snack-karaoké Utage, le bar Kurage, le mahjong Haku. Le plus ancien des trois ; rien ne brille."]),
]

# les enseignes dans la référence, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
C = (0, 0, 230, 110)
def coin(im, k=1.0): return im.crop(tuple(round(c * k) for c in C)).resize((690, 330), Image.LANCZOS)
coin(ref).save(SCENE / 'pages/ref-panneaux-suspendus.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/21-panneaux-suspendus/{v}-scene-camera.png').convert('RGB')
    coin(r, r.size[0] / 736).save(SCENE / f'rendus/21-panneaux-suspendus/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 138, 120, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/18-panneaux-suspendus/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

DETAIL = {'A': "De près : la potence (le bloc, le treillis, la plaque), les points de l'afficheur, le bandeau coupé à la grande gaine.",
          'B': "De près : la potence, le caisson et son cadre, le bandeau coupé à la grande gaine.",
          'C': "De près : la potence, la tôle peinte et ses cornières, le bandeau coupé à la grande gaine."}
vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-biais.png', 900, "Au studio, depuis la rue : les trois faces en enfilade.")}
    {fig(f'{REN}/{v}-scene-trottoir.png', 900, "Dans la scène, depuis le trottoir.")}
  </div>
  <div class="row tight" style="align-items:flex-start">
    {fig(f'{REN}/{v}-dessous.png', 590, "Au studio, par-dessous : les potences, le bandeau.")}
    {fig(f'{REN}/{v}-gauche.png', 590, "Depuis la gauche : les autres faces.")}
    {fig(f'{REN}/{v}-detail.png', 590, DETAIL[v])}
  </div>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{v}-scene-coin.png', 690, "La même zone que la référence, par sa caméra.")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · les enseignes suspendues et le bandeau brun</div>
  <div class="snote">08/12/2026 · 36 photos réelles en 6 thèmes · 3 variantes, à la vraie échelle</div>
  <div class="txt">Dernier des éléments de l'immeuble de gauche. En haut à gauche, la référence montre deux longues caisses noires à texte cyan ; leurs bords fuient vers le point de fuite : elles sont perpendiculaires à la façade, en drapeau au-dessus du trottoir. Sous chacune, contre le mur, un bloc sombre et un treillis rayé : chaque enseigne est au bout d'une potence. Un troisième bloc, tout à gauche, en porte une troisième, hors de l'image. Au-dessus, le bandeau brun court sur toute la façade jusqu'à l'angle. J'ai tout relevé au pixel, donné aux enseignes trois locataires des étages (inventés) et coupé le bandeau où passent les gaines des boîtiers. Je propose les afficheurs à LED de la référence (A), des caissons lumineux (B) et de vieilles enseignes de tôle peinte (C).</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-panneaux-suspendus.png', 690, "La référence : les enseignes, leurs potences, le bandeau.")}
    {fig(f'{REN}/A-scene-coin.png', 690, "La même zone dans la scène, avec A.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/18-panneaux-suspendus/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quelles enseignes : A, B ou C ?</li>
    <li><b>2</b>Les locataires (Karaoke Utage au 2e, Bar Kurage au sous-sol, Mahjong Haku au 3e) vous vont, ou vous en voulez d'autres ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A</b>, les afficheurs de la référence : leur noir et cyan fait la couleur de ce coin, et on lit leurs textes depuis le trottoir. B est plus coloré, C plus ancien. Le bandeau est le même dans les trois. C'est le dernier élément de l'immeuble de gauche : la série est complète (poteau, distributeur, cônes, rideau, boîtiers, graffiti, plan, enseignes) ; je pose vos choix dans la scène dès que vous les donnez.</div>
</section>
</body></html>'''

out = SCENE / 'pages/21-panneaux-suspendus.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
