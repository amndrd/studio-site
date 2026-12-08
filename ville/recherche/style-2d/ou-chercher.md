# La 3D au rendu 2D : où chercher, et ce que j'ai trouvé (08/12/2026)

Recherche pour la ville : les styles qui font passer de la 3D pour du dessin ou de la peinture. Les 72 images sont rangées en 7 familles dans les dossiers 1 à 7, avec leur lien dans `sources.json`. Elles ne sont pas publiées dans le dépôt.

Il y a deux planches :
- `planche.png` : tes références lues, les briques techniques, ce que je sais faire, mon avis, les tests proposés ;
- `familles.png` : les 7 familles en images.

On les refait avec `python3 ville/outils/page_style_2d.py` (il faut Node et Playwright pour l'export, comme pour les autres planches). Tes 14 références sont copiées dans `ville/references/style-2d/`.

## Spider-Verse (Sony Imageworks)

- **Le look créé au compositing, dans Nuke** (Foundry) : https://www.foundry.com/insights/film-tv/graphic-look-in-comp-spiderman
- **« If it's not broke, break it »** : modèles simples, détails dessinés, animation en deux (Cartoon Brew) : https://www.cartoonbrew.com/feature-film/if-its-not-broke-break-it-sony-imageworks-renegade-approach-to-spider-man-into-the-spider-verse-167321.html
- **Le premier film en images de synthèse avec une équipe d'encreurs** (Befores & Afters, film 2) : https://beforesandafters.com/2023/06/28/this-was-the-first-cg-animated-movie-ive-ever-heard-of-that-actually-had-a-dedicated-inking-team/
- **Le fait-main d'Across the Spider-Verse** (Befores & Afters) : https://beforesandafters.com/2024/01/10/giving-spider-man-across-the-spider-verse-that-crucial-hand-made-quality/
- **Les décors du film 2 avec Nuke, Mari et Katana** (Foundry) : https://foundry.com/insights/film-tv/across-the-spider-verse-nuke-mari-katana
- **« Repainting the Spider-Verse »** : l'aquarelle de Rebelle branchée dans la chaîne, pour le monde de Gwen (SIGGRAPH) : https://history.siggraph.org/learning/repainting-the-spider-verse-by-maccari-grochola-nicol-blaskovic-and-fapso
- **La création de l'univers du film 1** (AWN) : https://www.awn.com/animationworld/creating-stylized-universe-sonys-spider-man-spider-verse

## Le peint

- **Arcane** : l'art traditionnel mêlé à la 3D pour les décors (80.lv) : https://80.lv/articles/arcane-artists-show-how-they-combine-traditional-art-3d-for-backgrounds
- **Arcane** : un regard sur ses textures (80.lv) : https://80.lv/articles/a-closer-look-at-texturing-in-arcane-part-2
- **Arcane, les coulisses** (3DVF, en français) : https://3dvf.com/redaction/arcane-les-coulisses-de-la-serie-evenement-issue-de-league-of-legends/
- **Le Chat Potté 2** : le style peint de DreamWorks (Befores & Afters) : https://beforesandafters.com/2023/01/11/heres-how-dreamworks-lent-a-whole-new-brand-of-stylized-look-and-feel-to-puss-in-boots-the-last-wish
- **Le Chat Potté 2** : le retour à l'illustration de conte (AWN) : https://www.awn.com/animationworld/puss-boots-last-wish-returns-its-fairy-tale-illustration-roots
- **Le Robot sauvage** : « pour un buisson peint, peins le buisson » (Befores & Afters) : https://beforesandafters.com/2025/01/10/if-you-want-a-painterly-bush-paint-the-bush/
- **Les Mitchell contre les machines** : l'aspect fait-main (blog du SIGGRAPH) : https://blog.siggraph.org/?p=13404
- **Les Mitchell** : transformer une peinture en images animées (Befores & Afters) : https://beforesandafters.com/2021/04/29/turning-a-painting-into-moving-images-reveals-a-lot-of-things/
- **Les Tortues Ninja : Teenage Years**, le carnet d'ado (Befores & Afters) : https://beforesandafters.com/2023/09/07/we-wanted-to-imply-teenage-imperfection-everywhere/

## Le cel-shading et la ligne claire (jeux)

- **Guilty Gear Xrd**, le talk de la GDC 2015 : https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The
  - ses diapositives : https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf
  - les contours d'Arc System Works : https://docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng
- **Sable** : le style affiné pour la lisibilité, GDC 2022 (Game Developer) : https://www.gamedeveloper.com/marketing/how-shedworks-refined-the-art-of-sable-in-pursuit-of-readability
- **Un rendu Moebius en post-traitement** (Maxime Heckel) : https://blog.maximeheckel.com/posts/moebius-style-post-processing
- **Zenless Zone Zero et l'animé urbain** : je n'ai pas trouvé de démontage technique publié, seulement des descriptions de la direction artistique.

## Blender

- **Le projet NPR de Blender** (la conception) : https://projects.blender.org/blender/blender/issues/120403
- **La version d'essai NPR** (CG Channel, déc. 2024) : https://www.cgchannel.com/2024/12/check-out-blenders-experimental-non-photorealistic-rendering-build/
- **Goo Engine** et la Blender Foundation (80.lv) : https://80.lv/articles/goo-engine-devs-team-up-with-blender-foundation-on-blender-npr-prototype
- **Le nœud Kuwahara**, le filtre peinture du compositeur : https://docs.blender.org/manual/en/dev/compositing/types/creative/kuwahara.html
- **Le shading de Wing It!**, un court métrage NPR du Blender Studio : https://studio.blender.org/blog/shading-and-rendering-of-wing-it

## Les pages Pinterest d'où viennent les images

Les pages « ideas » de Pinterest suivantes ont servi :
- across-the-spider-verse-background-art, spider-verse-comic-style-city, spiderverse-comic-style-visuals-city, spider-verse-city-concept-art, spiderverse-environment-art ;
- stylized-japanese-environment, stylized-cyberpunk-environment, blender-stylized-environment, stylized-street-props, npr-blender ;
- cel-shaded-environment, cel-shading-games, 3d-cell-shading ;
- arcane-environment, arcane-hand-painted-textures, painterly-shader-blender, blender-comic-shader, urban-comic-scene ;
- ink-and-watercolor-architecture, 3d-watercolor, moebius-art, moebius-comics.

Le tableau « sable-game » d'un utilisateur a aussi servi. Le lien exact de chaque image est dans `sources.json`.

## Les mots-clés

- **Généraux :** NPR, non-photorealistic rendering, stylized rendering, toon shader, cel shading, painterly shader, hand-painted textures.
- **Blender :** Shader to RGB, Freestyle, Line Art, Grease Pencil, Kuwahara, toon shader EEVEE, inverted hull outline.
- **Spider-Verse :** halftone shader, Kirby dots, hatching shader, chromatic aberration, animating on twos.
- **Les familles :** anime environment 3D, stylized Japanese street, watercolor shader, ink and wash, ligne claire, Moebius shader.
