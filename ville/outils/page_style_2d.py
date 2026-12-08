# Les planches de la recherche « la 3D au rendu 2D » (08/12/2026) : tes références lues, les briques, mon avis, les tests,
# puis les sept familles de styles avec leurs images. Lit ville/recherche/style-2d/sources.json et ville/references/style-2d/,
# écrit planche.html et familles.html dans ville/recherche/style-2d/ et les exporte en PNG avec hero/synthese/export.mjs.
# usage : python3 ville/outils/page_style_2d.py
import html, json, subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
DOS = RACINE / 'ville/recherche/style-2d'
REFS = '../../references/style-2d'
SRC = json.loads((DOS / 'sources.json').read_text())

def e(s): return html.escape(s, quote=True)

FAM = {1: ("L'animé en 3D", '#2F7DD3'), 2: ('Le cel-shading', '#111111'), 3: ('La BD imprimée', '#D6312B'),
       4: ('Le concept art', '#B347C9'), 5: ('Le peint', '#C9822B'), 6: ("L'aquarelle et l'encre", '#5E8F9E'),
       7: ('La ligne claire', '#7A9A3A')}

def pastille(n):
    nom, c = FAM[n]
    return f'<span class="pill" style="background:{c}">{n} · {e(nom)}</span>'

# ───────────────────────── tes références ─────────────────────────
TES = [
    ('01-anime-rue-au-couchant.jpeg', 1, 'Une rue au couchant, en 3D'),
    ('02-anime-echoppe-aux-carpes.jpeg', 1, "L'échoppe aux carpes, de près"),
    ('03-anime-echoppe-de-jour.jpeg', 1, "L'échoppe de jour"),
    ('04-anime-rue-au-grillage.jpeg', 1, 'Une rue au grillage, ciel bleu'),
    ('05-peint-ruelle-zazu.jpeg', 5, 'Une ruelle peinte : de la 2D, ta cible « plus cartoon »'),
    ('06-spider-verse-brownstones.jpeg', 3, 'Spider-Verse : les brownstones, la voiture en décalage de couleurs'),
    ('07-spider-verse-hotel-la-nuit.jpeg', 3, "Spider-Verse : l'hôtel la nuit, les néons"),
    ('08-spider-verse-passerelle-visions.jpeg', 3, 'Spider-Verse : la passerelle VISIONS'),
    ('09-spider-verse-panaderia.jpeg', 3, 'Spider-Verse 2 : la boulangerie, rue de Brooklyn'),
    ('10-spider-verse-immeubles-de-gwen.jpeg', 4, 'Spider-Verse 2 : les immeubles du monde de Gwen'),
    ('11-spider-verse-metro-aerien.jpeg', 3, 'Spider-Verse 2 : le métro aérien au crépuscule'),
    ('12-spider-verse-concept-ville.jpeg', 4, 'Spider-Verse : la ville vue de haut, concept peint'),
    ('13-spider-verse-tours-roses.jpeg', 4, 'Spider-Verse 2 : les tours de verre roses'),
    ('14-spider-verse-mumbattan.jpeg', 4, 'Spider-Verse 2 : Mumbattan, concept'),
]
tes = ''.join(f'<figure class="ref"><img src="{REFS}/{f}"><div class="cap"><b>{i:02d}</b> {e(c)}</div>{pastille(n)}</figure>'
              for i, (f, n, c) in enumerate(TES, 1))

