# Où chercher pour la nouvelle DA (04/12/2026)

Les images de cette recherche sont dans les dossiers 1 à 8, avec leur source dans `sources.json`. La planche (`planche.png`) les montre toutes, avec mon avis et les questions. On la refait avec `python3 da/outils/page_da.py` (il faut Node et Playwright pour l’export, comme pour les planches du labo).

## Des sites à ouvrir
- La référence Looksrare (cartes NFT) : https://dribbble.com/shots/23641913-Looksrare-NFT-cards
- Symboticware, de la 3D qui suit le scroll, sur un sujet industriel : https://www.awwwards.com/sites/symboticware
- Carbo, un site industriel avec de la 3D et du mouvement : https://www.awwwards.com/sites/carbo
- Q Industrial, de la 3D au scroll : https://www.awwwards.com/inspiration/home-3d-motion-q-industrial
- L'étude de cas d'un site de robotique (Lenis, Lottie) : https://www.awwwards.com/case-study-robot-visionary-mavericks-in-motion.html
- Un hero de robot qui suit la souris, fait dans Spline : https://contra.com/p/qRNclLX2-the-cursor-tracking-cute-robot

## Les galeries
- Awwwards : filtres « 3D », « Industrial », « White », et la catégorie Portfolio.
- Godly, Siteinspire, Land-book, Cosmos, Savee, Are.na : chercher par format plutôt que par métier.
- Dribbble et Behance : « robotic arm website », « industrial web design », « exploded view UI ».

## Les mots-clés
- Bras : white robotic arm render, cobot studio render, robotic arm isolated, robot arm product shot.
- Usine : white factory interior, clean room, futuristic production line white, automated factory render.
- Sites : robotics website design, industrial website minimal, 3D hero white background.
- Graphisme : technical label design, spec sheet design, industrial typography, monospace web design, blueprint UI.
- Vues éclatées : exploded view render, exploded assembly, product teardown, knolling.
- Projets : bento grid portfolio, project index website, case study layout, card hover tilt.

## La technique du bras qui suit la souris
- La leçon « inverse kinematics » de Three.js From Zero : un bras qui suit le curseur. https://masterallarts.pages.dev/learn/threejs-from-zero/s3-04-inverse-kinematics/
- THREE.IK, un solveur FABRIK pour three.js : https://github.com/jsantell/THREE.IK
- Le CCDIKSolver de three.js (dans les exemples, `addons/animation/CCDIKSolver.js`).
- Pour un bras à trois ou quatre articulations, le calcul à la main suffit : la base tourne vers la souris, l'épaule et le coude se règlent comme un triangle, le poignet vise la cible.
