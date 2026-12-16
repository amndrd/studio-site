# Scène 5 : le quai du métro (référence 16)

Demandé le 09/12 : « cette image-là de référence est bien ce que j'imagine comme hall. L'ambiance est super. On change du chaleureux à une ambiance un peu plus mystérieuse. Analyse le rendu, et à partir de ça, recrée-le en modèle. »

Le quai prolonge la descente D. Son mur de gauche continue celui de l'escalier, et le mur de droite s'arrête au pied des marches : le quai s'ouvre sur la voie. Le train arrive du fond, par la droite, vers nous.

## La caméra, retrouvée dans l'image

La référence mesure 736 × 414 px (16:9). C'est une capture de jeu : la caméra a un grand angle et elle est placée bas.

- **Le point de fuite du quai :** x ≈ 660 px, y ≈ 218 px. Il est au croisement des rails, du bord du quai, des tubes de la poutre et du pied du mur. L'horizon passe 11 px sous le milieu de l'image (décentrement vertical de +0,015).
- **La focale :** un champ horizontal de 90°, soit 18 mm sur 36 mm (f = 368 px). On la retrouve au distributeur (1,83 × 1,0 m), dont la largeur vue de biais n'est juste qu'à ce champ.
- **L'orientation :** le quai fuit à 38,4° à droite de l'axe de la caméra. La caméra regarde donc en biais, vers le mur.
- **La hauteur :** 1,0 m au-dessus du quai. Le pied du distributeur est 40 px sous l'horizon, à 40 px par mètre.
- **La place :** la caméra n'est pas sur le quai. Elle flotte **au-dessus de l'axe de la voie**, 2,1 m au-dessus des rails, à la place d'un conducteur. Les deux rails passent à 0,8 m de chaque côté de cet axe, au bas de l'image.

Le calage est vérifié par la superposition (`captures/1-volumes-superposition.png`) : les piliers, le bord du quai, la poutre et ses tubes, la lampe du caisson, le panneau suspendu, l'horloge et le mur du fond tombent sur ceux de la référence.

## Les distances (le long du quai, depuis la caméra)

| | Distance |
|---|---|
| Le panneau « sol glissant » | 2,8 m |
| Les deux téléphones | 1,9 et 2,7 m |
| Le distributeur | 4,6 m |
| Le panneau d'affichage | 6,5 m |
| Le premier pilier | 7,0 m |
| Le nom de la station, suspendu | 7,5 m |
| Le premier banc | 8,3 m |
| Le tableau des départs | 10 m |
| Le graffiti | 10,3 m |
| Le second banc, le second pilier | 12,7 et 13,8 m |
| L'horloge | 13,2 m |
| Le mur du fond, sa grille, le panneau vert | 17 m |

## Les dimensions

| Élément | Taille |
|---|---|
| Le quai, du mur au bord | 6,9 m (la descente : 6,21 m entre ses murs) |
| La bande du bord | 0,35 m, claire et chaude, la seule couleur chaude de l'image |
| Le bord, au-dessus des rails | 1,10 m |
| Du bord à l'axe de la voie | 1,85 m (mesuré : 2,1 m) |
| La file de piliers | à 2,4 m du bord, tous les 6,8 m ; de l'acier enrobé de 36 cm, numérotés |
| La poutre sur les piliers | le dessous à 3,0 m, avec une ligne de réglettes à deux tubes |
| Les caissons du plafond | entre le mur et la poutre, des poutres en travers à 3,45 m, le plafond à 4,47 m ; une lampe suspendue dans chacun |
| Le mur | carrelé de carreaux carrés jusqu'à 2,75 m, puis une corniche et deux gaines |
| Au-dessus de la voie | le noir |
| Le quai entier | 33,4 m depuis le 12/12 : le double des 16,7 m que montre la vue de la référence (80 m avant, pour une rame de quatre voitures de 73 m ; une rame de deux voitures de 16 m y tient) |

## La lumière

C'est l'inverse de la scène 1 : il n'y a ni ciel ni soleil, seulement les tubes fluorescents, d'un blanc froid.