BRIQUES = [
    ("L'ombrage en paliers", 'La lumière en deux ou trois tons nets, au lieu d\'un dégradé.', 'EEVEE : le nœud « Shader to RGB » et une rampe de couleur', 3),
    ('Les contours', 'Le trait autour des formes, aux plis et aux arêtes.', 'Freestyle au rendu, Line Art (Grease Pencil), ou la coque inversée de Guilty Gear', 3),
    ('Les textures à plat', 'Des aplats et des dégradés doux, la saleté en formes dessinées, pas de grain photo.', 'Dessinées par script, comme nos enseignes', 3),
    ('Les textures peintes', 'Des touches de pinceau, la lumière peinte dans la couleur.', 'Touches de pinceau fabriquées par script', 2),
    ('Les trames et hachures', "Des points ou des traits dans les ombres, comme une BD imprimée.", "Un shader en coordonnées d'écran, ou un post-traitement", 3),
    ('Le décalage des couleurs', "Au lieu du flou, l'objet se dédouble en rouge et en bleu (Spider-Verse).", 'Post-traitement', 3),
    ('Le filtre peinture', 'Le rendu entier transformé en touches de pinceau.', 'Le nœud Kuwahara du compositeur : rapide, mais il scintille en mouvement', 2),
    ('Le ciel et les nuages peints', "Un grand ciel dessiné au lieu d'un ciel physique.", 'Une image peinte en fond, des nuages en plans découpés', 2),
    ('La lumière choisie', 'Des ombres colorées (violettes, bleues), des reflets en formes, des liserés en contre-jour.', 'Réglages de lumière et de couleur', 3),
    ("L'animation « en deux »", "12 images par seconde : le mouvement saccadé du dessin animé.", 'Un réglage au rendu', 3),
]
def points(n): return '<span class="dots">' + '●' * n + '<span class="off">' + '●' * (3 - n) + '</span></span>'
briques = ''.join(f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td><td>{e(c)}</td><td>{points(n)}</td></tr>' for a, b, c, n in BRIQUES)

planche = f'''<section>
  <div class="h1">La 3D au rendu 2D</div>
  <div class="snote">Recherche du 08/12/2026, pour la ville · 72 images en 7 familles (deuxième planche) · sources dans ou-chercher.md</div>
  <div class="txt big">Oui, je vois ce que tu imagines : une ville en 3D dont chaque image a l'air dessinée ou peinte. La 3D donne la caméra, la profondeur et une lumière juste d'une image à l'autre. Les couleurs, les ombres et les contours, eux, sont <b>choisis</b>, comme dans un dessin, au lieu d'être calculés comme dans une photo. On appelle ça le rendu non photoréaliste (NPR). Il y a plusieurs familles, et tes 14 références en couvrent quatre.</div>
</section>
<section>
  <div class="stitle">Tes références, lues</div>
  <div class="grid refs">{tes}</div>
  <ul class="list">
    <li><b>01 à 04, l'animé en 3D.</b> Un vrai décor 3D (on le voit au flou de 02), aux formes simples, aux textures propres et aux couleurs franches, sous un ciel peint. C'est le plus proche de ce qu'on a déjà.</li>
    <li><b>05, le peint.</b> Une peinture numérique, pas de la 3D. En 3D, on s'en approche avec des textures peintes et des touches de pinceau.</li>
    <li><b>06 à 09 et 11, la BD imprimée.</b> Des images du film : modèles 3D, textures peintes, trames et hachures dans les ombres, décalage des couleurs au lieu du flou, contours dessinés.</li>
    <li><b>10 et 12 à 14, le concept art.</b> Les mondes du deuxième film et ses peintures préparatoires : de grands aplats de couleur qui changent avec l'humeur. C'est le plus dur à faire en 3D.</li>
  </ul>
</section>
<section>
  <div class="stitle">Comment on rend la 3D « 2D » : les briques</div>
  <div class="snote">Chaque style est un mélange de ces briques. Les points disent ma facilité avec nos scripts Blender.</div>
  <table><tr><th>La brique</th><th>Ce qu'elle fait</th><th>Dans Blender</th><th>Pour moi</th></tr>{briques}</table>
</section>
<section>
  <div class="stitle">Ce que je sais faire, honnêtement</div>
  <ul class="list">
    <li><b>Bien.</b> Tout ce qui se règle ou se calcule : les paliers, les contours, les trames, les hachures, le décalage des couleurs, le grain du papier, les ciels en dégradé, la couleur des ombres. Et je peux l'appliquer à toute la ville d'un coup. Presque tous nos matériaux passent par une seule fonction (<code>cl.materiau</code>) : un style s'y branche, et tous les objets en profitent. Les enseignes et les affiches, déjà dessinées par mes scripts, se redessinent en aplats sans peine.</li>
    <li><b>Moyen.</b> Le vrai « peint à la main ». Je fabrique les touches de pinceau par programme, et ça peut faire mécanique si on ne travaille pas les formes une par une. Même chose pour les nuages peints et la végétation.</li>
    <li><b>Difficile.</b> Le trait dessiné image par image (Spider-Verse avait une équipe d'encreurs) et le monde de Gwen, qui change de palette d'un plan à l'autre. On peut s'en approcher plan par plan, pas l'appliquer à toute la ville.</li>
    <li><b>Ce que je ne fais pas.</b> Recopier le design d'un film ou d'un jeu (notre ville reste inventée), ni générer des images par IA.</li>
  </ul>
</section>
<section>
  <div class="stitle">Mon avis</div>
  <ul class="list">
    <li><b>Le style 2D va très bien à notre projet.</b> Un site en images précalculées, une caméra guidée, une ville inventée : c'est le terrain idéal du NPR, parce qu'on contrôle chaque image.</li>
    <li><b>Il change notre façon de modéliser.</b> Aujourd'hui on va loin dans le détail réel : boulons, cordons de soudure, coulures. En style 2D, ces petits détails deviennent du bruit. On les simplifie, ou on les dessine en trait. Les formes, les proportions et la composition qu'on a faites restent bonnes : on ajoute une couche de style par-dessus, et on règle le niveau de détail.</li>
    <li><b>Les plus sûrs avec nos scripts : 1 (l'animé en 3D) et 3 (la BD façon Spider-Verse).</b> À eux deux, ils couvrent 9 de tes 14 références. La 4 (le concept art de Gwen) est la plus belle et la plus difficile, mais on peut lui prendre ses couleurs et sa lumière.</li>
    <li><b>Un point pour le site.</b> Le style doit rester stable d'une image à l'autre. Un filtre posé sur l'image entière (Kuwahara) scintille dès que la caméra bouge. Un style posé sur les objets (textures, paliers, trames en espace objet) ne bouge pas.</li>
  </ul>
</section>
<section>
  <div class="stitle">Les tests que je propose</div>
  <ol class="list">
    <li><b>Un objet, quatre styles.</b> Le distributeur de la gare (ou le poteau et ses plaques), au studio, avec la même caméra et la même lumière : (1) l'animé en 3D, (2) le cel-shading franc avec contours, (3) la BD façon Spider-Verse (trames, hachures, décalage), (5) le peint. Une planche côte à côte, tu compares.</li>
    <li><b>La scène, dans les deux meilleurs.</b> La vue de la caméra de l'entrée du métro, refaite dans les deux styles que tu retiens, à côté du rendu actuel.</li>
    <li><b>Si c'est convaincant.</b> Le style devient un réglage de toute la ville (<code>style=</code> dans les scripts), et on retravaille les textures objet par objet, comme on l'a fait pour le modèle.</li>
  </ol>
  <div class="txt">Je préfère tester sur nos propres objets plutôt que de recopier une de tes images : on compare avec ce qu'on a, et la ville reste à nous. Si tu veux une copie pour calibrer le style (par exemple l'échoppe aux carpes), je peux aussi la faire, en test privé.</div>
</section>
<section>
  <div class="stitle">Questions</div>
  <ol class="list">
    <li>Quelles familles veux-tu voir dans le premier test ? Je propose 1, 2, 3 et 5.</li>
    <li>Sur quel objet : le distributeur, le poteau, ou un autre ?</li>
  </ol>
</section>'''

# ───────────────────────── les familles ─────────────────────────
FAMILLES = [
    ('1-anime-en-3d', 1, 'Zenless Zone Zero, les rues stylisées sous Unreal, tes références 01 à 04',
     "De la vraie 3D, avec un éclairage presque normal, mais tout est simplifié. Les arêtes sont arrondies, les textures sans grain photo (aplats, dégradés doux, saleté en formes dessinées). Les couleurs sont saturées, le ciel est peint avec de gros nuages, les ombres sont colorées. Souvent, un léger palier dans l'ombrage.",
     "C'est le plus proche de notre ville : on garde les modèles, on refait les matériaux et le ciel. L'image 08 montre la même échoppe en gris puis en couleurs : c'est notre chemin.", 3,
     ['Une rue japonaise stylisée, sous Unreal', 'Une rue de supérettes, presque réelle mais simplifiée', 'Un carrefour : textures propres, ciel peint',
      'La même rue le jour, au couchant, la nuit', 'Une ville de miHoYo, le studio de Genshin et de Zenless Zone Zero', 'Un angle de rue stylisé, sous Unreal',
      'Une échoppe la nuit : néons, couleurs franches', 'Une échoppe : le modèle gris, puis en couleurs', 'Une façade peinte, en 3D dans Blender',
      "Un décor d'animé fait dans Blender", 'Des cônes et des barrières stylisés', 'Des distributeurs et des boîtes stylisés']),
    ('2-cel-shading', 2, 'Jet Set Radio, The Wind Waker, Gravity Rush, Guilty Gear Xrd, Borderlands',
     "La lumière en deux ou trois tons nets, sans dégradé, et un trait noir autour des formes. Guilty Gear Xrd (GDC 2015) va jusqu'à retoucher les normales à la main pour que les ombres tombent comme dans un dessin. Ses contours viennent d'une coque inversée : une copie du modèle un peu gonflée, vue de l'intérieur.",
     "Dans EEVEE : le nœud « Shader to RGB » suivi d'une rampe de couleur, puis Freestyle ou Line Art pour le trait. Le point délicat sur une ville très détaillée : régler l'épaisseur du trait selon la distance.", 3,
     ['Une rue en cel-shading : aplats, contours, couleurs vives', 'Gravity Rush 2 : une terrasse de café', 'Le noir et blanc pur, sans gris (jeu)',
      'The Wind Waker (2002)', 'Jet Set Radio (2000)', 'Une ruelle en aplats, de jour et de nuit', 'Gravity Rush 2 : la ville en hauteur',
      'Une place en aplats chauds, trait fin (jeu)', 'Un immeuble d\'angle en cel-shading', 'Le même modèle : ombrage réaliste, puis en paliers',
      'La sphère en paliers, et en dégradé', 'Une bibliothèque d\'ombrages : paliers, trames, hachures, pinceau']),
    ('3-bd-imprimee', 3, 'Spider-Man : New Generation (2018) et Across the Spider-Verse (2023), Sony Imageworks',
     "Des modèles 3D simples, des textures peintes, et l'impression de la BD par-dessus. Il y a des points (trames) et des hachures dans les ombres, un décalage rouge et bleu à la place du flou, des contours dessinés, et l'animation à 12 images par seconde. Presque tout se joue au compositing, dans Nuke.",
     "Les trames, les hachures, le décalage et l'animation saccadée se calculent : ●●●. Les textures peintes et les contours expressifs : ●●○. C'est le style le plus « signature », et celui qui va le mieux à une ville.", 3,
     ['Brooklyn de jour : couleurs peintes, lumière franche', 'La ville la nuit, vue d\'en haut', 'Le métro aérien, un toit, la ligne d\'horizon',
      'Une façade de brownstone, texture peinte à plat', 'Les taxis la nuit : des reflets en formes, pas en miroir', 'Une avenue de jour, concept',
      'Un concept au couchant, en contre-plongée', 'La BD d\'origine : aplats, trait, trame', 'Une ville asiatique en BD : fils, enseignes, ciel',
      'Une devanture en BD', 'Des toits en BD, au crépuscule', 'Des hachures dans Blender, sur un modèle 3D']),
    ('4-concept-art', 4, 'Across the Spider-Verse (2023) : le monde de Gwen, Mumbattan',
     "Le monde de Gwen est peint comme une aquarelle dont les couleurs changent avec ses émotions. Imageworks a branché un logiciel d'aquarelle (Rebelle) dans sa chaîne, et a écrit des pinceaux qui existent en 3D. Mumbattan (Mumbai et Manhattan) superpose des couches de couleur et des traits de crayon.",
     "On peut reprendre les palettes, les ciels et les grands blocs de couleur. La peinture qui coule et change d'un plan à l'autre demande un travail plan par plan : ●○○ pour la copier, ●●○ pour s'en inspirer.", 1,
     ['Une rue en blocs de couleur, rose et violet', 'Les tours du monde de Gwen, en aplats', 'La ville dorée, à contre-jour', 'Mumbattan : affiches, foule, couches',
      'Mumbattan, vu à la verticale', "La couleur qui coule, comme de l'aquarelle", 'Une façade de verre, en contre-plongée', 'Les toits de Brooklyn, concept',
      'Mumbattan : fils et bâtiments en couches']),
    ('5-peint', 5, 'Arcane (Fortiche), Le Chat Potté 2 (DreamWorks), Les Mitchell contre les machines (Sony)',
     "Dans Arcane, les textures sont peintes à la main dans Photoshop, ombres et lumières comprises, sur des modèles 3D. Le Chat Potté 2 ajoute des touches de pinceau dans l'ombrage et les reflets. Les Mitchell remplacent les trames de Spider-Verse par des touches de pinceau.",
     "Je peux fabriquer des touches de pinceau par script et peindre la lumière dans les textures. Le risque, c'est le côté mécanique : il faut travailler les formes une par une, comme une vraie peinture. Le filtre Kuwahara de Blender donne un aperçu rapide.", 2,
     ['Arcane : textures et lumière peintes', 'Arcane : Piltover, vue sur les toits', 'Arcane : Zaun, la verdure et la rouille peintes', 'Arcane : un intérieur à la lumière chaude',
      'Une texture de métal peinte à la main, façon Arcane', 'Un tonneau de bois peint à la main', 'Un bol en 3D, rendu comme une peinture (Blender)',
      'Une tour : des normales peintes pour un rendu de peinture', 'Un escalier en 3D, peint (Blender)', 'Un cube en touches de pinceau',
      'Une ruelle : le rendu, puis peint par-dessus']),
    ('6-aquarelle-encre', 6, "Le croquis d'architecture, le monde de Gwen",
     "Un trait d'encre fin et irrégulier, des lavis transparents qui débordent, le blanc du papier laissé visible. En 3D, c'est un trait (Freestyle ou Line Art) qui varie, des aplats pâles, des bords qui bavent et un grain de papier, ajoutés au compositing.",
     "Le trait et le papier sont faciles. Les bords qui bavent et les couleurs qui se mélangent demandent un post-traitement soigné. Très beau en image fixe, plus délicat en mouvement.", 2,
     ['Une échoppe asiatique, encre et aquarelle', 'Une ruelle de café, au trait', 'Une rue, lavis bleu-gris', 'Des tours : perspective et lavis',
      'Un beffroi, lavis rose', "Des maisons au bord de l'eau", 'Une fenêtre fleurie, store rayé']),
    ('7-ligne-claire', 7, 'Jean Giraud (Moebius), Sable (Shedworks, 2021)',
     "Un trait fin et égal, des aplats unis, presque pas d'ombre, des couleurs pastel. Sable le fait en 3D : un ombrage en deux tons et des contours calculés sur l'image (un filtre de Sobel), avec quelques hachures.",
     "Le trait et les aplats sont faciles, avec Freestyle ou un filtre de contours ; les hachures un peu moins. Très lisible pour l'architecture, plus froid et plus « BD franco-belge » que l'animé.", 3,
     ['Moebius : une ville verticale, en bleus', "Moebius : l'intérieur d'un vaisseau", 'Moebius : une pièce verte, en aplats', 'Moebius : le désert, en aplats chauds',
      'Moebius : une rue de village', 'Sable : le désert et une épave, trait fin', 'Sable : un intérieur violet', 'Sable : une falaise', 'Sable : la dune']),
]

def famille(dos, n, prod, comment, nous, niveau, caps):
    items = sorted(k for k in SRC if k.startswith(dos + '/'))
    assert len(items) == len(caps), (dos, len(items), len(caps))
    figs = ''.join(f'<figure><img src="{e(k)}"><div class="cap"><b>{n}·{i:02d}</b> {e(c)}</div></figure>'
                   for i, (k, c) in enumerate(zip(items, caps), 1))
    nom, coul = FAM[n]
    return (f'<section><div class="stitle"><span class="num" style="background:{coul}">{n}</span> {e(nom)}</div>'
            f'<div class="snote">{len(items)} images · {e(prod)}</div><div class="grid">{figs}</div>'
            f'<div class="two"><div><span class="lbl">Comment c\'est fait</span><div class="txt">{e(comment)}</div></div>'
            f'<div><span class="lbl">Avec nos scripts {points(niveau)}</span><div class="txt">{e(nous)}</div></div></div></section>')

familles = ('<section><div class="h1">Les sept familles</div><div class="snote">La 3D au rendu 2D, recherche du 08/12/2026 · les images viennent de Pinterest, leurs liens sont dans sources.json</div></section>'
            + ''.join(famille(*f) for f in FAMILLES))

def page(titre, corps):
    return f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{e(titre)}</title>
<link rel="stylesheet" href="../../../hero/outils/plan_style.css">
<style>
body{{font-family:"Inter","Helvetica Neue",Helvetica,Arial,sans-serif;display:flex;flex-direction:column;gap:40px;padding:60px}}
section{{width:1600px}}
.h1{{font-size:40px;font-weight:600;letter-spacing:-.01em}}
.big{{font-size:22px;line-height:1.5;max-width:1500px;color:#222}}
.grid{{display:flex;flex-wrap:wrap;gap:16px 12px}}
.grid figure{{display:inline-flex;flex-direction:column;gap:6px}}
.grid img{{height:260px;width:auto;max-width:420px;object-fit:cover;display:block;background:#EEE}}
.grid.refs img{{height:236px;max-width:none}}
.grid .cap{{width:0;min-width:100%;font-size:15px;line-height:1.35;color:#6B6B6B}}
.grid .cap b{{color:#111;font-weight:600}}
.pill{{align-self:flex-start;color:#fff;font-size:14px;font-weight:600;padding:2px 8px;border-radius:10px}}
.num{{display:inline-block;width:34px;height:34px;border-radius:17px;color:#fff;font-size:19px;text-align:center;line-height:34px;margin-right:6px}}
.stitle{{font-size:26px}} .snote{{font-size:16px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:40px;border-top:1px solid #E6E6E6;padding-top:16px}}
.two .txt{{font-size:19px;line-height:1.5}}
.lbl{{display:block;margin:0 0 6px;font-size:17px}}
.dots{{letter-spacing:2px;color:#111;margin-left:6px}} .dots .off{{color:#D4D4D4}}
ul.list,ol.list{{font-size:19px;line-height:1.5;max-width:1500px;gap:10px}}
.txt{{font-size:19px;line-height:1.5;max-width:1500px}}
table{{font-size:17px}} th{{font-size:15px}} td b{{font-weight:600}} td{{padding:9px 16px 9px 0}}
code{{font-family:Menlo,monospace;font-size:16px;background:#F2F2F2;padding:1px 4px}}
b{{font-weight:600;color:#111}}
</style></head><body>
{corps}
</body></html>'''

for nom, titre, corps in (('planche', 'La 3D au rendu 2D', planche), ('familles', 'Les sept familles', familles)):
    out = DOS / f'{nom}.html'
    out.write_text(page(titre, corps))
    print('écrit', out)
    subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(DOS / f'{nom}.png'), '1'], check=True)
    png = str(DOS / f'{nom}.png')                                   # the page is 1720 wide: crop the export to it
    subprocess.run(['/opt/homebrew/bin/python3.14', '-c', 'import sys; from PIL import Image; im = Image.open(sys.argv[1]); '
                    'im.crop((0, 0, 1720, im.height)).save(sys.argv[1])', png], check=True)
