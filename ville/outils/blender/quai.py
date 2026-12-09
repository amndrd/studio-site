# La ville, le kit : le quai du métro (scène 5, référence 16), au pied de la descente D. Demandé le 09/12 : « cette image-là de
# référence est bien ce que j'imagine comme hall ; on change du chaleureux à une ambiance un peu plus mystérieuse ».
#
# Ce que mesure la référence (ville/scenes/5-quai-du-metro/mesures.md) : un quai latéral, un mur carrelé à gauche, une voie à
# droite ; la caméra flotte au-dessus de l'axe de la voie, à 1 m au-dessus du quai, tournée de 38° vers le mur, avec un champ
# de 90° (un jeu). Le quai fait 6,9 m du mur au bord ; une file de piliers à 2,4 m du bord, tous les 6,8 m, porte une poutre
# où courent les tubes ; entre le mur et la poutre, des caissons de plafond, une lampe dans chacun ; au-dessus de la voie, le
# noir. Au bout, à 17 m de la caméra : le mur du fond, une sortie fermée par une grille, une horloge, un panneau vert.
#
# Ici, le quai prolonge la descente : son mur de gauche continue, celui de droite s'arrête au pied de l'escalier, et le quai
# s'ouvre sur la voie (le train arrive du fond, par la droite, vers nous). 80 m de long, de quoi recevoir une rame de quatre
# voitures. gris : les volumes, pour caler la caméra et le plan ; les éléments viendront un par un.
#
# usage : import quai ; quai.quai('gris', coll) ; quai.camera_reference() ; quai.camera_arrivee()
import bpy, json, math
from mathutils import Vector
import descente, murs
from descente import Lot, XG, XD, XC

# ── les mesures (la référence, à la vraie échelle) ──
LARGEUR = 6.90          # du mur au bord du quai
BANDE = 0.35            # la bande du bord (la référence : une bande claire, chaude)
BORD_VOIE = 1.85        # du bord du quai à l'axe de la voie
QUAI_RAIL = 1.10        # le quai au-dessus du haut du rail
VOIE_MUR = 2.30         # de l'axe de la voie au mur d'en face
ECART = 1.435           # l'écartement des rails
LONG = 80.0             # la longueur du quai
PAS = 6.80              # les piliers : leur pas, le dernier à 3,20 m du mur du fond, à 2,37 m du bord
FIN_PILIER = 3.20
RETRAIT_PILIER = 2.37
H_POUTRE = 3.00         # le dessous de la poutre sur les piliers
H_TRAVERSE = 3.45       # le dessous des poutres en travers (les caissons entre elles)
H_PLAFOND = 4.47        # le plafond (celui du bas de la descente)
TUNNEL = 3.00           # la hauteur des tunnels de la voie, au-dessus du quai
FROID = (0.80, 0.92, 1.00)                         # les tubes fluorescents
PENOMBRE = (0.055, 0.080, 0.105)                   # la pénombre du quai (la descente : bleu nuit)
CAMERA_REF = dict(recul=17.0, hauteur=1.0, lacet=38.43, lens=18.0, decalage_y=11 / 736)

def geometrie():
    cf = descente.config('D'); P = cf['P']
    Y_FIN, Z = P.y, P.z
    XE = XG + LARGEUR; XT = XE + BORD_VOIE; XF = XT + VOIE_MUR; YE = Y_FIN + LONG; ZR = Z - QUAI_RAIL; XP = XE - RETRAIT_PILIER
    piliers = []
    y = YE - FIN_PILIER
    while y > Y_FIN + 1.0: piliers.append(y); y -= PAS
    return dict(Y_FIN=Y_FIN, Z=Z, XE=XE, XT=XT, XF=XF, YE=YE, ZR=ZR, XP=XP, piliers=sorted(piliers))

def mats_gris():
    mt = murs.materiau
    return dict(mur=mt('quai_gris_mur', (0.62, 0.62, 0.62), 0.8), sol=mt('quai_gris_sol', (0.50, 0.50, 0.50), 0.7),
                bord=mt('quai_gris_bord', (0.74, 0.74, 0.74), 0.7), beton=mt('quai_gris_beton', (0.40, 0.40, 0.40), 0.9),
                voie=mt('quai_gris_voie', (0.15, 0.15, 0.15), 0.9), rail=mt('quai_gris_rail', (0.38, 0.38, 0.38), 0.4),
                meuble=mt('quai_gris_meuble', (0.55, 0.55, 0.55), 0.6), fonce=mt('quai_gris_fonce', (0.08, 0.08, 0.08), 0.9),
                lampe=descente.emission('quai_lampe', FROID, 6.0), vert=descente.emission('quai_vert', (0.2, 1.0, 0.45), 3.0))

