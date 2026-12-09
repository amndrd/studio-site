# La planche du plan du quartier trop près de l'angle (scène 1, l'entrée du métro) : le relevé de l'angle sur la référence,
# l'état actuel, les trois prototypes (le plan compact centré, encastré, en totem), rendus en animé avec les murs A, la question.
# Écrit ville/scenes/1-entree-du-metro/pages/26-plan-angle.html et l'exporte en PNG avec hero/synthese/export.mjs.
# La planche montre des photos de la recherche (Wikimedia Commons) et des détails de la référence : le PNG reste hors du dépôt.
# usage : python3 ville/outils/page_plan_angle.py [échelle]
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw

RACINE = Path(__file__).resolve().parents[2]
SCENE = RACINE / 'ville/scenes/1-entree-du-metro'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'
def e(s): return html.escape(s, quote=True)

REC = '../recherche/17-plan-quartier'
REN = '../rendus/26-plan-angle'
PHOTOS = [('1-les-plans-des-gares', 2, "Devant une petite gare : le plan sur deux poteaux, à l'écart du bâtiment."),
          ('3-les-totems', 1, "Dans une gare : un totem sombre, le plan sous vitre en haut, les adresses en bas."),
          ('2-les-vitrines-sur-pieds', 3, "À Shibuya : des totems alignés sur le trottoir, à distance du mur."),
          ('3-les-totems', 2, "À Kawasaki : un totem seul, au bord du trottoir.")]
ETATS = [
    ('mur', "Aujourd'hui", [
        "La vitrine de la référence (2,37 × 0,97 m), reculée contre le mur de l'entrée le 08/12 : elle commence à 6 cm de l'angle et finit 53 cm après l'avant des portiques, dans l'allée qui longe le mur."]),
    ('centre', 'A · Plus petit, centré sur le mur', [
        "Un plan compact de 1,32 × 1,00 m, centré sur les 1,90 m de mur libre entre l'angle et les portiques : 29 cm d'air de chaque côté. La même vitrine d'aluminium, sur ses quatre entretoises.",
        "La carte est recadrée autour de la station, l'index ne garde que les lieux qu'elle montre, la liste des sorties en dessous."]),
    ('niche', 'B · Plus petit, encastré dans le mur', [
        "Le même plan compact, encastré : la vitre au nu du parement, un cadre d'aluminium de 2 cm couvre la coupe des panneaux. Rien ne dépasse du mur : l'allée des portiques garde toute sa largeur.",
        "Le mur et le plan ne font plus qu'un : on lit l'entrée comme dessinée d'un seul tenant."]),
    ('totem', 'C · Un totem sur le trottoir, devant l\'angle', [
        "Un totem double face de 1,32 × 2,27 m, debout sur le trottoir à 30 cm de la façade, tourné vers l'entrée : là où la référence met le plan, mais tenu et à l'écart du mur.",
        "Le plan compact en haut, sous vitre ; en bas, le nom de la station, la sortie 4 et les services. Le mur de l'entrée reste nu."]),
]

# l'angle sur la référence, par la caméra de la référence : la même zone dans chaque rendu
ref = Image.open(RACINE / 'ville/references/02-entree-metro-cyber-train-station.jpeg').convert('RGB')
Z = (120, 60, 330, 240)
def zone(im, z, taille, k=1.0): return im.crop(tuple(round(c * k) for c in z)).resize(taille, Image.LANCZOS)
T = (560, 480)
zone(ref, Z, T).save(SCENE / 'pages/ref-plan-angle.png')
# le relevé : l'angle (x = −2,92) et le plan de la référence (de y = 10,92 à 13,29, devant l'angle), dessinés sur la référence
F, U0, V0, H = 613.3, 354, 172.5, 1.15
def P(x, y, z): return (U0 + F * x / y, V0 - F * (z - H) / y)
k = 6; r = ref.crop(Z).resize(((Z[2] - Z[0]) * k, (Z[3] - Z[1]) * k), Image.LANCZOS); d = ImageDraw.Draw(r)
def L(a, b, c, w=4): d.line([((a[0] - Z[0]) * k, (a[1] - Z[1]) * k), ((b[0] - Z[0]) * k, (b[1] - Z[1]) * k)], fill=c, width=w)
L(P(-2.92, 12, 0.15), P(-2.92, 12, 4.0), (230, 40, 40))                        # l'angle
for z in (0.15, 3.0): L(P(-2.92, 12, z), P(-2.92, 16, z), (230, 40, 40), 3)     # le mur de l'entrée
for z in (1.22, 2.185): L(P(-2.832, 10.92, z), P(-2.832, 13.29, z), (40, 200, 255), 4)   # le plan de la référence
for y in (10.92, 13.29): L(P(-2.832, y, 1.22), P(-2.832, y, 2.185), (40, 200, 255), 4)
r.resize((1100, 943), Image.LANCZOS).save(SCENE / 'pages/ref-plan-angle-releve.png')
for p, _, _ in ETATS:
    im = Image.open(SCENE / f'rendus/26-plan-angle/{p}-camera.png').convert('RGB')
    zone(im, Z, T, im.size[0] / 736).save(SCENE / f'rendus/26-plan-angle/{p}-angle.png')

