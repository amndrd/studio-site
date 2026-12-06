# La ville : le plan complet

6 décembre 2026, mis à jour le soir avec tes décisions (section 11). Le site devient une ville en 3D, modélisée dans Blender. Le visiteur ne s'y promène pas librement : il passe d'un lieu à l'autre avec des boutons, des repères qu'il peut cliquer, et le scroll. Chaque lieu présente une partie du site.

La planche (`planche.png`) montre ce plan en images : le plan de la ville, la coupe, tes références et les questions.

---

## 1. Mon avis

**L'idée est bonne, et elle rassemble tout ce qu'on a fait.**
- Le coin bureau, déjà terminé, devient l'intérieur d'un bureau de la ville.
- Le labo de construction reçoit des bras accrochés au plafond, comme tes références 03 et 04.
- L'idée du 27/11 revient : « un même quartier fictif où chaque commerce est un projet ».

**La visite guidée est le bon choix.** Si le visiteur ne marche pas librement, chaque image est cadrée comme un rendu : on contrôle la lumière, la composition et le poids de ce qu'on charge. Le site marche aussi sur téléphone (un geste ou un bouton suffit), et personne ne se perd.

**Les quatre risques, et comment on les tient :**
1. **La taille du travail.** Une ville entière au niveau du bureau, c'est énorme. On construit un seul îlot dense, environ 110 × 90 m, où tous les lieux se voient depuis la vue d'ensemble. Autour, la ville n'est qu'un décor de cinéma : des façades et des volumes simples dans la brume. On ne détaille que ce que la caméra voit.
2. **Le poids sur le web.** Avec des vidéos précalculées (section 7), le poids est celui des images, pas celui de la ville : on modélise sans limite et on charge un lieu à la fois.
3. **Trouver l'info.** Le visiteur est souvent un commerçant pressé. En moins de 10 secondes, il doit trouver ce qu'on fait, les prix et le contact. Le menu donne donc chaque lieu en un clic, le bouton « Écrire » reste toujours visible, et il existe une version sans 3D.
4. **Le texte dans la 3D.** Les textes des affiches, des menus et des panneaux restent en HTML, posés et synchronisés sur les objets 3D. Ils ne sont pas peints dans les textures. Ils restent nets, traduisibles (FR, EN, NL), lisibles par Google et modifiables sans refaire de rendu.

**Le temps, honnêtement.** Le bureau seul a pris environ huit jours. La ville complète demande plusieurs mois. On avance scène par scène (section 9), et chaque scène terminée est déjà une image montrable. Le métro sert ensuite à agrandir la ville : chaque nouveau quartier sera une nouvelle station.

---

## 2. Ce que disent tes références

Les 16 images sont dans `references/` (01 à 13 : ton dossier `~/Desktop/3D` ; 14 à 16 : trouvées dans Téléchargements à la même minute).