PUISSANCE = dict(tube=45.0, caisson=70.0)
GAIN = 0.30                                        # leur lumière dans le rendu animé : le quai clair au mur, la voie dans le noir          # (W, des lampes rectangulaires de Blender : les ombres des piliers, de la poutre)

def lampe(coll, nom, centre, long, larg, puissance, couleur=FROID, le_long_de_y=True):
    """Une vraie lampe (rectangulaire, vers le bas) : le rendu animé lit sa lumière directe, avec ses ombres (objets « reel »)."""
    d = bpy.data.lights.new(nom, 'AREA'); d.shape = 'RECTANGLE'; d.size = long; d.size_y = larg
    d.energy = puissance; d.color = couleur
    try: d.use_shadow = True
    except Exception: pass
    o = bpy.data.objects.new(nom, d); coll.objects.link(o); o.location = centre
    o.rotation_euler = (0, 0, math.pi / 2 if le_long_de_y else 0)
    return o

def quai(var, coll):
    g = geometrie(); Y_FIN, Z, XE, XT, XF, YE, ZR, XP = (g[k] for k in ('Y_FIN', 'Z', 'XE', 'XT', 'XF', 'YE', 'ZR', 'XP'))
    M = mats_gris(); L = Lot(); C = Lot()                           # C : le plafond (caché pour la vue du dessus)
    ZB = ZR - 0.32                                                   # le dessus de la dalle de la voie
    # le quai : la dalle, la bande du bord, la face sur la voie
    L.boite(M['sol'], XG, XE - BANDE, Y_FIN, YE, Z - 0.40, Z)
    L.boite(M['bord'], XE - BANDE, XE, Y_FIN, YE, Z - 0.40, Z)
    L.boite(M['beton'], XE - 0.60, XE, Y_FIN, YE, ZB, Z - 0.40)
    # la voie : la dalle, les traverses, les rails ; elle file dans les tunnels, 40 m de chaque côté
    y0v, y1v = Y_FIN - 40.0, YE + 40.0
    L.boite(M['voie'], XE, XF, y0v, y1v, ZB - 0.30, ZB)
    y = y0v + 0.3
    while y < y1v - 0.3:
        L.boite(M['voie'], XT - 1.20, XT + 1.20, y - 0.11, y + 0.11, ZB, ZR - 0.17); y += 0.60
    for s in (-1, 1):
        xr = XT + s * (ECART / 2 + 0.035)
        L.boite(M['rail'], xr - 0.035, xr + 0.035, y0v, y1v, ZR - 0.17, ZR)
    # les murs : le mur de gauche (il prolonge celui de la descente), sa corniche et ses gaines ; le mur d'en face, derrière la voie
    L.boite(M['mur'], XG - 0.30, XG, Y_FIN, YE, Z - 0.40, Z + H_PLAFOND)
    L.boite(M['mur'], XG, XG + 0.12, Y_FIN, YE, Z + 2.75, Z + 2.90)
    L.tube(M['beton'], [(XG + 0.10, Y_FIN, Z + 3.05), (XG + 0.10, YE, Z + 3.05)], 0.045)
    L.tube(M['beton'], [(XG + 0.22, Y_FIN, Z + 3.17), (XG + 0.22, YE, Z + 3.17)], 0.035)
    L.boite(M['beton'], XF, XF + 0.30, y0v, y1v, ZB - 0.30, Z + H_PLAFOND)
    # le bout côté escalier (y = Y_FIN) : le retour du mur de droite jusqu'au bord, le tunnel de la voie derrière
    L.boite(M['mur'], XD + 0.40, XE, Y_FIN - 0.30, Y_FIN, Z - 0.40, Z + H_PLAFOND)
    # le bout du quai (y = YE) : le mur du fond et sa sortie (3 m, fermée par une grille), le tunnel de la voie au-delà
    xs0, xs1, hs = XG + 1.20, XG + 4.20, 2.60
    for a, b, c, d in ((XG - 0.30, xs0, Z, Z + H_PLAFOND), (xs1, XE, Z, Z + H_PLAFOND), (xs0, xs1, Z + hs, Z + H_PLAFOND)):
        L.boite(M['mur'], a, b, YE, YE + 0.30, c, d)
    # derrière la grille : un vestibule et l'escalier qui remonte (12 marches), dans l'ombre
    L.boite(M['sol'], xs0, xs1, YE + 0.30, YE + 1.80, Z - 0.40, Z)
    for k in range(12):
        L.boite(M['sol'], xs0, xs1, YE + 1.80 + 0.30 * k, YE + 2.10 + 0.30 * k, Z - 0.40, Z + 0.16 * (k + 1))
    for a, b in ((xs0 - 0.30, xs0), (xs1, xs1 + 0.30)):
        L.boite(M['mur'], a, b, YE + 0.30, YE + 5.70, Z - 0.40, Z + 4.40)
    L.boite(M['mur'], xs0, xs1, YE + 5.70, YE + 6.00, Z - 0.40, Z + 4.40)
    L.boite(M['beton'], xs0 - 0.30, xs1 + 0.30, YE + 0.30, YE + 6.00, Z + 3.40, Z + 4.40)
    L.boite(M['meuble'], xs0 + 0.05, xs1 - 0.05, YE + 0.10, YE + 0.16, Z, Z + hs - 0.02)          # la grille (un volume)
    # les tunnels de la voie, aux deux bouts : le mur au-dessus de l'ouverture, la voûte, le mur côté quai, le fond noir
    for ya, yb, yp0, yp1 in ((y0v, Y_FIN - 0.30, Y_FIN - 0.30, Y_FIN), (YE + 0.30, y1v, YE, YE + 0.30)):
        L.boite(M['beton'], XE, XF, yp0, yp1, Z + TUNNEL, Z + H_PLAFOND)
        L.boite(M['beton'], XE - 0.30, XF + 0.30, ya, yb, Z + TUNNEL, Z + TUNNEL + 0.30)
        L.boite(M['beton'], XE - 0.30, XE, ya, yb, ZB - 0.30, Z + TUNNEL)
    L.boite(M['fonce'], XE, XF, y0v - 0.30, y0v, ZB - 0.30, Z + TUNNEL)
    L.boite(M['fonce'], XE, XF, y1v, y1v + 0.30, ZB - 0.30, Z + TUNNEL)
    # les piliers (acier enrobé, 36 cm), la poutre qui les porte, les poutres en travers (à chaque pilier), le plafond
    for yp in g['piliers']:
        L.boite(M['meuble'], XP - 0.18, XP + 0.18, yp - 0.18, yp + 0.18, Z, Z + H_POUTRE)
    C.boite(M['beton'], XP - 0.22, XP + 0.22, Y_FIN, YE, Z + H_POUTRE, Z + H_PLAFOND)
    traverses = [Y_FIN + 0.20] + g['piliers']
    for yt in traverses:
        for a, b in ((XG, XP - 0.22), (XP + 0.22, XF)):
            C.boite(M['beton'], a, b, yt - 0.20, yt + 0.20, Z + H_TRAVERSE, Z + H_PLAFOND)
    C.boite(M['beton'], XG - 0.30, XF + 0.30, Y_FIN, YE + 0.30, Z + H_PLAFOND, Z + H_PLAFOND + 0.30)
    # les lumières : sous la poutre, des réglettes à deux tubes (4 par travée) ; dans chaque caisson, une lampe suspendue
    bords = [Y_FIN + 0.40] + g['piliers'] + [YE]
    for a, b in zip(bords, bords[1:]):
        n = max(1, round((b - a) / 1.70)); pas = (b - a) / n
        for k in range(n):
            yc = a + pas * (k + 0.5)
            L.boite(M['beton'], XP - 0.09, XP + 0.09, yc - 0.64, yc + 0.64, Z + H_POUTRE - 0.07, Z + H_POUTRE)
            L.boite(M['lampe'], XP - 0.07, XP + 0.07, yc - 0.62, yc + 0.62, Z + H_POUTRE - 0.085, Z + H_POUTRE - 0.07)
            lampe(coll, f'quai_tube_{len(coll.objects)}', (XP, yc, Z + H_POUTRE - 0.09), 1.20, 0.12, PUISSANCE['tube'])
        xm, ym = (XG + XP) / 2, (a + b) / 2
        L.boite(M['beton'], xm - 0.16, xm + 0.16, ym - 0.66, ym + 0.66, Z + 3.30, Z + 3.38)
        L.boite(M['lampe'], xm - 0.13, xm + 0.13, ym - 0.62, ym + 0.62, Z + 3.285, Z + 3.30)
        for s in (-1, 1):
            L.tube(M['beton'], [(xm, ym + s * 0.5, Z + 3.38), (xm, ym + s * 0.5, Z + H_PLAFOND)], 0.008, 6)
        lampe(coll, f'quai_caisson_{len(coll.objects)}', (xm, ym, Z + 3.28), 1.20, 0.24, PUISSANCE['caisson'])
    # le mobilier de la référence (en volumes), à sa place depuis le bout du quai
    yr = YE - CAMERA_REF['recul']                                     # la caméra de la référence
    for yc in (yr + 1.92, yr + 2.71):                                 # deux téléphones au mur
        L.boite(M['meuble'], XG, XG + 0.18, yc - 0.17, yc + 0.17, Z + 0.60, Z + 1.85)
    L.boite(M['meuble'], XG + 0.05, XG + 0.85, yr + 4.57 - 0.50, yr + 4.57 + 0.50, Z, Z + 1.83)     # le distributeur
    L.boite(M['bord'], XG, XG + 0.05, yr + 6.53 - 0.90, yr + 6.53 + 0.90, Z + 1.20, Z + 2.30)      # le panneau d'affichage
    for yc, lg in ((yr + 8.25, 2.90), (yr + 12.7, 2.40)):              # deux bancs
        L.boite(M['meuble'], XG + 0.30, XG + 0.80, yc - lg / 2, yc + lg / 2, Z + 0.40, Z + 0.46)
        L.boite(M['meuble'], XG + 0.25, XG + 0.31, yc - lg / 2, yc + lg / 2, Z + 0.46, Z + 0.86)
        for s in (-1, 1):
            L.boite(M['meuble'], XG + 0.35, XG + 0.75, yc + s * (lg / 2 - 0.15) - 0.04, yc + s * (lg / 2 - 0.15) + 0.04, Z, Z + 0.40)
    L.boite(M['meuble'], XG + 0.33, XG + 0.63, yr + 2.84 - 0.20, yr + 2.84 + 0.20, Z, Z + 0.65)     # le panneau « sol glissant »
    xn = (XG + XP) / 2                                                 # le nom de la station, suspendu, face à la voie
    L.boite(M['fonce'], xn - 0.04, xn + 0.04, yr + 7.5 - 0.90, yr + 7.5 + 0.90, Z + 2.80, Z + 3.25)
    for s in (-1, 1):
        L.tube(M['beton'], [(xn, yr + 7.5 + s * 0.7, Z + 3.25), (xn, yr + 7.5 + s * 0.7, Z + H_PLAFOND)], 0.008, 6)
    L.boite(M['fonce'], XP - 1.10, XP + 0.50, yr + 10.0 - 0.06, yr + 10.0 + 0.06, Z + 2.60, Z + 2.98)   # le tableau des départs
    L.boite(M['bord'], XP - 1.75, XP - 1.25, yr + 13.2 - 0.04, yr + 13.2 + 0.04, Z + 2.55, Z + 3.05)   # l'horloge (un volume)
    L.boite(M['vert'], XE - 1.30, XE - 0.40, YE - 0.05, YE, Z + 2.55, Z + 2.78)                          # le panneau vert
    objs = L.objets(coll, f'quai_{var}') + C.objets(coll, f'quai_{var}_plafond')
    for o in coll.all_objects: o['abri'] = 1.0; o['reel'] = 1.0
    sc = bpy.context.scene
    sc['abri_gain_reel'] = GAIN                                      # (la lumière directe des lampes, ramenée à l'animé)
    sc['abri_ambiants'] = json.dumps([[Y_FIN - 3.0, [0.11, 0.14, 0.26]], [Y_FIN + 4.0, list(PENOMBRE)]])
    return g

