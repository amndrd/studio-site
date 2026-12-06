# La ville : le plan complet

6 décembre 2026. Le site devient une ville en 3D, modélisée dans Blender. Le visiteur ne s'y promène pas librement : il passe d'un lieu à l'autre avec des boutons, des repères qu'il peut cliquer, et le scroll. Chaque lieu présente une partie du site.

La planche (`planche.png`) montre ce plan en images : le plan de la ville, la coupe, tes références et les questions.

---

## 1. Mon avis

**L'idée est bonne, et elle rassemble tout ce qu'on a fait.**
- Le coin bureau, déjà terminé, devient l'intérieur d'un bureau de la ville.
- Le bras robotique du 04/12 passe au plafond du labo de construction. Tes références 03 et 04 sont justement des bras accrochés au plafond.
- L'idée du 27/11 revient : « un même quartier fictif où chaque commerce est un projet ».
- Le fond blanc du 04/12 survit dans l'argile blanche de tes références (12 sur 16 sont des rendus en argile).

**La visite guidée est le bon choix.** Si le visiteur ne marche pas librement, chaque image est cadrée comme un rendu : on contrôle la lumière, la composition et le poids de ce qu'on charge. Le site marche aussi sur téléphone (un geste ou un bouton suffit), et personne ne se perd.

**Les quatre risques, et comment on les tient :**
1. **La taille du travail.** Une ville entière au niveau du bureau, c'est énorme. On construit un seul îlot dense, environ 110 × 90 m, où tous les lieux se voient depuis la vue d'ensemble. Autour, la ville n'est qu'un décor de cinéma : des façades et des volumes simples dans la brume. On ne détaille que ce que la caméra voit.
2. **Le poids sur le web.** On modélise dès demain avec des règles « prêtes pour le web » (section 8). Sinon, il faudra tout refaire au moment de l'adapter au site.
3. **Trouver l'info.** Le visiteur est souvent un commerçant pressé. En moins de 10 secondes, il doit trouver ce qu'on fait, les prix et le contact. Le menu donne donc chaque lieu en un clic, le bouton « Écrire » reste toujours visible, et il existe une version sans 3D.
4. **Le texte dans la 3D.** Les textes des affiches, des menus et des panneaux restent en HTML, posés et synchronisés sur les objets 3D. Ils ne sont pas peints dans les textures. Ils restent nets, traduisibles (FR, EN, NL), lisibles par Google et modifiables sans refaire de rendu.

**Le temps, honnêtement.** Le bureau seul a pris environ huit jours. La ville complète demande plusieurs mois. Je propose donc une **version 1** plus courte (section 10), qu'on met en ligne avant d'ajouter le reste. Le métro sert ensuite à agrandir la ville : chaque nouveau quartier sera une nouvelle station.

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
- **L'argile.** Tu regardes la forme et la lumière plus que la couleur.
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

## 6. La direction artistique (à choisir)

| | A. L'argile | B. La couleur | C. De l'argile à la couleur |
|---|---|---|---|
| L'idée | Toute la ville en argile blanche, comme tes références. Seules les lumières, les écrans et une couleur de signal sont en couleur | Tout est texturé et colorisé (réf. 02, 15, 16) | La vue d'ensemble est une maquette en argile. Chaque lieu prend ses matières, ses couleurs et sa lumière quand on y entre |
| Pour | La plus élégante et la plus légère pour le web. Elle colle au fond blanc du 04/12 | La plus riche et la plus vivante | Elle raconte « on fabrique ». Elle reprend la vidéo du bureau (fil de fer, argile, couleur, texture). Le magasin qui se développe passe littéralement du gris à la couleur |
| Contre | Elle peut paraître froide | La plus lourde à faire et à charger, et la plus loin de tes références | Le passage d'un style à l'autre doit être très soigné |

**Ma recommandation : C.** On modélise tout de toute façon (l'argile est l'étape naturelle). Puis chaque lieu reçoit sa version complète. Le web charge d'abord l'argile, qui est légère, puis la couleur de chaque lieu à la demande.