| N° | Image | Ce qu'on en garde |
|---|---|---|
| 01 | Baghdad Street, Per Smedjeback | La vue d'ensemble en plongée : des toits pleins de vie (citernes, paraboles, échelles, bâches), des câbles qui traversent la rue, l'immeuble d'angle |
| 02 | Cyber Train Station | L'entrée du métro au niveau de la rue : portiques, panneaux, rideaux de fer, lumière chaude de côté |
| 03 | FUSE Sketchbook | Le bras sur rail au plafond, télescopique, en orange cuivre : les bras du labo |
| 04 | Holodeck, Gregor Kopka | Un bras au plafond qui tient un écran : le projet montré sur un écran tenu par le bras |
| 05 | Le labo en coupe | La plateforme ronde au centre, deux bras, les câbles au sol : le plan du labo, cadré comme une maquette coupée |
| 06 | Sci-Fi Market Alley, Sam Donez | Les vitrines ouvertes, les caisses, les panneaux rapportés : le kit des façades |
| 07 | La ruelle verticale | **La référence de la ruelle** : clims, compteurs, faisceaux de câbles, passerelle, enseigne suspendue, bouches d'égout |
| 08 | Zero Parades, Michel Donze | **La forme de l'îlot** : dense et vertical, terrasses, passerelles, une arche de tunnel avec une rame, une cour avec un arbre |
| 09 | Le garage et la voiture en fil de fer | L'atelier : mur d'outils, câbles au plafond, voyants cyan et jaunes, une machine posée sur des supports |
| 10 | Le bar dans la ruelle | **Le bar** : comptoir ouvert sur la ruelle, tabourets, lanterne, étagères de bouteilles, escalier, « 24 h » |
| 11 | Le portique et le conteneur | La logistique du labo : les projets arrivent dans des conteneurs portés par un portique |
| 12 | La ruelle aux climatiseurs | La composition en un point de fuite, les affiches au mur, les clims, les poubelles |
| 13 | La ruelle aux tuyaux | La rue industrielle près du labo : tuyaux en pont, enseigne verticale, persiennes |
| 14 | Rue en argile, Ange Pitisci | L'avenue : passerelles en hauteur, poteaux, citerne, cabine ; la densité du fond |
| 15 | Rassvet, Azamat Khairov | **Le magasin** : la supérette au coin de la rue, et une palette de couleurs si on colorise |
| 16 | Max Payne Tribute | **Le quai du métro** : carrelage, néons, tableaux des départs, distributeur, piliers |

**Ce qui revient partout :**
- **Le kit des détails fait l'âme du lieu** : climatiseurs, câbles, compteurs, tuyaux, enseignes, caisses. Les volumes des bâtiments restent simples ; c'est la couche de détails qui fait la ville.
- **L'argile n'est que l'étape sans couleur.** Le rendu voulu est en couleur : 02, 15 et 16.
- **Une lumière franche et rasante**, avec de longues ombres.
- **Trois étages de lecture** : le sol (portes, caisses), le milieu (balcons, enseignes, câbles), le haut (passerelles, toits).
- **Deux cadrages** : la ruelle de face avec un point de fuite, et la plongée en trois quarts sur l'îlot.

---

## 3. L'îlot : le plan de la ville

Un îlot inventé, dense comme Tokyo ou Hong Kong (tes références). Toutes les enseignes sont en lettres latines et appartiennent à des marques inventées : elles portent le contenu du site, il faut pouvoir les lire. Pas de faux japonais, pas de vraie marque (la supérette 15 aura sa propre enseigne).

Le plan est dessiné sur la planche. Les mesures sont en mètres, le nord est en haut :

| Zone | Où | Taille | Ce que c'est |
|---|---|---|---|
| L'avenue | au sud, d'ouest en est | 110 × 12 m (trottoirs de 2,5 m) | La rue principale. L'entrée du métro est sur le trottoir d'en face, juste devant la ruelle |
| A. Le magasin | angle sud-ouest | 26 × 28 m, 4 étages | La supérette au rez-de-chaussée, à l'angle de l'avenue et de la rue de l'Ouest ; le toit-terrasse au-dessus |
| La ruelle | entre A et B | 3 × 50 m | Du sud au nord, de l'avenue à la cour. Une passerelle à 6 m de haut, des câbles en travers |
| B. Le bar | au centre, côté ruelle | 33 × 32 m, 5 à 6 étages | Le bar s'ouvre sur la ruelle, à mi-chemin. Des bureaux au-dessus, des commerces sur l'avenue |
| C. La tour | angle sud-est | 26 × 28 m, 11 étages (~36 m) | La tour de bureaux. La ventilation est sur le toit, et le coin bureau au dernier étage |
| La cour | au bout de la ruelle | 16 × 30 m | Une petite place avec un escalier, une passerelle et un arbre. Le rideau du labo s'ouvre sur elle |
| D. Le labo | au nord-est | 42 × 32 m, 12 m de haut | L'ancien entrepôt, avec un toit en sheds et des verrières. Dedans : les portiques, les bras au plafond, la plateforme ronde |
| E. Les logements | au nord-ouest | 26 × 46 m | Balcons, linge, escaliers extérieurs : surtout du décor, vu depuis la cour |
| La tranchée | à l'est | 14 m de large | Le métro sort d'une arche de tunnel (réf. 08) : on voit passer une rame de temps en temps |
| La station | sous l'avenue, à −8 m | quai de 70 m | Le hall des portiques, l'escalier, le quai, les voies |
| Le fond | tout autour | — | Des volumes simples, une ligne d'immeubles et de la brume : la ville continue |