def _camera(nom, loc, cible=None, lacet=None, lens=20.0, decalage_y=0.0):
    cam = bpy.data.objects.new(nom, bpy.data.cameras.new(nom)); bpy.context.scene.collection.objects.link(cam)
    cam.location = loc; cam.data.lens = lens; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
    cam.data.shift_y = decalage_y; cam.data.clip_start = 0.05; cam.data.clip_end = 300
    if lacet is not None: cam.rotation_euler = (math.radians(90), 0, math.radians(lacet))
    else: cam.rotation_euler = (Vector(cible) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return cam

def camera_reference():
    """La caméra de la référence 16 : au-dessus de l'axe de la voie, 1 m au-dessus du quai, 17 m avant le mur du fond, tournée
    de 38° de la voie vers le mur ; 90° de champ (18 mm) ; l'horizon 11 px sous le milieu (sur 414)."""
    g = geometrie(); c = CAMERA_REF
    return _camera('cam_quai_reference', (g['XT'], g['YE'] - c['recul'], g['Z'] + c['hauteur']), lacet=c['lacet'], lens=c['lens'],
                   decalage_y=c['decalage_y'])

def camera_arrivee():
    """Au pied de l'escalier, sur le dernier plat : le quai s'ouvre, la voie à droite, le fond au loin."""
    g = geometrie()
    return _camera('cam_quai_arrivee', (XC + 0.3, g['Y_FIN'] - 2.4, g['Z'] + 1.60), cible=(XC + 2.2, g['Y_FIN'] + 40.0, g['Z'] + 1.1), lens=20.0)
