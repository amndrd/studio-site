# La ville : où chercher, et ce que j'ai trouvé

Les sources de la recherche du 06/12/2026, rangées par sujet, avec ce qu'on en tire pour la ville. Les liens ont été vérifiés le soir même par une recherche.

## Des sites en forme de ville ou de monde

- **Client City**, une ville-portfolio en three.js où chaque projet est un bâtiment, au coucher du soleil, et qui marche sur téléphone : https://discourse.threejs.org/t/client-city-a-walkable-3d-portfolio-city-built-with-three-js/95487
- **San Rita** (Codrops) : au clic sur un projet, la caméra va à son point de la carte. Ils le décrivent comme un seul plan continu, pas une transition de page. La toile 3D reste montée en dehors de la mise en page, et ne se recharge donc jamais. C'est le modèle de notre navigation : https://tympanus.net/codrops/?p=112156
- **HekTek City** : une ville en R3F, avec une caméra guidée sur des courbes de Bézier : https://discourse.threejs.org/t/showcase-hektek-city-v4-an-autonomous-cyberpunk-portfolio-r3f-antd-cloudflare-r2/88344
- **Bruno Simon, portfolio 2025** : son étude de cas sur Awwwards, « Rebuilding my portfolio for the WebGPU era ». Le monde est préparé dans Blender : https://www.awwwards.com/brunos-portfolio-case-study.html
- **Tjuvholmen** : la maquette interactive d'un quartier d'Oslo : https://discourse.threejs.org/t/tjuvholmen-in-3d-an-interactive-model-of-a-waterfront-neighbourhood-in-oslo/95035
- **Où continuer :** Awwwards (filtre three.js et WebGL), la catégorie « Showcase » du forum three.js, Codrops.

## La technique (pour l'adaptation au site)

- **La caméra sur un trajet fait dans Blender, avec GSAP** (Codrops, juillet 2026). La courbe est exportée de Blender, refaite en `CatmullRomCurve3`, et le z de Blender devient le y de three.js : https://tympanus.net/codrops/2026/07/07/building-a-scroll-driven-3d-gallery-using-a-blender-camera-path-with-three-js-and-gsap/
- **Des scrolls « cinéma » avec GSAP** (Codrops, novembre 2025) : https://tympanus.net/codrops/2025/11/19/how-to-build-cinematic-3d-scroll-experiences-with-gsap/
- **Theatre.js**, un éditeur visuel pour animer la caméra au scroll (Codrops, 2023 ; vérifier les versions) : https://tympanus.net/codrops/2023/02/14/animate-a-camera-fly-through-on-scroll-using-theatre-js-and-react-three-fiber/
- **Précalculer la lumière dans Blender pour le web :**
  - https://threejs-journey.com/lessons/creating-a-scene-in-blender
  - https://www.svilenkovic.com/3d/how-to-bake-lighting-for-web
  - https://maverickframe.com/blog/baked-lighting-three-js/
  - Le glTF n'a pas de case pour la lumière précalculée : on l'exporte en texture et on la branche dans three.js (`lightMap`, sur une deuxième carte UV).
- **Compresser :** Meshopt pour la géométrie (`setMeshoptDecoder` dans three.js), et KTX2 pour les textures, après l'export de Blender. Les deux se font avec gltf-transform : https://gltf-transform.dev
- **Les feuilles et les affiches qui s'envolent :**
  - le papier froissé simulé dans Houdini et rejoué dans three.js, avec des textures d'animation de sommets (Codrops, septembre 2026). On fera pareil avec la simulation de tissu de Blender : https://tympanus.net/codrops/2026/09/19/crumbled-paper-houdini-vat-threejs/
  - dérouler une image en shader : https://tympanus.net/codrops/?p=46712

## Les jeux

- **Stray** : la ville vient de la citadelle de Kowloon, par sa densité, ses détails et ses espaces serrés. Les tuyaux et les clims y deviennent des chemins. L'équipe cite aussi Blade Runner.
  - https://gamedeveloper.com/art/stray-giving-character-to-a-futuristic-city
  - https://www.unrealengine.com/developer-interviews/28-people-and-two-cats-inside-the-making-of-stray
- **Mirror's Edge** : la ville blanche, avec des couleurs franches qui guident le joueur (le rouge pour les passages). Le blanc a d'abord été une solution au mal des transports. Il y a de la rugosité, pour que le blanc ne paraisse pas faux. C'est la meilleure leçon pour la direction A ou C : le blanc partout, et la couleur qui guide vers les lieux.
  - https://www.pcgamer.com/on-the-level-the-city-mirrors-edge
  - le talk de DICE au SIGGRAPH 2010 : https://www.slideshare.net/slideshow/style-and-gameplay-in-the-mirrors-edge/127661765
