# La planche de la nouvelle DA (04/12/2026) : un site normal, de la 3D ajoutée, l'univers de la fabrication.
# Lit da/recherche/sources.json, écrit da/recherche/planche.html et l'exporte en PNG avec hero/synthese/export.mjs.
# usage : python3 da/outils/page_da.py
import json, html, subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
DOS = RACINE / 'da/recherche'
SRC = json.loads((DOS / 'sources.json').read_text())

THEMES = [
    ('1-bras-sur-fond-blanc', 'Des bras sur fond blanc', 'industriels et collaboratifs, en studio',
     "Un seul objet, éclairé comme un produit, sur un fond qui se fond dans la page : c'est ce qui rend ta référence Nexa si propre. Deux familles : le bras industriel massif (01·08, 01·10), ou le cobot plus doux, en tubes blancs et capots ronds (01·05, 01·06). Le cobot se lit mieux à petite taille et paraît plus « studio »."),
    ('2-usine-blanche', "L'usine blanche", 'salles blanches, lignes de production, lumière zénithale',
     "L'usine claire existe : salles blanches, sols laqués, lumière du plafond (02·01, 02·04, 02·06). Elle peut servir de décor de fond, flou et clair, derrière l'objet net. Mieux en arrière-plan de section qu'en scène à visiter."),
    ('3-sites-de-robotique', 'Des sites de robotique', 'comment les marques de robots se présentent',
     "Les meilleurs restent sobres : fond clair, un robot détouré, un grand titre et des chiffres (03·01, 03·04, 03·05). Re-Industrializing (03·01) est presque ton idée : un bras blanc sur fond gris clair, un titre, deux boutons."),
    ('4-la-3d-dans-un-site-soigne', 'La 3D dans un site soigné', 'un objet 3D, et le reste en 2D',
     "La 3D tient dans un objet ou une section, jamais dans toute la page : le reste est une mise en page 2D classique, lisible et rapide. Les ombres douces et les fonds blancs (04·04, 04·05) relient l'objet 3D à l'interface."),
    ('5-technique-et-typographie', 'Technique et typographie', 'fiches, étiquettes, numéros, chasse fixe',
     "L'univers de l'usine passe surtout par le graphisme : numéros de section (01, 02…), étiquettes de pièce, cotes, repères, texte en chasse fixe (05·06, 05·09, 05·10). Le bloc de texte de Nexa, en police mono, fait déjà ce travail."),
    ('6-vues-eclatees', 'Des vues éclatées', 'le projet décomposé en pièces',
     "La vue éclatée montre ce qu'il y a dedans. Pour un studio, c'est l'image parfaite : un site ou une app qui s'ouvre en couches (interface, code, données, serveur), comme 06·02 ou 06·07."),
    ('7-chaine-de-montage', 'La chaîne de montage', 'tapis, postes, étapes',
     "Le tapis donne un ordre : une étape par poste. C'est une bonne image pour la méthode (brief, maquette, développement, mise en ligne), ou pour faire défiler les projets un par un."),
    ('8-presenter-les-projets', 'Présenter les projets', 'grilles, cartes, bento, index',
     "Trois formes reviennent : les cartes en éventail (08·04), le bento qui mélange tailles et formats (08·06, 08·08), et l'index en liste. Les cartes peuvent pencher au survol, comme la référence Looksrare."),
]

def e(s): return html.escape(s, quote=True)

def section(tid, titre, sous, note, n):
    items = sorted((k, v) for k, v in SRC.items() if k.startswith(tid + '/'))
    figs = ''.join(f'<figure><img src="{e(k)}" alt=""><div class="cap"><b>{n}·{i:02d}</b> {e(v["titre"][:90])}</div></figure>'
                   for i, (k, v) in enumerate(items, 1))
    return (f'<section class="theme"><div class="stitle">{n} {e(titre)}</div>'
            f'<div class="snote">{len(items)} images · {e(sous)}</div><div class="grid">{figs}</div>'
            f'<div class="keep"><span class="lbl">À retenir</span><div class="txt">{e(note)}</div></div></section>')

