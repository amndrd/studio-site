# La planche des premiers essais « la 3D au rendu 2D » (08/12/2026) : la vue de la caméra de l'entrée du métro, aujourd'hui puis
# dans les familles 1, 2, 3 et 5 de la recherche, chacune avec un détail de l'entrée. Lit les images faites par
# ville/outils/blender/rendu_2d.py dans ville/scenes/1-entree-du-metro/rendus/22-style-2d/, y écrit planche.html et planche.png.
# usage : python3 ville/outils/page_essai_2d.py
import html, subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
DOS = RACINE / 'ville/scenes/1-entree-du-metro/rendus/22-style-2d'

def e(s): return html.escape(s, quote=True)

ESSAIS = [
    ('0-actuel', None, "Aujourd'hui", '#9A9A9A',
     "Le rendu actuel de la scène, pour comparer : une lumière froide, des matières réalistes (le métal, la crasse, les coulures).",
     None),
    ('1-anime', 1, "L'animé en 3D", '#2F7DD3',
     "La matière reste (les taches, l'usure), adoucie comme si elle était peinte. Le soleil est net et chaud ; l'ombre est un bleu "
     "lavande qui s'éclaircit vers le ciel et se réchauffe sous l'auvent, où rebondit la lumière du trottoir. Les caissons et les "
     "écrans rayonnent. Aux silhouettes, un liseré à peine plus sombre, jamais noir.",
     "Un ciel peint au-dessus des toits, quand la caméra le montrera. Des taches et des fissures peintes sur le bitume, qui reste "
     "un grand aplat."),
    ('2-cel', 2, 'Le cel-shading', '#111111',
     "Trois tons francs : le soleil, l'ombre, le fond des recoins. Un trait d'encre sur les arêtes et autour de chaque objet, plus "
     "épais au premier plan. La crasse devient des aplats, les reflets des formes nettes.",
     "Le trait s'accumule sur les objets très détaillés (les lames des rideaux, les grilles des climatiseurs) : il faudra choisir "
     "les arêtes à tracer, ou alléger ces objets."),
    ('3-bd', 3, 'La BD imprimée', '#D6312B',
     "La matière reste, l'ombre est imprimée : une trame de points dans les dégradés, plus serrée aux recoins et sous l'auvent, des "
     "points chauds au bord de la lumière, des hachures au fond des creux. Des ombres roses et violettes, un trait fin aux "
     "silhouettes. Hors du plan net, le rouge et le bleu se décalent comme une impression mal calée (voir les cônes).",
     "Des hachures dessinées pour les objets principaux. La trame est posée sur l'image : à vérifier en mouvement, elle peut "
     "glisser sur les objets."),
    ('5-peint', 5, 'Le peint', '#C9822B',
     "Une lumière haute et chaude, des ombres bleu ciel. La couleur varie d'une touche à l'autre, le bord de l'ombre est posé en "
     "touches, les surfaces deviennent des aplats de pinceau, les fils et les arêtes sont repris d'un trait cassé. Les enseignes, "
     "les plans et les petites lumières restent nets.",
     "Les aplats sont faits par un filtre sur l'image : il scintillerait dès que la caméra bouge. Pour le site, il faudra peindre "
     "les touches sur les objets eux-mêmes, dans leurs textures."),
]

def essai(fichier, n, nom, coul, change, pousser):
    num = f'<span class="num" style="background:{coul}">{n}</span> ' if n else ''
    txt = f'<span class="lbl">{"Ce qui change" if n else "Le rendu"}</span><div class="txt">{e(change)}</div>'
    if pousser: txt += f'<span class="lbl">À pousser</span><div class="txt">{e(pousser)}</div>'
    return (f'<section><div class="stitle">{num}{e(nom)}</div>'
            f'<img class="vue" src="{fichier}-camera.png">'
            f'<div class="two"><figure><img src="{fichier}-detail.png"><div class="cap">Le détail de l\'entrée, rendu au double</div></figure>'
            f'<div class="col">{txt}</div></div></section>')