**La lumière :**
- **le jour :** fin d'après-midi, soleil rasant et longues ombres (réf. 01, 02, 07) ;
- **la nuit (le mode sombre) :** les fenêtres et les néons s'allument.

C'est une idée : le bouton du mode sombre fait tomber la nuit sur la ville.

**Pas de personnages** (ta règle du bureau : « pas de personnage »). La vie passe par :
- la vapeur des bouches ;
- les ventilateurs des clims qui tournent ;
- le linge qui bouge ;
- les néons qui grésillent ;
- une rame qui passe ;
- un robot de livraison ;
- des oiseaux sur les câbles.

**Le son**, coupé par défaut : une ambiance par lieu (le grondement du métro, le bar, les servomoteurs du labo).

---

## 7. La technique du site (pour la phase d'adaptation)

- **three.js**, avec le HTML d'abord. Tout le contenu est en HTML, et la 3D est une toile fixe derrière lui. GSAP ScrollTrigger relie le scroll aux séquences. Les trajets de la caméra sont faits dans Blender et relus dans three.js (courbes ou animations exportées en glTF).
- **Lumière précalculée :** Blender (Cycles) calcule la lumière et les ombres une fois, et les enregistre dans des textures. Le navigateur affiche alors une image proche du rendu Cycles, sans calcul. Avec l'argile, c'est presque gratuit.
- **Les fichiers :**
  - export en glTF, compressé avec gltf-transform (Meshopt pour la géométrie, KTX2 pour les textures) ;
  - les objets répétés (clims, caisses, câbles) sont instanciés ;
  - un fichier par lieu, chargé à la demande.
- **Le budget :**
  - la vue d'ensemble pèse moins de 8 Mo ;
  - chaque lieu pèse 5 à 10 Mo, chargés quand on s'en approche ;
  - moins de 200 appels de dessin par vue ;
  - 60 i/s sur ordinateur, 30 sur téléphone.