- **Zero Parades** (ZA/UM), ta référence 08. Michel Donze y fait des « look tests » : la texture est mêlée de projection depuis la caméra et de cartes UV, et la 3D est cassée pour coller au dessin à la main : https://mdonze.artstation.com/projects/XaeZP3
- **À regarder aussi** (sans recherche faite ce soir) :
  - **Yakuza / Like a Dragon** : Kamurocho, un seul quartier très dense, réutilisé de jeu en jeu. C'est notre idée d'un seul îlot ;
  - **Ghostwire: Tokyo** : les ruelles, les supérettes, les distributeurs ;
  - **Persona 5** : le raccord entre l'interface 2D et la ville 3D ;
  - **Disco Elysium** : la ville de Revachol, du même studio que Zero Parades.

## Les films et les livres

- **Tekkonkinkreet** (2006) : Treasure Town, une ville inventée entre Tokyo, Hong Kong et Istanbul. Les décors au crayon sont de Shinji Kimura, en « pseudo-3D » très dense. Le film a reçu le prix de la meilleure direction artistique au Tokyo International Anime Fair 2008. C'est exactement l'idée d'une ville inventée mais crédible.
  - https://linesandcolors.com/2008/08/13/tekkon-kinkreet-background-art/
  - https://gizmodo.com/background-art-from-tekkonkinkreet-is-beautiful-and-hau-1564040492
- **La coupe de la citadelle de Kowloon** : dessinée par Hitomi Terasawa pour *Kowloon City: An Illustrated Guide* (1997), d'après le relevé d'une équipe japonaise avant la démolition. C'est le modèle de notre coupe, et peut-être d'une page du site.
  - https://spoon-tamago.com/detailed-cross-section-of-the-kowloon-walled-city-created-by-japanese-researchers/
  - https://www.thisiscolossal.com/2024/07/kowlooon-walled-city-illustration/
- **À regarder** :
  - *Akira* et *Ghost in the Shell* (1995), pour la ville dense ;
  - *Chungking Express*, pour les ruelles et les néons de Hong Kong ;
  - *Blade Runner* ;
  - *Playtime* de Jacques Tati : Tativille, une ville entière construite en décor ;
  - les décors en coupe de Wes Anderson, pour cadrer le labo comme la référence 05.

## Blender : construire une ville vite

- Les « Lazy Tutorials » d'Ian Hubert : un bâtiment de base, répété et varié. Son film *Dynamo Dream* est tourné dans une ville faite dans Blender.
  - https://www.blendernation.com/2019/10/11/make-cities-with-blender-lazy-tutorials/
  - https://www.core77.com/posts/100294/3D-Modeling-Lazy-Tutorials-For-Lazy-People-By-Lazy-People
- La façade d'intérieur (« interior mapping ») d'Ian Hubert : des pièces visibles derrière les fenêtres, sans les modéliser. C'est utile pour toutes les fenêtres de la ville : https://www.behance.net/gallery/128382489/3D-Alley-scene-video-and-assets
- 80.lv, des articles de fabrication de scènes de ruelles et de ville :
  - https://80.lv/articles/building-a-cyberpunk-style-scene-in-blender-maya
  - https://80.lv/articles/creating-realistic-cities-in-blender/

## Les mots-clés (Pinterest, ArtStation)

- **La ruelle :** alleyway clay render, japanese alley blender, tokyo backstreet 3d, kowloon diorama, cables alley environment
- **L'îlot :** isometric city block, dense city block concept, rooftop water tank, cutaway diorama city
- **Le métro :** subway entrance concept art, metro platform environment, station ticket gates 3d
- **Le bar :** izakaya environment, standing bar alley 3d, yokocho
- **Le magasin :** konbini 3d, corner store environment, shopfront kitbash
- **Le labo :** ceiling robot arm concept, gantry crane concept, sci-fi workshop environment, assembly bay
- **La ventilation :** ventilation duct interior, air duct crawl, rooftop hvac units
- **Les animations :** flying posters animation, paper flying blender cloth, scroll storytelling 3d

**Où chercher :** ArtStation (catégories Environment et Hard Surface), Pinterest, 80.lv, Polycount, Behance, Sketchfab (pour l'inspiration seulement), Awwwards, Codrops.
