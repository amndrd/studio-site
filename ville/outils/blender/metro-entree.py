# La ville, scène 1 : l'entrée du métro, d'après la référence 02. Étape 1 : la caméra calée sur l'image, les volumes en gris.
# Repère : x vers la droite, y en profondeur (la façade est à y = 12 m), z vers le haut ; la route à z = 0, le trottoir à z = 0,15.
# Mesures tirées de la référence (736 × 345) : horizon à y≈174 px, point de fuite à x≈354 px ; caméra à 1,0 m au-dessus du trottoir,
# focale 30 mm (capteur 36 mm), trottoir de 5 m, façade à 12 m de la caméra. Voir ville/scenes/1-entree-du-metro/mesures.md.
# usage : Blender -b --factory-startup -P metro-entree.py -- out=<dossier> [vues=camera,dessus,biais] [res=1472] [samples=32] [couches=oui]
#         [trottoir=A|B|C : le kit du trottoir ; vues trottoir,trottoir_entree pour le voir de près]
#         [route=A|B|C : le kit de la route ; vues route,route_bordure]
#         [murs=A|B|C : la peau des façades ; vues murs,murs_haut,murs_entree]
#         [descente=D|A|B|C|gris : la descente derrière les portiques, D retenue le 09/12 ; vues descente,descente_bas]
#         [quai=gris|A|B|C : le quai du métro au pied de la descente D (scène 5) ; vues quai_reference,quai_arrivee ;
#          A|B|C : le mur carrelé et le sol (élément 1), vues quai_mur,quai_bord pour les voir de près ;
#          plafond=A|B|C : les piliers et le plafond (élément 2), vues quai_pilier,quai_plafond ; plaque=A|B|C : leurs numéros ;
#          retenus le 09/12 : quai=A, plafond=A (par défaut, sauf quai=gris), plaque=C (par défaut) ;
#          voie=A|B|C : la voie (élément 3), vues quai_voie,quai_tunnel ; retenue le 11/12 : voie=A (par défaut, sauf quai=gris) ;
#          mobilier=A|B|C : le mobilier (élément 4), vues quai_telephones,quai_bancs,quai_tableau ; retenu le 11/12 : mobilier=A
#          (par défaut, sauf quai=gris) ; sketchfab=non : sans les quatre modèles de Sketchfab du mobilier A (téléphones,
#          distributeur, panneau « sol glissant », bancs) ;
#          fond=A|B|C : le mur du fond, sa grille, l'escalier derrière (élément 5), vues quai_fond,quai_grille,quai_incendie ; retenu le
#          12/12 : fond=B (par défaut, sauf quai=gris) ; lumiere=A|B|C : la brume et la lumière (élément 6), sur toutes les vues
#          du quai, A retenue le 12/12 (par défaut, sauf quai=gris) ; rame=A|B|C : la rame de deux voitures (élément 7, à l'arrêt),
#          vues quai_rame (de trois quarts avant), quai_rame_entree (elle sort du tunnel du fond, les phares dans la brume),
#          quai_rame_dedans (dans la voiture de tête, vers la cabine), quai_rame_portes (face à la porte du milieu) ;
#          interieur=A…F : l'intérieur de la rame d'après l'image de l'utilisateur (16/12 ; quai_rame.py), A retenu le 17/12 et par
#          défaut (les murs sable chaud) ; interieur=livree : celui de la livrée]
#         [rue=oui|sacs,poubelles,chaise,velos,camera : les objets Sketchfab de la rue ; vues rue_gauche,rue_droite]
import bpy, math, sys, os
from mathutils import Vector

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/metro'); VUES = ARGS.get('vues', 'camera,dessus,biais').split(',')
RES = int(ARGS.get('res', 1472)); SAMPLES = int(ARGS.get('samples', 32))
SAVE = ARGS.get('save')

FACADE, TROTTOIR, BORDURE = 12.0, 0.15, 6.97     # y de la façade, hauteur du trottoir, y de la bordure
OEIL = TROTTOIR + 1.0                              # la caméra, 1 m au-dessus du trottoir

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
COLS = {}
def col(nom):
    if nom not in COLS:
        c = bpy.data.collections.new(nom); sc.collection.children.link(c); COLS[nom] = c
    return COLS[nom]

MATS = {}
def mat(nom, rgb, emit=0.0, rough=0.8):
    if nom in MATS: return MATS[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*rgb, 1); b.inputs['Emission Strength'].default_value = emit
    MATS[nom] = m; return m

GRIS = mat('argile', (0.62, 0.62, 0.62))
GRIS_C = mat('argile_claire', (0.72, 0.72, 0.72))
GRIS_F = mat('argile_foncee', (0.30, 0.30, 0.31))
SOL = mat('sol', (0.50, 0.50, 0.50), rough=0.5)
ROUTE = mat('route', (0.22, 0.22, 0.23), rough=0.9)
BLANC = mat('marquage', (0.85, 0.85, 0.85))
NEON = mat('neon', (1.0, 1.0, 1.0), emit=6.0)
PANNEAU = mat('panneau', (0.85, 0.85, 0.82), emit=1.2)     # les panneaux lumineux restent gris clair, juste repérables

def boite(nom, x0, x1, y0, y1, z0, z1, m=GRIS, c='volumes'):
    bpy.ops.mesh.primitive_cube_add(size=1, location=((x0+x1)/2, (y0+y1)/2, (z0+z1)/2))
    o = bpy.context.object; o.name = nom; o.dimensions = (x1-x0, y1-y0, z1-z0)
    bpy.ops.object.transform_apply(scale=True)
    o.data.materials.append(m)
    for cc in o.users_collection: cc.objects.unlink(o)
    col(c).objects.link(o); return o

def cylindre(nom, x, y, z0, z1, r, m=GRIS, c='volumes', r2=None):
    if r2 is None:
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=r, depth=z1-z0, location=(x, y, (z0+z1)/2))
    else:
        bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r, radius2=r2, depth=z1-z0, location=(x, y, (z0+z1)/2))
    o = bpy.context.object; o.name = nom; o.data.materials.append(m)
    for cc in o.users_collection: cc.objects.unlink(o)
    col(c).objects.link(o); return o

# ── le sol ──
boite('route', -40, 40, -20, BORDURE, -0.2, 0, ROUTE, 'sol')
boite('trottoir', -40, 40, BORDURE + 0.18, 16, -0.2, TROTTOIR, SOL, 'sol')       # s'arrête où l'escalier descend
boite('bordure', -40, 40, BORDURE, BORDURE + 0.18, -0.2, TROTTOIR, GRIS_C, 'sol')
# le trottoir (ville/outils/blender/trottoir.py) : A comme la référence (granit 60 × 60, bordure de granit, avaloirs), B le trottoir
# de Tokyo (pavés, bandes podotactiles jaunes, plaques), C le vieux trottoir (dalles de béton 30 × 30, reprises) ; gris : le bloc
TROTTOIR_V = ARGS.get('trottoir', 'A')                          # A retenu le 09/12, sans bande podotactile
if TROTTOIR_V != 'gris':
    for n in ('trottoir', 'bordure'): bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
    boite('trottoir_lit', -16.0, 18.0, BORDURE + 0.18, 16, -0.2, TROTTOIR - 0.03, GRIS_F, 'sol')   # sous les dalles
    for nom, x0, x1 in (('trottoir_bout_g', -40, -16), ('trottoir_bout_d', 18, 40)):                   # au-delà du kit, le bloc
        boite(nom, x0, x1, BORDURE, 16, -0.2, TROTTOIR, SOL, 'sol')
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import trottoir
    trottoir.trottoir(TROTTOIR_V, col('trottoir'), bordure=BORDURE, z=TROTTOIR, facade=FACADE)