corps = f'''<section><div class="h1">La 3D au rendu 2D · premiers essais</div>
<div class="snote">L'entrée du métro, vue de la caméra · le même modèle, la même caméra, le même soleil : seul le rendu change · 08/12/2026</div>
<div class="big">La scène est rendue une fois avec toutes ses couches : les couleurs, le soleil et ses ombres, les recoins, les normales,
la profondeur, les lumières, le contour de chaque objet. Chaque style est ensuite composé à partir de ces couches, sans refaire le
rendu (quinze secondes pour les quatre). Les quatre réchauffent la lumière vers le couchant de tes références ; la direction du soleil
et ses ombres ne changent pas. Les enseignes, les plans et les affiches restent lisibles partout.</div></section>
{''.join(essai(*x) for x in ESSAIS)}
<section><div class="stitle">Mon avis</div>
<ul class="list">
<li><b>L'animé (1) est le plus proche de notre design.</b> Tout ce qu'on a modélisé se lit encore, et rien n'y bouge quand la caméra bouge : c'est celui qui passe le plus facilement à toute la ville.</li>
<li><b>La BD (3) a le plus de caractère.</b> C'est le plus « signature » ; il demande encore des hachures dessinées et un test en mouvement.</li>
<li><b>Le cel-shading (2) est net et lisible</b>, mais son trait charge les objets les plus détaillés.</li>
<li><b>Le peint (5) est le plus fragile</b> : beau en image fixe, il faudra le reconstruire dans les textures pour qu'il tienne en mouvement.</li>
</ul></section>
<section><div class="stitle">Questions</div>
<ul class="list">
<li>Quel style (ou quels deux) on pousse ?</li>
<li>Veux-tu quelques secondes de caméra en mouvement dans chaque style retenu, pour voir s'il tient ?</li>
</ul></section>'''

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>La 3D au rendu 2D · premiers essais</title>
<link rel="stylesheet" href="../../../../../hero/outils/plan_style.css">
<style>
body{{font-family:"Inter","Helvetica Neue",Helvetica,Arial,sans-serif;display:flex;flex-direction:column;gap:36px;padding:60px}}
section{{width:1600px;box-sizing:border-box;display:flex;flex-direction:column;gap:14px}}
.h1{{font-size:40px;font-weight:600;letter-spacing:-.01em}}
.big{{font-size:22px;line-height:1.5;max-width:1500px;color:#222}}
.num{{display:inline-block;width:34px;height:34px;border-radius:17px;color:#fff;font-size:19px;text-align:center;line-height:34px;margin-right:6px}}
.stitle{{font-size:28px}} .snote{{font-size:16px}}
img.vue{{width:100%;display:block}}
.two{{display:grid;grid-template-columns:780px 1fr;gap:36px}}
.two figure{{margin:0;display:flex;flex-direction:column;gap:6px}} .two figure img{{width:780px;display:block}}
.cap{{font-size:15px;color:#6B6B6B}}
.col{{display:flex;flex-direction:column;gap:8px}}
.lbl{{display:block;margin:8px 0 0;font-size:17px;color:#6B6B6B}}
.txt{{font-size:19px;line-height:1.5}}
ul.list{{font-size:19px;line-height:1.5;max-width:1500px;display:flex;flex-direction:column;gap:10px}}
b{{font-weight:600;color:#111}}
</style></head><body>
{corps}
</body></html>'''

out = DOS / 'planche.html'
out.write_text(page)
print('écrit', out)
png = DOS / 'planche.png'
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(png), '1'], check=True)
subprocess.run(['/opt/homebrew/bin/python3.14', '-I', '-c', 'import sys; from PIL import Image; im = Image.open(sys.argv[1]); '
                'im.crop((0, 0, 1720, im.height)).save(sys.argv[1]); print(im.size)', str(png)], check=True)