- **Ce qui est clair :** le mur carrelé et le sol au pied du mur. Le carrelage blanc renvoie la lumière, avec un léger halo.
- **Ce qui est noir :** la voie, le plafond au-dessus d'elle, et le tunnel. La poutre des piliers coupe la lumière.
- **Les ombres :** les piliers posent de longues ombres sur le quai.
- **La brume :** un voile léger, plus visible au fond, autour des lampes et de la grille éclairée.
- **Les couleurs :** du gris bleu et du vert d'eau. Trois touches seulement : la bande chaude du bord, le rouge du distributeur, le vert des écrans et du panneau de sortie.

Dans le rendu animé, le quai est éclairé par de vraies lampes de Blender, pour avoir leurs ombres (la propriété « reel » des objets). Le ciel et le soleil sont coupés pour ses vues. La pénombre passe du bleu nuit de la descente à un gris vert plus sombre.

## Les objets à modéliser

**La structure :**
- le quai et son dallage ;
- la bande du bord et la bande sombre d'éveil devant elle ;
- la voie : rails, traverses, rail de courant, dalle ;
- les piliers numérotés ;
- la poutre et les réglettes ;
- les caissons et leurs lampes suspendues ;
- le mur carrelé, sa corniche et ses gaines ;
- le noir au-dessus de la voie ;
- le mur du fond, sa grille et l'escalier derrière ;
- les tunnels aux deux bouts.

**Le mobilier, dans l'ordre de la référence :**
- le panneau « sol glissant » ;
- deux téléphones publics ;
- le distributeur de boissons ;
- un panneau d'affichage vide ;
- le nom de la station, suspendu ;
- deux longs bancs ;
- le tableau des départs (deux lignes) ;
- un graffiti ;
- l'horloge ;
- le panneau vert de sortie.

**Ce qui traîne :** des canettes, des papiers, une flaque.

**À inventer, et non à copier :** la référence vient d'un jeu qui se passe à New York. On garde sa composition, sa lumière, sa densité et le type d'objets, mais les objets, les textes et les enseignes sont les nôtres :
- **le nom de la station :** Hakoniwa, ligne Hotaru, avec Shiomachi et Kazemori de part et d'autre ;
- **le tableau des départs :** il donne les disponibilités (voir `ville/plan.md`) ;
- **les objets :** un distributeur et des téléphones d'une ville inventée entre Tokyo et Hong Kong, et des textes en lettres latines.

## Écart avec l'idée du quai central

La référence a un quai latéral : un mur à gauche, une seule voie à droite. Le quai central de l'idée précédente, avec une voie de chaque côté, mettrait une seconde voie à la place du mur, et avec lui les téléphones, le distributeur et les bancs. On suit la référence.

## La suite

Les éléments se font un par un, comme pour la scène 1 :
1. des références réelles ;
2. des variantes ;
3. le choix ;
4. le modèle à la vraie échelle, rendu par la caméra de la référence.

Ensuite viennent la rame (le modèle Sketchfab 22, repeint) et son arrivée.

## La rame (élément 7, depuis le 16/12)

La voiture de tête du modèle 22 (PropShop™, CC BY), reprise par `prepare_rame.py` :

| | Mesure |
|---|---|
| Une voiture | 13,67 m (18,6 m dans le modèle, moins une porte et sa travée), 3,17 m de large, le toit à 2,85 m au-dessus du quai |
| Les portes | trois par face, toutes fermées : la face côté quai du modèle en avait deux ouvertes, on a recopié l'autre en miroir |
| La rame | deux voitures, cabine à chaque bout, 0,62 m de soufflet entre elles : 27,96 m |
| À l'arrêt | le nez à 2,6 m du bout du quai côté escalier, la queue à 2,8 m du mur du fond |
| Le plancher | 4 cm au-dessus du quai (1,14 m au-dessus du rail) |
| Du flanc au bord du quai | 0,27 m |
| Sous le tunnel | 15 cm entre le toit et la voûte (3,0 m) |
| Les bogies | les nôtres : roues de 86 cm à l'écartement de la voie (1,435 m), 2,1 m entre essieux, les frotteurs du troisième rail |
| La girouette | Kazemori (le tableau des départs : « for Kazemori ») |