notes = '''<div class="colw notes">
<section>
  <div class="stitle">La nouvelle DA, en une phrase</div>
  <div class="txt">Un site normal, rapide et lisible, sur un fond blanc de studio. La 3D y est ajoutée par petites touches, dans l'univers de la fabrication : on construit le projet du client comme une pièce en usine.</div>
  <div class="row">
    <figure><img src="../references/arm.gif" style="height:210px"><div class="cap">Ta référence : Nexa, un bras blanc et un texte mono</div></figure>
    <figure><img src="../references/usine-robotique.jpeg" style="height:210px"><div class="cap">Ta référence : l'usine dans la lumière blanche</div></figure>
  </div>
</section>
<section>
  <div class="stitle">Mon avis</div>
  <ul class="list">
    <li><b>La bonne direction.</b> Un site normal avec de la 3D vaut mieux qu'un monde à visiter : il se charge vite, il marche sur téléphone, on y trouve tout de suite tes projets. La 3D devient une signature, pas un passage obligé.</li>
    <li><b>Le fond blanc est un vrai choix.</b> Presque tous les sites de robots sont sombres et bleus. Le blanc de studio fait « photo de produit » et « atelier propre ». C'est plus rare et ça vieillit mieux.</li>
    <li><b>Le bras qui suit la souris marche.</b> On le calcule nous-mêmes : la base tourne vers la souris, l'épaule et le coude se plient pour l'atteindre, le poignet la vise. Le bras suit avec un temps de retard et de l'inertie. Sans souris, il reprend un petit geste de travail. Ça ne demande que trois ou quatre articulations, et un modèle 3D léger.</li>
    <li><b>Le bras doit être le nôtre.</b> On le modélise dans Blender comme le bureau : vraie échelle, détails modélisés, une seule couleur de signal. Pas de bras KUKA ou ABB reconnaissable.</li>
    <li><b>Le bureau change d'éclairage.</b> Il a été rendu dans un labo sombre et souterrain. Sur fond blanc, il faut le ré-éclairer en studio, ou le montrer comme une image encadrée (une « fenêtre » sur l'atelier).</li>
  </ul>
</section>
<section>
  <div class="stitle">Trois directions</div>
  <ol class="list">
    <li><b>A. La pièce unique.</b> Un seul bras au centre du hero, rien d'autre. Au scroll il sort de l'écran, et chaque section reçoit son objet : le bureau, un écran, un téléphone. C'est la plus sobre et la plus sûre.</li>
    <li><b>B. Le poste de fabrication.</b> Le bras travaille sur une table où le projet se monte : au scroll, il pose les couches d'un site, en vue éclatée (thème 6). Le site raconte « on fabrique ton projet ».</li>
    <li><b>C. L'usine blanche.</b> Une ligne de machines dans la lumière blanche : un poste par compétence (sites, apps, 3D, IA, automatisation). Au scroll, on longe la ligne. C'est la plus riche, mais elle se rapproche du monde à visiter.</li>
  </ol>
  <div class="txt"><b>Ma recommandation : A pour le hero, B pour la suite.</b> Le hero reste simple et rapide. La « fabrication » arrive une fois que le visiteur scrolle, dans une ou deux sections.</div>
</section>
<section>
  <div class="stitle">Le déroulé possible du site</div>
  <ol class="list">
    <li><b>01 Hero.</b> Le bras, un titre (qui on est), une phrase, deux boutons : voir les projets, nous écrire.</li>
    <li><b>02 L'atelier.</b> Le bras sort, le bureau entre : qui je suis, comment je travaille.</li>
    <li><b>03 Ce qu'on fabrique.</b> Les compétences en vue éclatée : une couche par métier.</li>
    <li><b>04 Les projets.</b> Des cartes en « fiche de pièce » : numéro de lot, matériaux (la technique), délai, résultat. Un filtre par rubrique (Gérer, Fidéliser, 3D et AR, Automatiser…). Au survol, la carte penche et montre une vidéo.</li>
    <li><b>05 La méthode.</b> La chaîne de montage : brief, maquette, développement, mise en ligne.</li>
    <li><b>06 Contact.</b> Un bon de commande : ce que tu veux fabriquer, ton budget, ton délai.</li>
  </ol>
</section>
<section>
  <div class="stitle">La charte</div>
  <ul class="list">
    <li><b>Fond</b> blanc cassé de studio (#F3F3F1), sans dégradé ; les objets 3D posés dessus avec une ombre douce.</li>
    <li><b>Texte</b> presque noir. <b>Une seule couleur de signal</b>, à choisir : orange de sécurité, jaune machine, ou bleu électrique.</li>
    <li><b>Deux polices</b> : une sans-serif grasse pour les titres, une mono pour les étiquettes, les numéros et les fiches.</li>
    <li><b>Les détails d'usine</b> : numéros de section, repères en croix, cotes, étiquettes de pièce. Toujours en petit, jamais en décor chargé.</li>
  </ul>
</section>
<section>
  <div class="stitle">Questions</div>
  <ol class="list">
    <li>Quelle direction : A, B, C, ou A puis B comme je le propose ?</li>
    <li>Quel bras : l'industriel massif comme Nexa, ou le cobot plus doux ?</li>
    <li>Quelle couleur de signal ?</li>
    <li>Le bureau : on le ré-éclaire en studio blanc, ou on le garde sombre dans un cadre ?</li>
    <li>Les rubriques des projets : celles du 27/11 (Gérer, Fidéliser, 3D et AR, Automatiser, Événements, Jouer…) ?</li>
  </ol>
</section>
</div>'''

cols = [THEMES[:4], THEMES[4:]]
colhtml = ''.join('<div class="colw">' + ''.join(section(*t, f'{THEMES.index(t)+1:02d}') for t in c) + '</div>' for c in cols)

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Nouvelle DA, la fabrication</title>
<link rel="stylesheet" href="../../hero/outils/plan_style.css">
<style>
body{{font-family:"Inter","Helvetica Neue",Helvetica,Arial,sans-serif}}
section.theme{{width:1500px}}
.grid{{display:flex;flex-wrap:wrap;gap:14px 12px}}
.grid figure{{display:inline-flex;flex-direction:column;gap:6px}}
.grid img{{height:190px;width:auto;max-width:320px;object-fit:cover;display:block;background:#EEE}}
.grid .cap{{width:0;min-width:100%;font-size:11px;line-height:1.35;color:#6B6B6B}}
.grid .cap b{{color:#111;font-weight:600}}
.keep{{border-top:1px solid #E6E6E6;padding-top:14px;display:flex;flex-direction:column;gap:4px;max-width:1100px}}
.keep .lbl{{margin-top:0}}
.notes section{{width:640px}}
.notes b{{font-weight:600;color:#111}}
</style></head><body>
{notes}
{colhtml}
</body></html>'''

out = DOS / 'planche.html'
out.write_text(page)
print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(DOS / 'planche.png'), '1'], check=True)