for i in range(-8, 8):                                       # la ligne discontinue au milieu de la route
    boite(f'tiret_{i+8:02d}', i * 6.0, i * 6.0 + 3.0, 4.66, 4.80, 0, 0.005, BLANC, 'sol')
# la route (ville/outils/blender/route.py) : A comme la référence (l'enrobé fin bleuté, les tirets courts), B la rue de Tokyo
# (l'enrobé drainant, le caniveau en L, les marques cyclables), C la rue rapiécée ; gris : le bloc et les anciens tirets
ROUTE_V = ARGS.get('route', 'A')                                # A retenu le 09/12
if ROUTE_V != 'gris':
    bpy.data.objects.remove(bpy.data.objects['route'], do_unlink=True)
    for o in [o for o in bpy.data.objects if o.name.startswith('tiret_')]: bpy.data.objects.remove(o, do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import route, trottoir
    trous = [(lo - 0.03, hi + 0.03, BORDURE - 0.39, BORDURE) for lo, hi in trottoir.AVALOIRS] if TROTTOIR_V == 'A' else []
    route.route(ROUTE_V, col('route'), bordure=BORDURE, trous=trous)

# ── l'immeuble de gauche ──
boite('gauche_immeuble', -16, -2.92, FACADE, 22, TROTTOIR, 14)
boite('gauche_rideau', -9.0, -6.34, FACADE - 0.06, FACADE, TROTTOIR, 2.89, GRIS_F)
boite('gauche_rideau_coffre', -9.1, -6.24, FACADE - 0.35, FACADE, 2.89, 3.25)
boite('gauche_distributeur', -5.06, -4.19, 9.73, 10.43, TROTTOIR, 2.05, GRIS_C, 'mobilier')
boite('gauche_distributeur_ecran', -4.9, -4.35, 9.71, 9.73, 1.2, 1.5, PANNEAU, 'mobilier')
for i, x in enumerate((-5.36, -4.87, -4.38)):                # la barrière devant le distributeur
    cylindre(f'barriere_g_poteau_{i}', x, 9.3, TROTTOIR, 1.18, 0.025, GRIS_C, 'mobilier')
for z in (0.55, 1.15):
    boite(f'barriere_g_lisse_{z}', -5.4, -4.34, 9.28, 9.32, z, z + 0.04, GRIS_C, 'mobilier')
boite('gauche_compteur_1', -4.19, -3.6, FACADE - 0.25, FACADE, 3.0, 3.87, GRIS_C, 'facade')
boite('gauche_compteur_2', -5.2, -4.65, FACADE - 0.2, FACADE, 1.75, 2.45, GRIS_C, 'facade')
for x in (-4.45, -3.75):                                      # deux gaines verticales
    cylindre(f'gauche_gaine_{x}', x, FACADE - 0.08, 1.5, 6, 0.035, GRIS_C, 'facade')
boite('gauche_plan_du_quartier', -3.17, -2.58, FACADE - 0.25, FACADE - 0.15, 1.19, 2.3, PANNEAU, 'facade')

# ── l'entrée du métro ──
boite('metro_bloc_haut', -2.92, 4.52, FACADE, 22, 3.0, 14)
boite('metro_pilier_droit', 3.29, 4.52, FACADE, 22, TROTTOIR, 3.0, GRIS_F)
# derrière les portiques, l'escalier descend vers les quais (marches de 17 × 30 cm) sous un plafond qui suit la pente
PENTE = 0.17 / 0.30
for i in range(44):
    y0 = 16 + i * 0.30; zt = TROTTOIR - (i + 1) * 0.17
    boite(f'metro_marche_{i:02d}', -2.92, 3.29, y0, y0 + 0.30, zt - 0.4, zt, GRIS_F, 'escalier')
for nom, x0, x1 in (('metro_cage_gauche', -3.4, -2.92), ('metro_cage_droite', 3.29, 3.8)):
    boite(nom, x0, x1, 16, 30, -8, TROTTOIR, GRIS_F, 'escalier')
L = 14 / math.cos(math.atan(PENTE))
pl = boite('metro_plafond_pente', -2.92, 3.29, 0, L, 0, 0.3, GRIS_F, 'escalier')
pl.location = (0.185, 16 + 7 * 1.0, 3.0 + 0.15 - 7 * PENTE); pl.rotation_euler = (-math.atan(PENTE), 0, 0)
boite('metro_tableau', 1.6, 3.1, 17.2, 17.25, 1.1, 2.0, PANNEAU, 'signaletique')
boite('metro_bandeau_sortie', -1.64, 2.33, FACADE + 0.2, FACADE + 0.3, 2.52, 3.0, PANNEAU, 'signaletique')
boite('metro_nom_de_station', -0.67, 1.39, FACADE - 0.12, FACADE, 3.38, 4.2, PANNEAU, 'signaletique')
boite('metro_auvent', -2.92, 3.29, FACADE - 1.0, FACADE, 3.03, 3.13, GRIS_C, 'facade')
boite('metro_signe_droite_1', 1.53, 2.05, FACADE - 1.06, FACADE - 1.0, 2.97, 3.2, PANNEAU, 'signaletique')
boite('metro_signe_droite_2', 2.15, 3.15, FACADE - 1.06, FACADE - 1.0, 2.97, 3.2, PANNEAU, 'signaletique')
boite('metro_sortie_secours', 3.25, 3.95, FACADE - 0.2, FACADE - 0.1, 3.05, 3.3, PANNEAU, 'signaletique')
boite('metro_haut_parleur', 3.70, 3.98, FACADE - 0.12, FACADE, 2.55, 3.05, GRIS_C, 'facade')     # sous la sortie de secours, contre la gaine du pilier
boite('gauche_panneaux_suspendus', -6.9, -5.3, FACADE - 1.2, FACADE - 1.1, 3.9, 4.35, PANNEAU, 'signaletique')
for i in range(9):
    cylindre(f'metro_auvent_poteau_{i}', -2.85 + i * 0.54, FACADE - 0.97, 3.13, 3.7, 0.02, GRIS_C, 'facade')
boite('metro_auvent_main_courante', -2.92, 1.5, FACADE - 1.0, FACADE - 0.94, 3.68, 3.72, GRIS_C, 'facade')
boite('metro_fleche_gauche', -2.67, -2.18, FACADE - 1.06, FACADE - 1.0, 2.97, 3.2, PANNEAU, 'signaletique')
boite('metro_panneau_direction', -1.84, -0.82, FACADE - 1.06, FACADE - 1.0, 2.97, 3.2, PANNEAU, 'signaletique')
boite('metro_numero_sortie', 0.85, 1.05, 16.0, 16.05, 2.15, 2.4, PANNEAU, 'signaletique')
for i, y in enumerate((12.8, 14.4)):                            # les néons du plafond plat
    boite(f'metro_neon_{i}', -1.6, 2.2, y, y + 0.12, 2.94, 2.99, NEON, 'lumieres')
for i in range(6):                                              # puis ceux du plafond en pente, de plus en plus bas
    y = 16.8 + i * 1.7; z = 3.0 - (y - 16) * PENTE
    boite(f'metro_neon_pente_{i}', -1.6 + i * 0.1, 2.2 - i * 0.25, y, y + 0.12, z - 0.06, z - 0.01, NEON, 'lumieres')
for i in range(4):                                            # les spots carrés le long des bords du plafond
    for s, x in (('g', -2.55), ('d', 2.9)):
        boite(f'metro_spot_{s}{i}', x - 0.12, x + 0.12, FACADE + 0.6 + i * 1.6, FACADE + 0.84 + i * 1.6, 2.96, 2.99, NEON, 'lumieres')
PORTIQUES = ARGS.get('portiques', 'M1')                         # les portiques : 4 unités de deux caissons, M1 retenu le 07/12
if PORTIQUES == 'gris':
    for i, xc in enumerate((-2.04, -0.39, 1.27, 2.77)):
        for k, dx in enumerate((-0.17, 0.17)):
            boite(f'portique_{i}_{k}', xc + dx - 0.15, xc + dx + 0.15, 13.9, 15.3, TROTTOIR, TROTTOIR + 0.95, GRIS_C, 'portiques')
else:                                                            # le modèle du kit (ville/outils/blender/portiques.py)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import portiques
    portiques.rangee(PORTIQUES, (-2.04, -0.39, 1.27, 2.77), 13.9, TROTTOIR, col('portiques'), mur_g=-2.92, mur_d=3.29, sortie_seule=(2,))

# ── l'immeuble de droite ──
boite('droite_immeuble', 4.52, 18, FACADE, 22, TROTTOIR, 14)
boite('droite_meuble_brun', 4.62, 5.1, FACADE - 0.4, FACADE, TROTTOIR, 1.82, GRIS_F, 'mobilier')
boite('droite_rideau', 5.24, 7.9, FACADE - 0.06, FACADE, TROTTOIR, 2.99, GRIS_F)
boite('droite_rideau_coffre', 5.14, 8.0, FACADE - 0.35, FACADE, 2.99, 3.12)            # le haut projeté depuis la référence (3,07–3,14 m)
boite('droite_enseigne_verticale', 6.4, 7.5, FACADE - 0.65, FACADE - 0.55, 3.15, 4.55, PANNEAU, 'signaletique')
boite('droite_grappe_enseignes', 4.6, 5.6, FACADE - 0.35, FACADE - 0.25, 3.65, 4.55, PANNEAU, 'signaletique')
cylindre('poteau_electrique', 4.06, 7.6, TROTTOIR, 9.0, 0.15, GRIS_C, 'mobilier', r2=0.12)
for i, x in enumerate((6.9, 7.5, 8.1)):
    cylindre(f'barriere_d_poteau_{i}', x, 9.0, TROTTOIR, 1.18, 0.025, GRIS_C, 'mobilier')
boite('barriere_d_lisse', 6.85, 8.15, 8.98, 9.02, 1.13, 1.17, GRIS_C, 'mobilier')

# ── les climatiseurs en haut des façades ──
# placés d'après la référence (projection des six unités sur le plan y = 11,6) : deux de chaque côté du nom de la station,
# au-dessus de l'auvent, et deux empilées sur l'immeuble de droite (celle du haut posée sur ses pieds)
CLIMS = ARGS.get('clims', 'retenu')     # retenu (07/12) : A au-dessus de l'auvent, B sur l'immeuble de droite ; ou A, B, C, gris
if CLIMS == 'gris':
    for nom, x0, x1, z0, z1 in (('clim_1', -2.92, -2.13, 3.97, 4.56), ('clim_2', 1.14, 2.27, 3.97, 4.56),
                                ('clim_3', 5.6, 6.4, 3.97, 4.56), ('clim_4', 5.6, 6.4, 3.38, 3.95)):
        boite(nom, x0, x1, FACADE - 0.35, FACADE, z0, z1, GRIS_C, 'facade')
else:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import climatiseurs
    for k, (xc, z, gou, cons) in enumerate(((-2.46, 3.88, 0.9, True), (-1.6, 3.88, 0.9, True), (2.06, 3.81, 0, True),
                                            (2.88, 3.81, 0.9, True), (5.84, 3.37, 0, True), (5.84, 3.956, 0.6, False))):
        v = CLIMS if CLIMS != 'retenu' else ('A' if k < 4 else 'B')
        appui = 3.15 if (k == 4 and ARGS.get('rideau', 'A') != 'gris') else None   # la poutre au-dessus du rideau de fer porte ses jambes
        climatiseurs.unite(v, (xc, FACADE, z), col('climatiseurs'), console_murale=cons, goulotte=gou, nom=f'clim_{k}', angle_pales=0.5 * k,
                           console_appui=appui)

# ── l'auvent et son bord (ville/outils/blender/auvent.py) : A treillis Warren, B treillis croisé, C garde-corps et tirants ──
AUVENT = ARGS.get('auvent', 'A')                                # A retenu le 07/12 ; ou B, C, ou gris (l'ancienne dalle)
if AUVENT != 'gris':
    for o in [o for o in bpy.data.objects if o.name == 'metro_auvent' or o.name.startswith(('metro_auvent_poteau', 'metro_auvent_main_courante'))]:
        bpy.data.objects.remove(o, do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import auvent
    auvent.auvent(AUVENT, col('auvent'), x0=-2.92, x1=3.29, y_face=FACADE - 1.0, y_mur=FACADE,
                  eviter=((-0.92, -0.72), (1.32, 1.52)))         # les échelles du nom de la station

# ── les panneaux de la station : des caissons lumineux à la place des volumes gris ──
PANNEAUX = ARGS.get('panneaux', 'A')                            # A retenu le 07/12 (en anglais) ; ou B, C (ville/outils/blender/panneaux.py), ou gris
if PANNEAUX != 'gris':
    for nom in ('metro_bandeau_sortie', 'metro_nom_de_station', 'metro_signe_droite_1', 'metro_signe_droite_2', 'metro_fleche_gauche',
                'metro_panneau_direction', 'metro_numero_sortie', 'metro_tableau', 'metro_sortie_secours'):
        if nom in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[nom], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import panneaux
    panneaux.station(PANNEAUX, col('panneaux'), FACADE=FACADE, eclat=float(ARGS.get('eclat', 1.2)),
                     y_bandeau=None if AUVENT == 'gris' else FACADE - 1.0)

# ── l'enseigne verticale rouge de l'immeuble de droite (ville/outils/blender/enseigne.py) : A caisson, B néon, C immeuble à étages ──
# une enseigne en drapeau : la face vers l'entrée en x = 6,62, de y = 11,0 à 11,85 (consoles jusqu'à la façade), le bas à 3,20 m
ENSEIGNE = ARGS.get('enseigne', 'A')                            # A retenu le 07/12 ; ou B, C, ou gris (le volume)
if ENSEIGNE != 'gris':
    bpy.data.objects.remove(bpy.data.objects['droite_enseigne_verticale'], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import enseigne
    enseigne.enseigne(ENSEIGNE, col('enseigne'), X=6.62, y0=FACADE - 1.0, y1=FACADE - 0.15, y_mur=FACADE, z0=3.20)

# ── la grappe de petites enseignes de l'immeuble de droite (ville/outils/blender/grappe.py) : A gare, B locataires, C quartier ──
# une potence en treillis contre la façade, le plan des enseignes en x = 4,70, le bout du bras en y = 9,95 (projeté depuis la référence)
GRAPPE = ARGS.get('grappe', 'A')                                # A retenu le 07/12 ; ou B, C, ou gris (le volume)
if GRAPPE != 'gris':
    bpy.data.objects.remove(bpy.data.objects['droite_grappe_enseignes'], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import grappe
    grappe.grappe(GRAPPE, col('grappe'), X=4.70, y_mur=FACADE, y_bout=9.95)

# ── le grand rideau de fer de l'immeuble de droite et son coffre (ville/outils/blender/rideau.py) : A comme la référence, B galvanisé, C peint ──
RIDEAU = ARGS.get('rideau', 'A')     # A retenu le 07/12 ; ou B, C, ou gris (le volume)
if RIDEAU != 'gris':
    for nom in ('droite_rideau', 'droite_rideau_coffre'):
        bpy.data.objects.remove(bpy.data.objects[nom], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rideau
    rideau.rideau(RIDEAU, col('rideau'), x0=5.25, x1=8.83, poteau=(6.98, 7.10), y_mur=FACADE, z_sol=TROTTOIR, z_seuil=0.25,
                  z_haut=2.79, z_coffre=3.02, z_poutre=3.15, x_poutre=(4.52, 9.20), peinture=ARGS.get('peinture'))

# ── le pilier sombre à droite de l'entrée, son habillage et sa gaine (ville/outils/blender/pilier.py) : A comme la référence, B carrelé, C aluminium ──
# l'habillage est derrière la face (de y = 12 à 12,03) : le volume du pilier recule de 3 cm jusqu'à 6 m de haut ; il tourne l'angle de l'entrée
# sur 25 cm, sous le plafond. La gaine est juste à droite de la sortie de secours, comme dans la référence.
PILIER = ARGS.get('pilier', 'A')                                # A retenu le 08/12 ; ou B, C, ou gris (le volume)
if PILIER != 'gris':
    for nom in ('metro_pilier_droit', 'metro_bloc_haut'):
        bpy.data.objects.remove(bpy.data.objects[nom], do_unlink=True)
    boite('metro_bloc_haut', -2.92, 3.29, FACADE, 22, 3.0, 14)
    boite('metro_bloc_haut_pilier', 3.29, 4.52, FACADE, 22, 6.0, 14)
    boite('metro_pilier_droit', 3.29, 4.52, FACADE + 0.03, 22, TROTTOIR, 6.0, GRIS_F)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import pilier
    pilier.pilier(PILIER, col('pilier'), x0=3.29, x1=4.52, y_face=FACADE, z_sol=TROTTOIR, z_haut=6.0, z_retour=3.0, y_retour=FACADE + 0.25,
                  x_gaine=4.325, z_entree=2.31, z_cache=3.70, secours=(3.62, 4.22, 3.124),
                  eviter=((3.60, 4.24, 3.10, 3.40), (3.70, 3.98, 2.55, 3.05), (3.28, 3.37, 3.84, 5.28)))   # la sortie de secours, le volume du
                                                                 # haut-parleur, la goulotte de la clim au-dessus de l'auvent

# ── l'armoire brune de l'immeuble de droite, entre le pilier et le rideau de fer (ville/outils/blender/armoire.py) : A le distributeur
# du parking à vélos (comme la référence), B le téléphone public, C l'armoire à incendie. Elle est à 2 cm du mur, sur ses pattes.
ARMOIRE = ARGS.get('armoire', 'A')                              # A retenu le 08/12 ; ou B, C, ou gris (le volume)
if ARMOIRE != 'gris':
    bpy.data.objects.remove(bpy.data.objects['droite_meuble_brun'], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import armoire
    armoire.armoire(ARMOIRE, col('armoire'), x0=4.63, x1=5.09, y_face=FACADE - 0.36, y_mur=FACADE, z_sol=TROTTOIR)

# ── les barrières piétonnes du trottoir (ville/outils/blender/barriere.py) : A comme la référence (tube gris clair, barreaux), B la
# barrière verte de Tokyo et sa plaque, C la glissière en tubes blancs. Deux barrières, placées par leurs pieds dans la référence :
# à gauche devant le distributeur (y = 8,1, le bout cintré en x = −3,88), à droite à côté du poteau électrique (y = 7,43, x ≥ 4,42).
BARRIERE = ARGS.get('barriere', 'A')                            # A retenu le 08/12 ; ou B, C, ou gris (les volumes)
if BARRIERE != 'gris':
    for o in [o for o in bpy.data.objects if o.name.startswith(('barriere_g_', 'barriere_d_'))]:
        bpy.data.objects.remove(o, do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import barriere
    barriere.barriere(BARRIERE, col('barriere'), x0=-7.4, x1=-3.88, y=8.1, z_sol=TROTTOIR, nom='gauche', bout='x1')
    barriere.barriere(BARRIERE, col('barriere'), x0=4.42, x1=9.0, y=7.43, z_sol=TROTTOIR, nom='droite', bout='x0')

# ── le poteau du trottoir, à droite de l'entrée (ville/outils/blender/poteau.py) : A le lampadaire du trottoir (comme la référence),
# B le lampadaire de la rue commerçante, C le petit poteau d'arrivée électrique. Placé par son pied dans la référence (x = 3,98,
# y = 7,30, à 33 cm de la bordure) ; le mât étagé de la référence est le même dans les trois. Le dos (la trappe, les plaques) est
# tourné à l'opposé de la caméra de la référence.
POTEAU = ARGS.get('poteau', 'A')                                # A retenu le 08/12 ; ou B, C ; ou gris (le volume)
if POTEAU != 'gris':
    bpy.data.objects.remove(bpy.data.objects['poteau_electrique'], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import poteau
    poteau.poteau(POTEAU, col('poteau'), x=3.98, y=7.30, z_sol=TROTTOIR, dos_angle=math.degrees(math.atan2(7.30, 3.98)))

# ── le rideau de fer de l'immeuble de gauche et son coffre mince (ville/outils/blender/rideau_gauche.py) : A comme la référence (gris,
# un throw-up rouge repeint à moitié), B le rideau peint du marchand de vélos, C le rideau à grille et la boutique derrière. La
# référence n'en montre que le bout droit : la coulisse en x = −6,32, le coffre de 2,60 à 2,76 m au-dessus du trottoir.
RIDEAU_G = ARGS.get('rideau_gauche', 'A')                       # A retenu le 08/12 ; ou B, C ; ou gris (les volumes)
if RIDEAU_G != 'gris':
    for n in ('gauche_rideau', 'gauche_rideau_coffre'): bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rideau_gauche
    rideau_gauche.rideau_gauche(RIDEAU_G, col('rideau_gauche'), y_mur=FACADE, z_sol=TROTTOIR)
    if RIDEAU_G == 'C':
        import climatiseurs as cl_
        cl_.trou(bpy.data.objects['gauche_immeuble'], rideau_gauche.ouverture(col('rideau_gauche'), y_mur=FACADE, z_sol=TROTTOIR))

# ── les boîtiers, les gaines et les câbles du mur de gauche (ville/outils/blender/compteurs.py) : A comme la référence, B les
# compteurs électriques, C le gaz (le chauffe-eau, le compteur de gaz). Relevés pièce par pièce sur la référence.
COMPTEURS = ARGS.get('compteurs', 'A')                          # A retenu le 08/12 ; ou B, C ; ou gris (les volumes)
if COMPTEURS != 'gris':
    for n in ('gauche_compteur_1', 'gauche_compteur_2', 'gauche_gaine_-4.45', 'gauche_gaine_-3.75'):
        bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import compteurs
    compteurs.compteurs(COMPTEURS, col('compteurs'), y_mur=FACADE)

# ── le graffiti en bulles du mur de gauche, sous les boîtiers (ville/outils/blender/graffiti_mur.py) : relevé trait par trait sur la
# référence ; A comme elle (passé), B refait à neuf (rempli), C repeint par la ville. Une décalcomanie à 1 mm du mur.
GRAFFITI = ARGS.get('graffiti', 'A')                            # A retenu le 08/12 ; ou B, C ; ou aucun
if GRAFFITI != 'aucun':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import graffiti_mur
    graffiti_mur.graffiti_mur(GRAFFITI, col('graffiti'), y_mur=FACADE)

# ── le plan du quartier, à l'angle de l'immeuble de gauche et de l'entrée (ville/outils/blender/plan_quartier.py) : perpendiculaire
# à la façade, la face vers l'entrée ; A la vitrine (comme la référence), B le totem lumineux, C le vieux plan peint. Retenu le
# 08/12 : A, contre le mur de l'entrée dès l'angle (la référence le met 1,08 m devant, sans rien pour le tenir). Le 09/12, il était
# trop près de l'angle : le plan compact (1,32 × 1,00 m), centré sur les 1,90 m de mur entre l'angle et les portiques.
PLAN_Q = ARGS.get('plan_quartier', 'A')                         # A retenu le 08/12 ; ou B, C, ou gris (le bloc)
PLAN_POSE = ARGS.get('plan_pose', 'centre')                     # centre, retenu le 09/12 (le plan compact centré sur le mur) ; ou mur
                                                                # (retenu le 08/12), pieds (le relevé), niche, totem
if PLAN_Q != 'gris':
    bpy.data.objects.remove(bpy.data.objects['gauche_plan_du_quartier'], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import plan_quartier
    plan_quartier.plan_quartier(PLAN_Q, col('plan_quartier'), z_sol=TROTTOIR, pose=PLAN_POSE)

# ── les enseignes suspendues de l'immeuble de gauche et le bandeau brun de sa façade (ville/outils/blender/panneaux_suspendus.py) :
# relevées sur la référence, perpendiculaires à la façade, chacune au bout d'une potence en treillis (Karaoke Utage à x = −4,86,
# Bar Kurage à −5,69, Mahjong Haku à −6,57, de y = 9,18 à 11,33, de z = 3,60 à 3,91) ; le bandeau à z = 4,13–4,21 sur toute la
# façade, coupé où passent les gaines des boîtiers. A comme la référence (des afficheurs à LED cyan), B des caissons lumineux,
# C de vieilles enseignes de tôle peinte.
PANNEAUX_S = ARGS.get('panneaux_suspendus', 'A')                 # A retenu le 08/12, la potence retravaillée ; ou B, C, ou gris (le volume)
BANDEAU = ARGS.get('bandeau', 'oui')                             # oui (retenu le 08/12, avec A), ou non
if PANNEAUX_S != 'gris' or BANDEAU == 'oui':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import panneaux_suspendus
if PANNEAUX_S != 'gris':
    bpy.data.objects.remove(bpy.data.objects['gauche_panneaux_suspendus'], do_unlink=True)
    panneaux_suspendus.panneaux_suspendus(PANNEAUX_S, col('panneaux_suspendus'), y_mur=FACADE)
if BANDEAU == 'oui':
    panneaux_suspendus.bandeau(col('bandeau_brun'), y_mur=FACADE)

# ── le distributeur de gauche, contre l'immeuble de gauche, entre le rideau de fer et les compteurs
# (ville/outils/blender/distributeur.py) : A l'automate de la gare (comme la référence : les billets, la recharge des cartes),
# B le distributeur de boissons et sa poubelle de tri, C la consigne automatique. Placé par la référence : x de −6,04 à −5,21,
# la face de A à y = 11,70 (B et C, plus profonds, avancent) ; le dos à 1,5 cm du mur.
DISTRIBUTEUR = ARGS.get('distributeur', 'A')                    # A retenu le 08/12 ; ou B, C ; ou gris (le volume)
if DISTRIBUTEUR != 'gris':
    for n in ('gauche_distributeur', 'gauche_distributeur_ecran'): bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import distributeur
    distributeur.distributeur(DISTRIBUTEUR, col('distributeur'), x0=-6.04, x1=-5.21, y_mur=FACADE, z_sol=TROTTOIR)

# ── les cônes (ville/outils/blender/cones.py) : A comme la référence (orange unis), B rouges à bandes blanches et leur lest,
# C orange à bande, coiffés d'un panneau sur cône (NO PARKING, NO BICYCLES) et d'une lampe. Placés par la référence : deux sur la
# route, hauts de 0,48 m, la base à 1 cm de la bordure ; un plus petit (0,41 m) sur le trottoir.
CONES = ARGS.get('cones', 'A')                                  # A retenu le 08/12 ; ou B, C ; ou gris (les volumes)
if CONES == 'gris':
    for i, (x, y, z) in enumerate(((-3.16, 6.78, 0), (-3.67, 6.70, 0), (-3.23, 7.57, TROTTOIR))):
        cylindre(f'cone_{i}', x, y, z, z + 0.5, 0.15, GRIS_C, 'mobilier', r2=0.02)
else:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cones
    cones.cones(CONES, col('cones'), cones.poses_scene(CONES, BORDURE, TROTTOIR))

# ── la descente derrière les portiques (ville/outils/blender/descente.py) : A comme la référence (un large escalier en deux volées,
# le plafond sombre en pente, des réglettes en travers), B la pente douce (un couloir en rampe carrelé de blanc, puis un court
# escalier), C les paliers (trois volées douces, le plafond par marches, une ligne de lumière à chaque ressaut), D le mélange
# demandé le 09/12 (une courte pente douce, puis le large escalier de A sous un plafond qui descend doucement). Elle commence au
# palier après les portiques (y = 16) ; la peau des murs de l'entrée s'arrête là. L'intérieur est un « abri » : le rendu animé
# l'assombrit et l'éclaire par ses lampes.
DESCENTE = ARGS.get('descente', 'D')                            # D (le mélange) retenu le 09/12 ; ou A, B, C, ou gris (l'ancien escalier)
if DESCENTE != 'gris':
    for o in [o for o in bpy.data.objects if o.name.startswith(('metro_marche_', 'metro_cage_', 'metro_plafond_pente', 'metro_neon_pente_'))]:
        bpy.data.objects.remove(o, do_unlink=True)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import descente, murs
    murs.FIN_ENTREE[0] = descente.Y0
    QUAI = ARGS.get('quai', 'non')                              # gris : les volumes du quai (scène 5) ; le bas de la descente s'ouvre
    Y_FIN_DESCENTE = descente.descente(DESCENTE, col('descente'), ouvert=QUAI != 'non' and DESCENTE == 'D')
    # ── le quai du métro (scène 5, référence 16 ; ville/outils/blender/quai.py), au pied de la descente D : son mur de gauche
    # prolonge celui de la descente, la voie à droite ; le train arrive du fond, par la droite. gris : les volumes.
    if QUAI != 'non' and DESCENTE == 'D':
        import quai                                             # retenus le 09/12 : quai=A, plafond=A, plaque=C (verte) ; le 11/12 : voie=A, mobilier=A
        import quai_mobilier; quai_mobilier.SKETCHFAB = ARGS.get('sketchfab', 'oui') != 'non'   # les modèles de Sketchfab du mobilier A
        quai.quai(QUAI, col('quai'), plafond=ARGS.get('plafond', None if QUAI == 'gris' else 'A'), plaque=ARGS.get('plaque', 'C'),
                  voie=ARGS.get('voie', None if QUAI == 'gris' else 'A'),     # voie=A|B|C : l'élément 3
                  mobilier=ARGS.get('mobilier', None if QUAI == 'gris' else 'A'),   # mobilier=A|B|C : l'élément 4 (quai_mobilier.py)
                  fond=ARGS.get('fond', None if QUAI == 'gris' else 'B'),
                  lumiere=ARGS.get('lumiere', None if QUAI == 'gris' else 'A'),
                  rame=ARGS.get('rame', None), rame_interieur=ARGS.get('interieur', 'A'))                         # rame=A|B|C : l'élément 7 (quai_rame.py), le train   # lumiere=A|B|C : l'élément 6 (quai_lumiere.py), A retenue le 12/12   # fond=A|B|C : l'élément 5 (quai_fond.py), B retenu le 12/12

# ── les objets de la rue, tirés des modèles Sketchfab (ville/outils/blender/rue.py ; hors du dépôt, sautés s'ils manquent) :
# des sacs-poubelle, deux poubelles, une chaise, un range-vélos, une caméra de surveillance. rue=oui les pose tous, ou une liste.
# Retenue le 09/12 : la caméra seule ; les quatre autres restent dans le kit, pour un autre endroit de la ville.
RUE = ARGS.get('rue', 'camera')                                 # camera retenue le 09/12 ; non, oui, ou sacs,chaise,...
if RUE != 'non':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rue
    rue.rue(col('rue'), None if RUE == 'oui' else RUE.split(','))

# ── les murs : la peau des façades et des murs de l'entrée, ses joints modelés (ville/outils/blender/murs.py) : A comme la
# référence (des panneaux de ciment, l'ALC beige du bloc du métro, l'enduit blanc à droite), B le carrelage (nichōgake sur
# granit), C le béton brut (banches et cônes ; la tôle à côtes à droite). Les volumes reculent de 3 cm derrière la peau.
# Retenu le 09/12 : A.
MURS = ARGS.get('murs', 'A')                                    # A retenu le 09/12 ; ou B, C, ou gris (les volumes)
if MURS != 'gris':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import murs
    murs.recule()
    if 'plan_quartier' in sys.modules:                          # le plan encastré : le parement est coupé autour
        murs.TROUS[:] = [(murs.MUR_G,) + o for o in sys.modules['plan_quartier'].OUVERTURE]
    murs.murs(MURS, col('murs'))

# ── le décor derrière la caméra (il porte des ombres) ──
boite('en_face_immeubles_g', -60, 21, -16, -8, 0, 16, GRIS, 'fond')        # une rue perpendiculaire laisse passer
boite('en_face_immeubles_d', 37, 80, -16, -8, 0, 16, GRIS, 'fond')       # un rai de soleil sur l'entrée

# ── la lumière de fin d'après-midi ──
# le soleil bas (15°) vient de l'avant droit ; la rue perpendiculaire en face le laisse passer jusqu'à l'entrée
d = Vector((-0.766 * math.cos(math.radians(15)), 0.643 * math.cos(math.radians(15)), -math.sin(math.radians(15))))
bpy.ops.object.light_add(type='SUN', rotation=d.to_track_quat('-Z', 'Y').to_euler())
soleil = bpy.context.object; soleil.name = 'soleil'
soleil.data.energy = 5.0; soleil.data.color = (1.0, 0.78, 0.52); soleil.data.angle = math.radians(1.0)
w = sc.world or bpy.data.worlds.new('monde'); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
bg.inputs['Color'].default_value = (0.42, 0.55, 0.78, 1); bg.inputs['Strength'].default_value = 0.6

# ── la caméra calée sur la référence ──
bpy.ops.object.camera_add(location=(0, 0, OEIL), rotation=(math.radians(90), 0, 0))
cam = bpy.context.object; cam.name = 'cam_entree_metro'
cam.data.lens = 30; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
cam.data.shift_x = (368 - 354) / 736                             # le point de fuite est à 354 px, le centre à 368 px
cam.data.clip_end = 300
sc.camera = cam

# ── le rendu ──
try: sc.render.engine = 'BLENDER_EEVEE_NEXT'
except TypeError: sc.render.engine = 'BLENDER_EEVEE'
try: sc.eevee.taa_render_samples = SAMPLES
except Exception: pass
for attr in ('use_shadows', 'use_raytracing'):
    try: setattr(sc.eevee, attr, True)
    except Exception: pass
sc.render.film_transparent = False
sc.view_settings.view_transform = 'AgX'
sc.render.image_settings.file_format = 'PNG'
COUCHES = ARGS.get('couches')                                     # oui : le rendu 2D, chaque vue écrit aussi ses couches en EXR
if COUCHES:                                                      # dans <out>/couches/<vue> (voir rendu_2d.py)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rendu_2d; rendu_2d.preparer(sc)

def rend(nom, rx, ry):
    sc.render.resolution_x, sc.render.resolution_y = rx, ry; sc.render.resolution_percentage = 100
    if COUCHES: rendu_2d.couches(sc, f'{OUT}/couches/{nom}')
    sc.render.filepath = f'{OUT}/{nom}.png'; bpy.ops.render.render(write_still=True)

if 'camera' in VUES:
    rend('1-camera', RES, round(RES * 345 / 736))

if 'dessus' in VUES:                                             # la vue du dessus, orthographique
    bpy.ops.object.camera_add(location=(0.5, 10, 40), rotation=(0, 0, 0))
    c2 = bpy.context.object; c2.data.type = 'ORTHO'; c2.data.ortho_scale = 30; sc.camera = c2
    hide = [o for o in bpy.data.objects if o.name.startswith(('metro_bloc_haut', 'en_face', 'gauche_immeuble', 'droite_immeuble'))]
    for o in hide: o.hide_render = True
    # la caméra de référence et son champ, dessinés au sol
    fov = 2 * math.atan(18 / 30); L = 14
    for s in (-1, 1):
        a = s * fov / 2 + math.atan(cam.data.shift_x * 36 / 30)
        bpy.ops.mesh.primitive_cube_add(size=1, location=(L / 2 * math.sin(a), L / 2 * math.cos(a), 0.02))
        b = bpy.context.object; b.dimensions = (0.06, L, 0.01); b.rotation_euler = (0, 0, -a); b.data.materials.append(BLANC)
    cylindre('repere_camera', 0, 0, 0, 0.05, 0.35, NEON, 'cameras')
    rend('2-dessus', RES, round(RES * 0.75))
    for o in hide: o.hide_render = False
    sc.camera = cam

if 'biais' in VUES:                                             # trois quarts, d'au-dessus à gauche
    bpy.ops.object.camera_add(location=(-14, -6, 11))
    c3 = bpy.context.object; c3.data.lens = 28
    d = Vector((0.5, 13, 1.5)) - c3.location; c3.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c3
    rend('3-biais', RES, round(RES * 0.5625))
    sc.camera = cam

if 'portiques' in VUES:                                         # depuis le trottoir, sous l'auvent, vers les portiques
    bpy.ops.object.camera_add(location=(0.35, 10.6, TROTTOIR + 1.5))
    c4 = bpy.context.object; c4.data.lens = 30
    d = Vector((0.35, 14.6, TROTTOIR + 0.75)) - c4.location; c4.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c4
    rend('4-portiques', RES, round(RES * 0.5625))
    sc.camera = cam

if 'clims' in VUES:                                             # depuis le trottoir, vers les climatiseurs au-dessus de l'auvent
    bpy.ops.object.camera_add(location=(-3.9, 7.9, TROTTOIR + 1.7))
    c5 = bpy.context.object; c5.data.lens = 26
    d = Vector((0.6, 11.8, 4.0)) - c5.location; c5.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c5
    rend('5-clims', RES, round(RES * 0.5625))
    sc.camera = cam

if 'panneaux' in VUES:                                          # depuis la route, face à l'entrée : les panneaux
    bpy.ops.object.camera_add(location=(0.35, 5.4, TROTTOIR + 1.6))
    c6 = bpy.context.object; c6.data.lens = 28
    d = Vector((0.35, 12.0, 2.95)) - c6.location; c6.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c6
    rend('6-panneaux', RES, round(RES * 0.5625))
    sc.camera = cam

if 'enseigne' in VUES:                                          # depuis le trottoir, vers l'enseigne de l'immeuble de droite
    bpy.ops.object.camera_add(location=(2.2, 7.6, TROTTOIR + 1.6))
    c7 = bpy.context.object; c7.data.lens = 30
    d = Vector((6.7, 11.4, 5.0)) - c7.location; c7.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c7
    rend('7-enseigne', RES, round(RES * 0.5625))
    sc.camera = cam

if 'grappe' in VUES:                                            # depuis le trottoir, vers la grappe de petites enseignes
    bpy.ops.object.camera_add(location=(1.3, 7.2, TROTTOIR + 1.6))
    c8 = bpy.context.object; c8.data.lens = 28
    d = Vector((4.7, 10.8, 4.0)) - c8.location; c8.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c8
    rend('8-grappe', RES, round(RES * 0.5625))
    sc.camera = cam

if 'rideau' in VUES:                                            # depuis le trottoir, face au rideau de fer
    bpy.ops.object.camera_add(location=(5.6, 7.4, TROTTOIR + 1.55))
    c9 = bpy.context.object; c9.data.lens = 26
    d = Vector((7.05, 12.0, 1.55)) - c9.location; c9.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c9
    rend('9-rideau', RES, round(RES * 0.5625))
    sc.camera = cam

if 'pilier' in VUES:                                            # depuis le trottoir, vers le pilier et sa gaine
    bpy.ops.object.camera_add(location=(2.9, 8.5, TROTTOIR + 1.6))
    c10 = bpy.context.object; c10.data.lens = 21
    d = Vector((4.0, 12.0, 2.35)) - c10.location; c10.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c10
    rend('10-pilier', RES, round(RES * 0.5625))
    sc.camera = cam

if 'armoire' in VUES:                                           # depuis le trottoir, vers l'armoire brune
    bpy.ops.object.camera_add(location=(3.75, 9.7, TROTTOIR + 1.45))
    c11 = bpy.context.object; c11.data.lens = 26
    d = Vector((4.9, 11.8, 1.0)) - c11.location; c11.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c11
    rend('11-armoire', RES, round(RES * 0.5625))
    sc.camera = cam

if 'barriere' in VUES:                                          # depuis la route, vers la barrière de gauche et son bout cintré
    bpy.ops.object.camera_add(location=(-2.2, 4.9, 1.55))
    c12 = bpy.context.object; c12.data.lens = 26
    d = Vector((-4.5, 8.1, 0.62)) - c12.location; c12.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c12
    rend('12-barriere', RES, round(RES * 0.5625))
    sc.camera = cam

if 'poteau' in VUES:                                            # depuis la rue, vers le poteau entier
    bpy.ops.object.camera_add(location=(1.6, 2.8, 1.6))
    c13 = bpy.context.object; c13.data.lens = 18
    d = Vector((3.95, 7.1, 2.9)) - c13.location; c13.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c13
    rend('13-poteau', RES, round(RES * 0.5625))
    sc.camera = cam

if 'distributeur' in VUES:                                       # depuis le trottoir, derrière la barrière, vers le distributeur
    bpy.ops.object.camera_add(location=(-3.55, 9.35, TROTTOIR + 1.5))
    c14 = bpy.context.object; c14.data.lens = 24
    d = Vector((-5.62, 11.65, 1.15)) - c14.location; c14.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c14
    rend('14-distributeur', RES, round(RES * 0.5625))
    sc.camera = cam

if 'cones' in VUES:                                              # depuis la route, à hauteur d'enfant, vers les cônes
    bpy.ops.object.camera_add(location=(-2.05, 5.0, 0.85))
    c15 = bpy.context.object; c15.data.lens = 32
    d = Vector((-3.4, 7.0, 0.3)) - c15.location; c15.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c15
    rend('15-cones', RES, round(RES * 0.5625))
    sc.camera = cam

if 'rideau_gauche' in VUES:                                      # depuis le trottoir, derrière la barrière, vers le rideau de gauche
    bpy.ops.object.camera_add(location=(-5.0, 8.55, TROTTOIR + 1.5))
    c16 = bpy.context.object; c16.data.lens = 22
    d = Vector((-7.55, 11.9, 1.6)) - c16.location; c16.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c16
    rend('16-rideau-gauche', RES, round(RES * 0.5625))
    sc.camera = cam

if 'compteurs' in VUES:                                         # depuis le trottoir, vers les boîtiers du mur de gauche
    bpy.ops.object.camera_add(location=(-3.1, 9.7, TROTTOIR + 1.5))
    c17 = bpy.context.object; c17.data.lens = 20
    d = Vector((-4.35, 11.9, 3.0)) - c17.location; c17.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c17
    rend('17-compteurs', RES, round(RES * 0.5625))
    sc.camera = cam

if 'graffiti' in VUES:                                          # depuis le trottoir, vers le graffiti du mur de gauche
    bpy.ops.object.camera_add(location=(-2.9, 9.6, TROTTOIR + 1.45))
    c18 = bpy.context.object; c18.data.lens = 26
    d = Vector((-4.15, 11.95, 1.4)) - c18.location; c18.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c18
    rend('18-graffiti', RES, round(RES * 0.5625))
    sc.camera = cam

if 'plan_quartier' in VUES:                                     # depuis le trottoir, vers le plan du quartier à l'angle de l'entrée
    bpy.ops.object.camera_add(location=(-0.5, 8.4, TROTTOIR + 1.45))
    c19 = bpy.context.object; c19.data.lens = 24
    d = Vector((-2.85, 12.0, 1.6)) - c19.location; c19.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c19
    rend('19-plan-quartier', RES, round(RES * 0.5625))

if 'panneaux_suspendus' in VUES:                                # depuis le trottoir, vers les enseignes suspendues et le bandeau
    bpy.ops.object.camera_add(location=(-0.9, 7.7, TROTTOIR + 1.45))
    c20 = bpy.context.object; c20.data.lens = 24
    d = Vector((-5.3, 11.0, 3.55)) - c20.location; c20.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c20
    rend('20-panneaux-suspendus', RES, round(RES * 0.5625))
    sc.camera = cam

if 'trottoir' in VUES:                                          # depuis la route, contre la bordure : le trottoir, l'avaloir de droite
    bpy.ops.object.camera_add(location=(0.9, 4.9, 1.5))
    c21 = bpy.context.object; c21.data.lens = 24
    d = Vector((3.0, 8.0, 0.0)) - c21.location; c21.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c21
    rend('21-trottoir', RES, round(RES * 0.5625))
    sc.camera = cam

if 'trottoir_entree' in VUES:                                   # depuis le trottoir, vers le sol de l'entrée et les portiques
    bpy.ops.object.camera_add(location=(-1.6, 8.3, TROTTOIR + 1.5))
    c22 = bpy.context.object; c22.data.lens = 24
    d = Vector((0.6, 12.4, 0.3)) - c22.location; c22.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c22
    rend('22-trottoir-entree', RES, round(RES * 0.5625))
    sc.camera = cam

if 'route' in VUES:                                             # depuis le milieu de la route, le long de la voie vers l'entrée
    bpy.ops.object.camera_add(location=(-4.2, 4.0, 1.5))
    c23 = bpy.context.object; c23.data.lens = 24
    d = Vector((0.6, 5.7, 0.0)) - c23.location; c23.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c23
    rend('23-route', RES, round(RES * 0.5625))
    sc.camera = cam

if 'route_bordure' in VUES:                                      # bas, contre la bordure : le caniveau, l'avaloir de droite
    bpy.ops.object.camera_add(location=(1.6, 5.75, 0.75))
    c24 = bpy.context.object; c24.data.lens = 24
    d = Vector((4.0, 6.85, 0.0)) - c24.location; c24.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c24
    rend('24-route-bordure', RES, round(RES * 0.5625))
    sc.camera = cam

if 'murs' in VUES:                                              # depuis le trottoir, vers le mur de gauche : les panneaux, le soubassement
    bpy.ops.object.camera_add(location=(-0.9, 8.3, TROTTOIR + 1.55))
    c25 = bpy.context.object; c25.data.lens = 26
    d = Vector((-4.6, 12.0, 2.0)) - c25.location; c25.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c25
    rend('25-murs', RES, round(RES * 0.5625))
    sc.camera = cam

if 'murs_haut' in VUES:                                         # depuis la route, les façades jusqu'en haut
    bpy.ops.object.camera_add(location=(2.2, 3.6, 1.6))
    c26 = bpy.context.object; c26.data.lens = 22
    d = Vector((-3.2, 12.0, 6.0)) - c26.location; c26.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c26
    rend('26-murs-haut', RES, round(RES * 0.5625))
    sc.camera = cam

if 'murs_entree' in VUES:                                       # sous l'auvent, vers le mur gauche de l'entrée et l'escalier
    bpy.ops.object.camera_add(location=(1.4, 11.0, TROTTOIR + 1.6))
    c27 = bpy.context.object; c27.data.lens = 24
    d = Vector((-2.92, 15.2, 1.1)) - c27.location; c27.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c27
    rend('27-murs-entree', RES, round(RES * 0.5625))
    sc.camera = cam

if 'plan' in VUES:                                              # depuis le trottoir, l'angle, le plan du quartier et les portiques
    bpy.ops.object.camera_add(location=(1.0, 8.0, TROTTOIR + 1.6))
    c28 = bpy.context.object; c28.data.lens = 24
    d = Vector((-2.9, 12.6, 1.5)) - c28.location; c28.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    sc.camera = c28
    rend('28-plan-quartier', RES, round(RES * 0.5625))

if 'rue_gauche' in VUES:                                        # depuis la chaussée, vers le pied du mur de gauche : sacs, chaise, poubelles
    bpy.ops.object.camera_add(location=(-1.6, 5.6, 1.65))
    cv = bpy.context.object; cv.data.lens = 24; sc.camera = cv
    cv.rotation_euler = (Vector((-5.4, 11.6, 1.1)) - cv.location).to_track_quat('-Z', 'Y').to_euler()
    rend('31-rue-gauche', RES, round(RES * 9 / 16))
    sc.camera = cam

if 'rue_droite' in VUES:                                        # depuis la chaussée, vers le rideau de droite : le range-vélos, l'horodateur
    bpy.ops.object.camera_add(location=(2.4, 5.8, 1.65))
    cv = bpy.context.object; cv.data.lens = 24; sc.camera = cv
    cv.rotation_euler = (Vector((6.0, 11.6, 0.9)) - cv.location).to_track_quat('-Z', 'Y').to_euler()
    rend('32-rue-droite', RES, round(RES * 9 / 16))
    sc.camera = cam

if 'descente' in VUES:                                          # derrière les portiques, en haut de la descente, vers le bas
    bpy.ops.object.camera_add(location=(1.15, 15.75, TROTTOIR + 1.55))
    cv = bpy.context.object; cv.data.lens = 22; sc.camera = cv
    Pd = descente.config(DESCENTE)['P'] if DESCENTE != 'gris' else None          # (on vise le bas, 80 cm au-dessus du dernier plat)
    cible = Vector((0.0, Pd.y - 1.0, Pd.z + (2.6 if DESCENTE == 'D' else 0.8))) if Pd else Vector((0.0, 24.0, -2.6))   # (D : moins vers le sol de la rampe)
    cv.rotation_euler = (cible - cv.location).to_track_quat('-Z', 'Y').to_euler()
    rend('29-descente', RES, round(RES * 9 / 16))
    sc.camera = cam

if 'descente_bas' in VUES:                                      # en bas, tourné vers la sortie : les lumières remontent vers la rue
    yb = (Y_FIN_DESCENTE if DESCENTE != 'gris' else 30.0) - 1.0
    bpy.ops.object.camera_add(location=(1.5, yb + 0.4, -10.0))
    cv = bpy.context.object; cv.data.lens = 20; sc.camera = cv
    cv.location.z = (descente.config(DESCENTE)['P'].z if DESCENTE != 'gris' else -4.0) + 1.6      # 1,6 m au-dessus du dernier plat
    cv.rotation_euler = (Vector((-0.3, 16.0, 1.6)) - cv.location).to_track_quat('-Z', 'Y').to_euler()
    rend('30-descente-bas', RES, round(RES * 9 / 16))
    sc.camera = cam
    sc.camera = cam

def sous_terre(oui):
    """Les vues du quai : sous terre, ni ciel ni soleil (EEVEE laisse le ciel filtrer à travers le plafond) ; seules ses lampes."""
    bg.inputs['Strength'].default_value = 0.0 if oui else 0.6; soleil.data.energy = 0.0 if oui else 5.0
    b_ = bpy.data.objects.get('quai_brume')                       # la brume du quai (élément 6) : seulement sous terre
    if b_: b_.hide_render = not oui

if 'quai_reference' in VUES:                                     # le quai, par la caméra de la référence 16 (au-dessus de la voie)
    sc.camera = quai.camera_reference(); sous_terre(True)
    rend('40-quai-reference', RES, round(RES * 414 / 736))
    sc.camera = cam; sous_terre(False)

if 'quai_arrivee' in VUES:                                       # au pied de l'escalier : le quai s'ouvre, la voie à droite
    sc.camera = quai.camera_arrivee(); sous_terre(True)
    rend('41-quai-arrivee', RES, round(RES * 9 / 16))
    sc.camera = cam; sous_terre(False)

if 'quai_rame' in VUES:                                          # élément 7 : la rame à l'arrêt, de trois quarts avant
    sc.camera = quai.camera_rame(); sous_terre(True)
    rend('54-quai-rame', RES, round(RES * 9 / 16))
    sc.camera = cam; sous_terre(False)

if 'quai_rame_dedans' in VUES:                                   # élément 7 : dans la voiture de tête, vers la cabine
    sc.camera = quai.camera_rame_dedans(); sous_terre(True)
    rend('56-quai-rame-dedans', RES, round(RES * 9 / 16))
    sc.camera = cam; sous_terre(False)

if 'quai_rame_portes' in VUES:                                   # élément 7 : face à la porte du milieu, côté quai
    sc.camera = quai.camera_rame_portes(); sous_terre(True)
    rend('57-quai-rame-portes', RES, round(RES * 9 / 16))
    sc.camera = cam; sous_terre(False)

if 'quai_rame_entree' in VUES:                                   # élément 7 : la rame sort du tunnel du fond, ses phares dans la brume
    import quai_rame; quai_rame.placer(quai.LONG - 1.0)
    sc.camera = quai.camera_tunnel(); sous_terre(True)
    rend('55-quai-rame-entree', RES, round(RES * 9 / 16))
    sc.camera = cam; sous_terre(False); quai_rame.placer(quai_rame.ARRET)

for v_, nom_, cam_ in (('quai_mur', '42-quai-mur', 'camera_mur'), ('quai_bord', '43-quai-bord', 'camera_bord'),
                      ('quai_pilier', '44-quai-pilier', 'camera_pilier'), ('quai_plafond', '45-quai-plafond', 'camera_plafond'),
                      ('quai_voie', '46-quai-voie', 'camera_voie'), ('quai_tunnel', '47-quai-tunnel', 'camera_tunnel'),
                      ('quai_telephones', '48-quai-telephones', 'camera_telephones'), ('quai_bancs', '49-quai-bancs', 'camera_bancs'),
                      ('quai_tableau', '50-quai-tableau', 'camera_tableau'), ('quai_fond', '51-quai-fond', 'camera_fond'),
                      ('quai_grille', '52-quai-grille', 'camera_grille'),
                      ('quai_incendie', '53-quai-incendie', 'camera_incendie')):
    if v_ in VUES:                                               # élément 1 : le mur carrelé et le sol, de près
        sc.camera = getattr(quai, cam_)(); sous_terre(True)
        rend(nom_, RES, round(RES * 9 / 16))
        sc.camera = cam; sous_terre(False)

if SAVE:
    bpy.ops.wm.save_as_mainfile(filepath=SAVE)
