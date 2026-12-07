# La planche du graffiti du grand rideau de fer (scène 1, l'entrée du métro ; le rideau A est retenu) : quatre graffitis,
# au studio et dans la scène, les questions.
# Écrit ville/scenes/1-entree-du-metro/pages/10-graffiti.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche du rideau (Wikimedia Commons) et un détail de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_graffiti.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/7-rideau'
REN = '../rendus/10-graffiti'
THEMES = [
    ('5-les-graffitis-en-bulles', 'Les graffitis en bulles', "Le « throw-up » : des lettres en bulles, remplies vite, puis cernées ; le trait d'une lettre s'arrête où la suivante passe.", (1, 2, 3, 4, 5, 6)),
    ('6-les-rideaux-tagues', 'Les rideaux tagués', "Les rideaux fermés gardent les couches : des tags, des throw-ups, des autocollants, et les repeints du commerçant.", (1, 2, 3, 4, 5, 6)),
]
VARIANTES = [
    ('A1', 'Le nuage, celui de la référence', [
        "Le throw-up relevé trait par trait sur l'image : un nuage de lettres en bulles, un contour extérieur et quelques traits intérieurs (la séparation des lettres, la fente du U, l'œil du O).",
        "Très effacé : le blanc a jauni et laisse voir la tôle ; le noir, passé au soleil, est devenu brun. Le trait de bombe a son bord flou, son halo et ses gouttelettes.",
        "La travée de droite est propre, comme dans la référence."]),
    ('A2', 'Le chrome', [
        "Un throw-up argent cerné de noir, le classique des rues de Tokyo : NORA (« chat errant »), des lettres en bulles gonflées à la main, qui se chevauchent.",
        "Les reflets blancs et une étincelle, la signature du graffeur et de son groupe (HKN) au marqueur.",
        "Un peu passé et piqué par l'usure ; la travée de droite est propre."]),
    ('A3', 'Le rideau vécu', [
        "Des couches d'histoire. Le commerçant a repeint au rouleau, d'un brun qui ne colle pas, par-dessus d'anciens graffitis : le nuage de la référence et un tag rouge restent en fantôme, et dépassent du repeint.",
        "Par-dessus, de nouveaux tags : TEN, noir, avec sa couronne ; HEBI en rouge ; SAKU sur un second repeint ; un petit throw-up argent (UMI) en bas, fait accroupi.",
        "Sur la travée de droite, un vieux tag argent passé (NORA), un tag noir frais (HKN) et deux autocollants."]),
    ('A4', 'Le message', [
        "Le message de ta photo, à l'identique : DON'T DIE / WONDERING, à la bombe blanche, en capitales rondes et larges tracées d'un geste, le I de WONDERING écrit court et haut comme sur l'image.",
        "Deux lignes qui descendent un peu vers la droite, chaque lettre un peu différente ; le bord flou et le halo de la bombe, sans coulures.",
        "La travée de droite est propre."]),
]

# la référence, en bas à droite, et la même zone dans chaque rendu par la caméra de la référence
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
ref.crop((432, 40, 736, 230)).resize((880, 550), Image.LANCZOS).save(SCENE / 'pages/ref-graffiti.png')
for v, _, _ in VARIANTES:
    r = Image.open(SCENE / f'rendus/10-graffiti/{v}-scene-camera.png').convert('RGB'); k = r.size[0] / 736
    r.crop((round(432 * k), round(40 * k), r.size[0], round(230 * k))).resize((880, 550), Image.LANCZOS).save(SCENE / f'rendus/10-graffiti/{v}-scene-coin.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'

rech = []
for dos, titre, note, sel in THEMES:
    ims = ''.join(img(f'{REC}/{dos}/{k:02d}.jpg', 208, 140, 'th') for k in sel)
    rech.append(f'<div class="col" style="width:880px"><div class="lbl">{e(titre)}</div><div class="thumbs">{ims}</div><div class="cap">{e(note)}</div></div>')
src = json.loads((SCENE / 'recherche/7-rideau/sources.json').read_text())
lic = sorted({s['licence'] for s in src})

def fig(src, w, cap):
    return f'<figure>{img(src, w)}<figcaption class="cap">{e(cap)}</figcaption></figure>'

vars_ = []
for v, nom, notes in VARIANTES:
    vars_.append(f'''<section>
  <div class="stitle">{v} · {e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row">
    {fig(f'{REN}/{v}-graffiti.png', 898, "Au studio, de près : la travée de gauche.")}
    {fig(f'{REN}/{v}-face.png', 898, "Au studio, de face : les deux travées.")}
  </div>
  <div class="row">
    {fig(f'{REN}/{v}-scene-trottoir.png', 898, "Dans la scène, depuis le trottoir, face au rideau.")}
    <div class="col">
      <div class="row tight">{fig(f'{REN}/{v}-trois-quarts.png', 443, "Au studio, de trois quarts.")}{fig(f'{REN}/{v}-scene-coin.png', 443, "Le coin de la référence, dans la scène.")}</div>
    </div>
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .thumbs .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le graffiti du grand rideau de fer</div>
  <div class="snote">07/12/2026 · le rideau A retenu · 4 graffitis, à la vraie échelle (1 px = 1 mm sur les lames)</div>
  <div class="txt">Le rideau A est retenu ; le premier graffiti (MOGU, en lettres de police gonflées) ne te plaisait pas. Dans la référence, c'est un throw-up blanc cerné de noir, très effacé. Je l'ai d'abord relevé trait par trait sur l'image (A1). Puisque tu m'as laissé libre, j'en propose deux autres : un throw-up argent (A2) et un rideau couvert de couches (A3) ; et le message de ta photo (A4). Tous sont dessinés comme à la bombe : la main qui tremble, un bord flou, le halo et les gouttelettes autour du trait, l'usure, sans coulures ; la peinture moins chargée dans les joints des lames ; la crasse du rideau passe par-dessus. Les noms sont inventés.</div>
  <div class="row">
    {fig('ref-graffiti.png', 898, "La référence, en bas à droite : le throw-up blanc cerné de noir, très effacé.")}
    {fig(f'{REN}/A2-scene-coin.png', 898, "La même zone dans la scène, avec A2.")}
  </div>
  <div class="row wrap" style="gap:28px 60px">{''.join(rech)}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/7-rideau/sources.json.</div>
</section>
{''.join(vars_)}
<section>
  <div class="stitle">Les questions</div>
  <ol class="z">
    <li><b>1</b>Quel graffiti : A1, A2, A3 ou A4, ou un mélange (par exemple le chrome de A2 et le message de A4, un sur chaque travée) ?</li>
    <li><b>2</b>Les noms (NORA, HKN, TEN, HEBI, SAKU, UMI) : je les garde ?</li>
  </ol>
  <div class="txt">Ma préférence : <b>A2</b>. Le chrome se lit de loin, depuis la caméra, et c'est le throw-up qu'on voit le plus sur les rideaux de Tokyo. A4 raconte quelque chose et reste sobre ; A1 est le plus fidèle à l'image mais se voit à peine ; A3 est le plus vrai de près, mais charge le coin.</div>
</section>
</body></html>'''

out = SCENE / 'pages/10-graffiti.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