- **Les animations complexes :**
  - les affiches et les feuilles sont simulées en tissu dans Blender, puis rejouées dans le site (textures d'animation de sommets, comme le papier froissé de Codrops) ;
  - les petits plis sont faits en shader.
- **Des séquences précalculées** (vidéos) seulement là où le temps réel ne suffit pas : le trajet en métro, et peut-être l'intro.
- **Les appareils faibles** reçoivent des images et des vidéos rendues, et la version sans 3D.

---

## 8. Les règles de modélisation (dès demain)

1. **Vraie échelle, en mètres.** Un étage fait 3,2 m. Les modules de façade suivent une grille de 0,5 m.
2. **Un kit modulaire** (murs, fenêtres, rideaux de fer, portes, clims, tuyaux, câbles, enseignes, caisses, distributeurs, lampadaires, poteaux) :
   - on le fabrique une fois ;
   - on le place partout en copies liées.
3. **Des chanfreins modélisés**, avec des normales pondérées. Pas de subdivision partout, et pas de booléens laissés actifs.
4. **Une collection par lieu** (`ruelle`, `bar`, `labo`…), plus `kit`, `fond`, `cameras` et `reperes`.
5. **Deux cartes UV :**
   - la première pour les matières ;
   - la seconde pour la lumière précalculée, sans chevauchement.
6. **Des matières simples** (Principled BSDF, couleurs ou textures en image). Pas d'arbre de nœuds procédural qu'on ne saurait pas exporter, ou alors on le précalcule.
7. **Des noms clairs** (`ruelle_affiche_03`, `cam_bar_entree`, `repere_labo`). Les repères et les caméras sont des objets vides, que le site relira.
8. **Rien ne se croise, rien ne flotte** (la règle du bureau), et la vérification des collisions reste.
9. **On ne détaille que ce que la caméra voit.** On vérifie chaque station avant de détailler, comme un décor de cinéma.
10. **Les scripts restent la source**, comme pour le bureau. Si tu modélises toi-même un objet à la main, on le range comme modèle dans `ville/blender/modeles/`, et les scripts l'assemblent (à décider, voir les questions).

---

## 9. Les étapes

Chaque étape suit la méthode du bureau :
- la recherche ;
- des variantes rendues ;
- ton choix ;
- un commit.

| Étape | Ce qu'on fait | Ce que tu valides |
|---|---|---|
| **1. Le plan masse en volumes** (demain matin) | Tout l'îlot en volumes gris, à la vraie échelle : rues, niveaux, la station sous l'avenue, les toits. Les stations de caméra et les trajets sont posés. Un rendu en argile par station, et une vue du dessus | Les volumes, les cadrages et les distances. Rien n'est détaillé : on peut tout déplacer |
| 2. Le kit | Les éléments répétés, en variantes : clims, câbles, fenêtres, rideaux, enseignes, caisses | Un style par élément |
| 3. La ruelle | Le premier lieu complet. Il fixe le niveau de détail de toute la ville | Le niveau de détail |
| 4. L'avenue et l'entrée du métro | | |
| 5. Le magasin | Avec ses six états, du rideau baissé au commerce illuminé | |
| 6. Le bar | | |
| 7. Le labo | Les portiques, les bras, la plateforme, le conteneur | |
| 8. La tour, la ventilation et le bureau | Le coin bureau placé et ré-éclairé | |
| 9. La station et la rame | | |
| 10. Les toits et le fond | | |
| 11. Matières, couleurs, lumière | Le jour, la nuit, la direction A, B ou C | Le rendu final |
| 12. Les animations | Affiches, feuilles, métro, magasin, bras, ventilation, la vie | |
| 13. Le film de la visite | Toute la visite, rendue dans Blender. Il sert de storyboard, puis de version de secours pour le site | La visite entière |
| 14. L'adaptation au web | Optimiser, précalculer la lumière, exporter, la scène three.js, la caméra, la navigation, le chargement | Les performances |
| 15. La 2D | La typographie, les cartes, le menu en ligne de métro, les repères. Le raccord entre la 2D et la 3D. Le téléphone | Le site complet |
| 16. Tests et mise en ligne | Performances, accessibilité, référencement, langues | |

---

## 10. La version 1

Une première version qu'on peut mettre en ligne plus tôt :
- la vue d'ensemble ;
- la ruelle ;
- le labo ;
- le magasin ;
- le bureau.

Le métro y sert seulement de menu. Le bar, la station, la rame et le toit viennent ensuite, ainsi que d'autres quartiers par le métro.

---

## 11. Les questions

1. **La direction artistique :** A l'argile, B la couleur, ou C de l'argile à la couleur ? Je recommande C.
2. **L'inspiration :** une ville inventée, dense comme Tokyo et Hong Kong, avec des enseignes en lettres latines (ma recommandation) ? Ou une ville clairement japonaise, ou européenne (un clin d'œil à Bruxelles) ?
3. **L'heure :** fin d'après-midi, crépuscule, ou le jour et la nuit selon le mode clair et sombre ?
4. **Qui modélise ?** Moi par scripts comme le bureau, toi à la main dans Blender, ou les deux ? Si c'est les deux, tes objets sont enregistrés comme modèles, et mes scripts assemblent la ville.
5. **Des personnages, ou aucun ?** Je recommande aucun, et une ville vivante par les détails.
6. **La version 1 :** ces cinq lieux te vont ? Faut-il ajouter ou retirer un lieu (des bureaux, d'autres commerces) ?
7. **Le site blanc du 04/12 :** je considère que la ville le remplace. Le bras passe au labo, le blanc reste dans l'argile. C'est bien ça ?

## 12. Demain matin

L'étape 1 peut démarrer quelles que soient les réponses aux questions 1, 2, 3 et 5, puisqu'on reste en volumes gris :
1. l'îlot en volumes, à la vraie échelle, d'après le plan de la planche ;
2. les 8 stations de caméra et leurs trajets ;
3. un rendu en argile par station, plus la vue du dessus et la coupe ;
4. une page de travail, qu'on regarde ensemble.

Ensuite, on déplace les volumes jusqu'à ce que chaque cadrage soit juste.