def img(src, w, h=None, cls=''):
    s = f'height:{h}px;' if h else ''
    return f'<img src="{e(src)}" style="width:{w}px;{s}" class="{cls}">'
def fig(src, w, cap, h=None):
    return f'<figure>{img(src, w, h, "th" if h else "")}<figcaption class="cap" style="width:{w}px">{e(cap)}</figcaption></figure>'

src = {s['fichier']: s for s in json.loads((SCENE / 'recherche/17-plan-quartier/sources.json').read_text())}
photos = ''.join(fig(f'{REC}/{dos}/{n:02d}.jpg', 440, cap, 330) for dos, n, cap in PHOTOS)
lic = sorted({src[f'{dos}/{n:02d}.jpg']['licence'] for dos, n, _ in PHOTOS})

angles = ''.join(fig(f'{REN}/{p}-angle.png', 330, nom.split(' · ')[0]) for p, nom, _ in ETATS)
etats = []
for p, nom, notes in ETATS:
    etats.append(f'''<section>
  <div class="stitle">{e(nom)}</div>
  <ul class="list">{''.join(f'<li>{e(n)}</li>' for n in notes)}</ul>
  <div class="row" style="align-items:flex-start">
    {fig(f'{REN}/{p}-plan.png', 900, "Depuis le trottoir : l'angle, le plan, les portiques.")}
    {fig(f'{REN}/{p}-murs-entree.png', 900, "Sous l'auvent : le mur gauche de l'entrée (la vue de ta capture).")}
  </div>
</section>''')

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../../../hero/outils/plan_style.css">
<style>body{{flex-direction:column;gap:60px}} section{{width:1900px}} .th{{object-fit:cover}}</style>
</head><body>
<section>
  <div class="stitle">Scène 1, l'entrée du métro · le plan du quartier, trop près de l'angle</div>
  <div class="snote">09/12/2026 · le relevé de l'angle · 3 prototypes, à la vraie échelle, avec les murs A · rendus dans le style retenu, l'animé</div>
  <div class="txt">J'ai remesuré l'angle sur la référence : il est au bon endroit (x = −2,92 m) ; le bord du mur éclairé de l'entrée tombe pile sur la ligne rouge. Les murs n'ont donc pas à bouger. Ce qui coince, c'est la place : entre l'angle et l'avant des portiques, le mur de l'entrée n'a que 1,90 m, et le plan de la référence en fait 2,37. Dans la référence, il ne tient d'ailleurs pas sur le mur : il est debout devant l'angle, à cheval, 1,08 m sur le trottoir et 1,29 m dans l'entrée, sans rien pour le tenir (en bleu).</div>
  <div class="row" style="align-items:flex-start">
    {fig('ref-plan-angle-releve.png', 1100, "Le relevé sur la référence : l'angle et le mur de l'entrée (rouge), le plan de la référence (bleu).")}
    <div class="col" style="gap:20px">{fig(f'../../../textures/plan_quartier/A/carte_compacte.png', 760, "Le plan compact des prototypes, 1,25 × 0,925 m sous la vitre : la carte recadrée autour de la station, l'index de ses lieux, les sorties.")}</div>
  </div>
  <div class="txt">Dans la recherche du 08/12, aucun plan ne touche un angle : ils se tiennent à l'écart des murs, sur le trottoir ou dans la gare.</div>
  <div class="row" style="align-items:flex-start">{photos}</div>
  <div class="cap">Photos : Wikimedia Commons ({e(', '.join(lic))}). Les liens sont dans recherche/17-plan-quartier/sources.json.</div>
  <div class="txt">Par la caméra de la référence, l'angle agrandi : la référence, aujourd'hui, A, B, C.</div>
  <div class="row" style="align-items:flex-start">{fig('ref-plan-angle.png', 330, 'La référence')}{angles}</div>
</section>
{''.join(etats)}
<section>
  <div class="stitle">La question</div>
  <ol class="z">
    <li><b>1</b>Quelle solution : A, B ou C ? Ou garder le plan d'aujourd'hui ?</li>
  </ol>
  <div class="txt">Ma préférence : A. C'est le choix du 08/12, la vitrine contre le mur, avec enfin de l'air autour, et l'allée des portiques redevient libre. B n'en diffère qu'à un pas du mur. C est le plus fidèle à la composition de la référence, avec le plan debout à l'angle, mais il ajoute un grand objet sur le trottoir.</div>
</section>
</body></html>'''

out = SCENE / 'pages/26-plan-angle.html'; out.parent.mkdir(exist_ok=True)
out.write_text(page); print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(out.with_suffix('.png')), ECH], check=True)