**La coupe (de l'avenue vers le nord) :**
- −8 m : la station, sous l'avenue ;
- 0 : la rue ;
- 6 m : la passerelle ;
- 12 à 20 m : les toits de A, B et E ;
- 36 m : le toit de la tour, avec la ventilation.

---

## 4. Les lieux et ce qu'ils présentent

Chaque lieu a une station de caméra, une entrée, une séquence au scroll et un contenu du site.

### 0. La vue d'ensemble : l'accueil
- **La caméra :** une plongée en trois quarts depuis le sud-ouest, à environ 60 m de haut (réf. 01 et 08). Tout l'îlot est visible, et chaque lieu porte son repère.
- **Le contenu :** le nom du studio, une phrase (qui on est), et trois boutons : « Visiter », « Voir les projets », « Écrire ».
- **L'animation :** au chargement, l'îlot se construit, comme la vidéo du bureau (fil de fer, argile, puis lumière). On revient à cette vue par le bouton « Plan ».

### 1. La ruelle : ce qu'on fabrique, et comment
- **L'entrée :** la caméra descend de la vue d'ensemble jusqu'à l'avenue, puis entre dans la ruelle (réf. 07 et 12).
- **Au scroll, première partie : les services.** La caméra avance dans la ruelle. Une affiche par service se décolle du mur et s'envole vers la caméra, puis devient la carte du service : sites, applications, 3D et AR, automatisation, tableaux de bord, identité.
- **Au scroll, deuxième partie : la méthode.** La caméra descend au ras du sol et avance en travelling. Des feuilles sont posées par terre : brief, maquette, développement, mise en ligne, suivi. Chacune se soulève et s'envole quand la caméra passe dessus.
- **La fin :** une dernière affiche reste vierge, « Votre projet ici », avec un bouton vers le contact.

### 2. Le bar : le studio, la carte et les avis
- **L'entrée :** au milieu de la ruelle, la caméra tourne vers le comptoir et passe sous le rideau d'entrée (réf. 10).
- **Le contenu :**
  - les ardoises du bar donnent **la carte : les offres et les prix** ;
  - les sous-verres et les tickets de caisse donnent **les avis des clients** ;
  - les bouteilles sur les étagères sont **les outils** (une étiquette par technologie) ;
  - l'enseigne lumineuse donne le titre ;
  - au mur : qui on est, la photo du studio.

### 3. Le labo de construction : les projets
- **L'entrée :** depuis la cour, le grand rideau de fer se lève, et la caméra entre et monte sous la verrière (réf. 05, 09, 13).
- **Le décor :** des portiques et des bras au plafond (réf. 03 et 04), une plateforme ronde au centre, des postes de travail tout autour.
- **Au scroll, un projet par étape :**
  1. le conteneur arrive par le portique (réf. 11) ;
  2. les bras l'ouvrent et sortent le projet ;
  3. le projet se monte en vue éclatée : interface, code, données, serveur ;
  4. un bras le présente sur un écran (réf. 04).
- **Les rubriques** (Gérer, Fidéliser, 3D et AR, Automatiser…) sont les baies le long des murs. On filtre en cliquant une baie.
- **Le détail d'un projet** est un zoom sur l'écran du bras, qui ouvre la fiche en HTML.

### 4. Le magasin : votre commerce se développe
- **L'entrée :** un vol au-dessus des toits, de la cour jusqu'à l'angle de l'avenue. La caméra se pose face à la supérette (réf. 15).
- **Au scroll, le commerce grandit, une étape par service :**
  1. Le rideau est baissé, la boutique est vide et sombre. C'est le point de départ.
  2. **En ligne :** l'enseigne s'allume, un écran montre la boutique en ligne, et des colis s'empilent.
  3. **Réservations et gestion :** une tablette au comptoir, et la file s'organise.
  4. **Automatisation :** la machine de l'arrière-boutique accélère, un compteur de production monte, et un robot de livraison part.
  5. **Fidélité :** la carte de fidélité, et les mêmes vélos qui reviennent.
  6. **3D et AR :** un QR code sur la vitrine, et le produit en 3D qui sort du téléphone.
- **La fin :** la supérette illuminée, pleine de vie, et un bouton « Et votre commerce ? ».

### 5. Le bureau, par la ventilation : les coulisses et le contact
- **L'entrée :** la caméra monte le long de la tour jusqu'au toit, et entre dans une bouche de ventilation dont le ventilateur ralentit. Elle traverse la gaine, puis sort par la grille du plafond, au-dessus du coin bureau.
- **Le décor :** le coin bureau terminé le 19/11 (l'acier noir, les deux écrans, la lampe, les papiers), placé dans la tour et ré-éclairé par sa fenêtre.
- **Le contenu :**
  - à l'écran, la vidéo de la construction du bureau (les coulisses) ;
  - comment on travaille ensemble ;
  - le formulaire de contact, qui s'ouvre sur l'écran.

### 6. Le métro : le menu, les trajets et les disponibilités
- **Le plan de la ligne est le menu du site.** Chaque station est un lieu. Le menu reste visible en bas de l'écran, comme une ligne de métro.
- **L'entrée :** sur l'avenue, la caméra descend l'escalier (réf. 02), passe les portiques et arrive sur le quai (réf. 16).
- **Le tableau des départs donne les disponibilités :** « Prochain départ : projet de février, 2 places ». Il est tenu à jour à partir d'un simple fichier.
- **Le distributeur de tickets** permet de réserver un appel.
- **Le trajet :** quand on va d'un lieu éloigné à un autre, on prend la rame. Les lumières du tunnel défilent, et le trajet cache le chargement du lieu suivant.

### 7. Le toit : la fin du site
- **L'entrée :** depuis le bureau, la caméra sort sur le toit de la tour, au crépuscule.
- **Le contenu :** les liens (mail, réseaux), les langues, les mentions et les crédits. La ville s'allume en dessous.

### Les projets dans les façades
Chacun de tes projets peut devenir une enseigne de la ville :
- le restaurant (Restaurant plan, sa carte en 3D) ;
- le casino Fauxvegas : un néon de salle de jeux ;
- une salle de sport : la Fitness app et FitChallenge ;
- une école de langues : SpeakLoop ;
- un cinéma : MyFlix ;
- un atelier de réparation : HomeService.

Au survol, l'enseigne s'allume. Au clic, on va voir le projet au labo. Le portfolio devient la ville elle-même.

---

## 5. La navigation

- **Toujours visibles :**
  - en haut à gauche, le nom, qui ramène au plan ;
  - en haut à droite, « Écrire » et la langue ;
  - en bas, la ligne de métro : les stations, et celle où l'on est.
- **Dans la 3D :**
  - un repère au-dessus de chaque lieu, avec son nom ;
  - au survol, le bâtiment s'éclaire ;
  - au clic, la caméra y va.
- **Les flèches ◀ ▶** donnent le lieu précédent ou suivant. Au clavier, ce sont les flèches et Tab.
- **Dans un lieu :**
  - le scroll fait avancer la séquence du lieu, et une barre montre où on en est ;
  - à la fin, un bouton « Station suivante » ;
  - « Plan » pour revenir à la vue d'ensemble.
- **Chaque lieu a son adresse** (`/ruelle`, `/labo`, `/bar`…). On peut partager un lien, le bouton « retour » du navigateur marche, et le référencement aussi.
- **Les déplacements :**
  - **le vol :** la caméra suit les rues comme un drone, entre 1,5 et 3 s ;
  - **l'entrée :** une animation faite dans Blender (descendre l'escalier, passer sous le rideau, la ventilation) ;
  - **le métro :** pour les grands sauts.
- **Sur téléphone :**
  - un glissement fait passer au lieu suivant ;
  - la ligne devient une barre en bas ;
  - chaque lieu a son propre cadrage en vertical.
- **L'accessibilité :**
  - une « version sans 3D » qui donne le même contenu, dans le même ordre ;
  - si le visiteur réduit les animations dans son système, des fondus remplacent les vols.

---

## 6. La direction artistique (décidée le 06/12)

**B : tout en couleur.** L'argile n'est que l'étape sans couleur. Le rendu final est texturé et colorisé, comme les références 02, 15 et 16 : ce sont les trois qui montrent le rendu voulu.

**La lumière : la fin d'après-midi.** Un soleil bas et doré qui entre de côté dans les rues (réf. 02), un ciel encore bleu (réf. 15), et de longues ombres. Les néons et les vitrines commencent à s'allumer.

**La ville :** inventée, dense comme Tokyo et Hong Kong. Les enseignes sont en lettres latines et appartiennent à des marques inventées.

**Pas de personnages.** La ville est vivante par ses détails :
- la vapeur des bouches ;
- les clims qui tournent ;
- le linge ;
- les néons ;
- une rame qui passe ;
- les oiseaux sur les câbles.

Des voitures qui roulent sont à voir plus tard.

**Le son**, coupé par défaut : une ambiance par lieu.

---

## 7. L'affichage : de la 3D en temps réel ou des vidéos précalculées ?

| | La 3D en temps réel (three.js) | Les vidéos précalculées (Cycles) |
|---|---|---|
| La qualité | Celle d'un bon jeu. La lumière peut être précalculée, mais les effets (rayons dans la poussière, reflets, lueur des néons, flou) sont imités, et le téléphone limite tout | **Celle de tes références**, sur tous les appareils : lumière réelle, reflets, volumes de lumière, profondeur de champ, autant de détails qu'on veut |
| La souris | Un vrai mouvement de caméra | Un léger relief au survol, grâce à la profondeur rendue (effet 2,5D), et de courtes boucles vivantes |
| La densité | Limitée par le téléphone du visiteur, même en ne chargeant que ce que la caméra voit | Sans limite : des milliers de câbles et d'objets ne coûtent que du temps de rendu |
| Le poids | Léger | 15 à 30 Mo par lieu, chargés à la demande |
| Changer quelque chose | Immédiat | Il faut refaire le rendu de la séquence |
| Le travail | Long : optimiser, réduire, précalculer, tout refaire pour le web | Plus court : on modélise comme le bureau, et le site lit des images |

**Charger seulement ce que la caméra voit** aide le temps réel, mais ne règle pas le vrai problème. Chaque image est calculée par la carte graphique du visiteur, souvent un téléphone : elle ne peut pas calculer la lumière de Cycles, les reflets et une ville aussi dense.

**Ma recommandation : précalculé, avec trois couches de vie.** Tes références sont des rendus en couleur, avec de la lumière, des effets et beaucoup de détails. La visite est guidée, donc la caméra ne va que là où on l'a prévu, et tout peut être rendu à l'avance. Le temps réel ne servirait qu'au mouvement libre de la caméra, et tu n'en veux pas.
1. **À l'arrêt, le lieu vit.** On montre une image fixe en haute définition, avec une courte boucle (néons, vapeur, une rame qui passe, plus tard des voitures). La souris donne un léger relief, grâce au passage de profondeur rendu par Blender.
2. **Le survol.** Des masques par objet, rendus par Blender, permettent d'éclairer un bâtiment ou une enseigne au survol. Les repères et les textes en HTML sont posés aux positions 3D exportées de Blender.
3. **Le mouvement.** Les vols, les entrées et les séquences au scroll (les affiches, les feuilles, le magasin) sont des suites d'images que le scroll fait avancer ou reculer, comme Apple. On charge le lieu en cours et ses voisins.

**Comment ça marche, en pratique :**
- **Une seule image carrée** est recadrée en 16:9 pour l'ordinateur et en 9:16 pour le téléphone, comme pour la vidéo du bureau.
- **La navigation suit la ligne :** chaque lieu a un trajet vers ses deux voisins, lu dans un sens ou dans l'autre. Les grands sauts passent par la rame (un trajet commun, puis une arrivée par station). Le nombre de vidéos reste ainsi raisonnable.
- **Le moteur :** Cycles pour les images fixes. Pour les longues séquences, on compare d'abord Cycles et EEVEE sur un même plan : EEVEE est bien plus rapide et peut suffire en mouvement.
- **Plus tard, si un moment doit réagir librement**, on ajoute quelques objets en temps réel par-dessus la vidéo, avec la même caméra (comme en effets spéciaux).

---

## 8. Les règles de modélisation

Avec le précalculé, on modélise comme le bureau, sans les contraintes du web.
1. **Vraie échelle, en mètres.** Un étage fait 3,2 m.
2. **La caméra calée sur la référence.** Pour reproduire une scène d'après une image, on retrouve la focale, la hauteur et l'angle de la photo grâce à ses points de fuite (la méthode de fSpy). L'image est posée en fond de caméra pour placer chaque volume.
3. **Un kit commun** (clims, compteurs, câbles, rideaux de fer, enseignes, caisses, poteaux) : on le fabrique une fois et on le réutilise dans toutes les scènes, avec des variantes.
4. **Les détails sont modélisés**, avec de vraies matières (textures Poly Haven CC0 ou faites par nous).
5. **Rien ne se croise, rien ne flotte.**
6. **Les scripts restent la source.** Chaque scène a son script et son `.blend` généré. La ville les assemble ensuite.
7. **Les caméras et les repères** sont des objets vides nommés (`cam_ruelle_debut`, `repere_bar`). Leurs positions sont exportées pour les textes en HTML.
8. **Les passes de rendu** pour le site : l'image, la profondeur (pour le relief au survol) et les masques par objet (pour le survol).
9. **Pas de vraie marque, pas de copie.** Une scène « presque à l'identique » reprend la composition, la lumière, la densité et le type d'objets de la référence. Les objets, les enseignes et les détails restent les nôtres. Tes références sont des œuvres d'autres artistes, et deux sont tirées d'œuvres connues : le quai 16 vient d'un jeu, et le bras 04 est un design de NVIDIA. Le site est public et commercial.

---

## 9. La méthode : scène par scène, puis l'assemblage

Tu as choisi de modéliser élément par élément, puis d'assembler. Chaque scène reproduit une image de référence, puis les scènes sont reliées en une ville. Avec le précalculé, c'est la bonne façon de faire : comme au cinéma, chaque lieu peut être son propre décor. Ce sont les trajets et la vue d'ensemble qui les relient. Le plan de l'îlot (section 3) sert de guide pour l'assemblage, pas de contrainte.

**Pour chaque scène :**
1. Analyser la référence : la focale, la hauteur de caméra, les dimensions, la liste des objets.
2. Caler la caméra sur l'image, et poser les volumes en gris jusqu'à ce qu'ils se superposent à la référence.
3. Modéliser les objets : on prend ceux du kit, et on fabrique ceux qui manquent, en variantes quand il y a un choix.
4. Les matières et les couleurs.
5. La lumière de fin d'après-midi.
6. Un rendu à côté de la référence, comparé.
7. Ton choix, puis le commit.

**Les scènes, et les images à reproduire :**

| | Scène | Références |
|---|---|---|
| 1 | L'entrée du métro | 02 (et 14 pour la rue autour) |
| 2 | La supérette au coin | 15 |
| 3 | La ruelle | 07 et 12 (et 06, 13) |
| 4 | Le bar dans la ruelle | 10 |
| 5 | Le quai du métro | 16 |
| 6 | Le labo | 05, 09, 03, 04, 11 |
| 7 | La vue d'ensemble et les toits | 01, 08 |
| 8 | La tour, la ventilation et le bureau | le coin bureau du 19/11 |
| 9 | L'assemblage | les trajets, la vue d'ensemble, l'îlot |
| 10 | Les animations | affiches, feuilles, magasin, rame, bras, ventilation, la vie |
| 11 | L'adaptation au site | les séquences, les recadrages, les passes, le chargement |
| 12 | La 2D | la typo, le menu en ligne de métro, les repères, le téléphone |

**On commence par l'entrée du métro (réf. 02), décidé le 06/12.** Ensuite, une ruelle part de l'entrée du métro. Le bar se trouve dans une petite ruelle à l'intérieur de celle-ci, et la supérette est là aussi.
- C'est une seule vue, de face, facile à caler.
- C'est déjà ta lumière : la fin d'après-midi, dorée, de côté.
- Elle contient une bonne partie du kit : clims, compteurs, rideaux de fer, panneaux, portiques, cônes, barrières, poteaux, câbles.

Elle fixe donc la couleur, la lumière et le niveau de détail de toute la ville. La supérette (15) suit, avec la même lumière.

---

## 10. Pour te montrer l'avancement sur ton téléphone

- **Par défaut, des captures du viewport.** Ce sont les vues de Blender en aperçu des matières (EEVEE), prises en quelques secondes, sans vrai rendu. Je te les envoie directement sur ton téléphone pendant le travail.
- **Le vrai rendu (Cycles)** seulement pour valider une étape, et toujours à côté de la référence.
- **Pas de vue 3D à tourner** : tu préfères les images (décidé le 06/12).

**Sur le téléphone du visiteur**, le site montre les images recadrées en 9:16. Si ce recadrage ne te plaît pas, on pourra faire plus tard un site plus adapté au téléphone.

---

## 11. Décidé le 06/12

1. La direction : **B, tout en couleur.**
2. **Une ville inventée**, dense comme Tokyo et Hong Kong, avec des enseignes en lettres latines.
3. L'heure : **la fin d'après-midi.**
4. **Je modélise par scripts**, et je te montre les résultats en captures.
5. **Pas de personnages.** Des voitures plus tard, et une ville vivante par ses détails.
6. **Pas de version 1** : on avance scène par scène, puis on assemble.
7. **Le site blanc du 04/12 est oublié.**
8. **Les images 14 à 16 sont gardées.** Avec la 02, ce sont elles qui montrent le rendu voulu.

**Décidé ensuite, le même soir :**
9. **L'affichage : les vidéos précalculées.**
10. **La première scène : l'entrée du métro** (réf. 02).
11. **Ensuite, un prototype de ruelle qui part de l'entrée du métro.** Le bar s'y trouve dans une petite ruelle, à l'intérieur de la ruelle. La supérette est là aussi. Les scènes 1 à 4 deviennent donc un seul enchaînement : métro, ruelle, bar, supérette.
12. **D'autres scènes arriveront.** Tu ajouteras au fur et à mesure tous les designs qui te plaisent, et chacun devient une scène.
13. **Sur le téléphone**, des images recadrées. Un site plus adapté viendra si le recadrage ne plaît pas.

## 12. Demain matin

La première scène, l'entrée du métro, d'après la référence 02 :
1. caler la caméra sur l'image ;
2. poser les volumes en gris jusqu'à ce qu'ils se superposent à la référence ;
3. faire la liste des objets à modéliser ;
4. t'envoyer les premières captures, côte à côte avec la référence.
