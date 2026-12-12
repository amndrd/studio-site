# La ville, le kit : le mur du fond du quai du métro (scène 5, élément 5 ; recherche : ville/scenes/5-quai-du-metro/recherche/
# 5-le-mur-du-fond). Au bout du quai, à 17 m de la caméra de la référence : la baie de la sortie (3 m × 2,60 m) dans le mur
# carrelé, fermée par une grille ; derrière, un vestibule éclairé et l'escalier qui remonte vers la rue ; à droite de la baie,
# sur le trumeau, le matériel d'incendie ; le panneau vert de la sortie. La sortie est fermée (la station est en service :
# un avis renvoie vers la sortie A, au pied de l'escalier par où l'on arrive).
#   A  comme la référence : une grille extensible (des fers en U tous les 12 cm, des losanges de fers plats rivetés, deux
#      vantaux, un cadenas au milieu), peinte gris bleu, usée ; derrière, l'escalier monte vers la droite, le long du mur du
#      fond du vestibule (la main courante en biais de la référence) ; le caisson vert EXIT au mur ; un extincteur rouge sur
#      son étrier, sa plaque ; l'avis émaillé accroché à la grille ;
#   B  Tokyo : une grille roulante à tubes d'inox (des tubes en travers, des maillons en quinconce, deux coulisses, la lame
#      basse et ses serrures) ; derrière, un large escalier droit qui monte en s'éloignant, sa main courante au milieu, les
#      dalles d'éveil jaunes ; le panneau à diodes de la sortie suspendu ; l'armoire du dévidoir, le déclencheur d'alarme à
#      sa gauche (voir plus bas) ; l'avis plastifié des travaux ;
#   C  Hong Kong : une grille pliante de lames d'inox poli tournées de biais (deux vantaux, des biellettes en zigzag) ;
#      derrière, l'escalier monte vers la gauche ; au-dessus de la baie, le bandeau de la sortie (le carré vert 出 EXIT, la
#      lettre C, la destination) ; le dévidoir d'incendie dans son armoire rouge, le déclencheur, la sonnerie, un extincteur ;
#      l'avis sur un chevalet d'inox devant la grille.
# Les faces imprimées viennent de ville/textures/quai_fond/<variante>/ (ville/outils/quai_fond_faces.py).
# RETENU le 12/12 : B, Tokyo (« je choisis ce design-ci », sur l'essai de la vue du mur du fond) ; A et C restent dans le kit.
# Le panneau à diodes de B, caché par le pilier 12 dans cet essai, est avancé au-dessus du trumeau (XE − 1,45 ; YE − 0,55).
# Le 12/12, à la demande de l'utilisateur, le robinet d'incendie de B devient une armoire de dévidoir qui imite au plus près le
# modèle « Fire Hose Cabinet » de Sketchfab (payant, pas acheté ; armoire_devidoir, tout redessiné) : le caisson rouge usé, la
# porte et sa grande vitre aux coins arrondis dans son joint noir, le dévidoir à six rayons et son tuyau noir, la lance de
# laiton qui pend, le bras, la plaque FIRE HOSE REEL vissée devant le moyeu, la vanne de laiton à volant rouge en bas ; et le
# panneau de l'extincteur de Sketchfab (« Extinguisher-Information-Sign », VIS-All-3D, CC BY) au mur, s'il est téléchargé ; le
# bouton du tableau d'alarme devient un déclencheur manuel à la britannique (« UK Fire Alarm Button », CC BY-NC-ND, redessiné).
# Puis, à la demande de l'utilisateur : le tableau d'alarme et le coffre de l'extincteur s'en vont, le déclencheur reste seul au
# mur à gauche de l'armoire ; l'eau de l'armoire vient du mur de la station (par le fond, en bas à droite), monte, nourrit la
# vanne par un té et le dévidoir par l'arrière, jusqu'à son axe (elle sortait de la paroi droite de l'armoire, de nulle part ;
# le bras qui passait devant le dévidoir est retiré à la demande de l'utilisateur).
# Enfin, à droite de l'armoire, l'extincteur de Sketchfab (« Fire Extinguisher », Loïc, CC BY ; notre étiquette) sur un étrier
# d'acier (la plaque, la sangle derrière le corps), son panneau (« Extinguisher-Information-Sign ») au-dessus.
# usage : import quai_fond ; quai_fond.fond('A', coll, g, L, M_mur, cf_mur, dessous)   (depuis quai.quai(..., fond='A'))
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl
import armoire as ar
import descente, murs
import quai_mobilier as qm
import quai_modeles
from armoire import G4
from descente import Plan

FONDS = ('A', 'B', 'C')
TEXTURES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'quai_fond'))
FROID = (0.80, 0.92, 1.00)
BAIE = (1.20, 4.20, 2.60)          # la baie : de XG + 1,20 à XG + 4,20, haute de 2,60 m (le mur du fond : 30 cm d'épaisseur)
H_VESTIBULE = 2.90                 # le plafond du vestibule, derrière la baie
ECHAPPEE = 2.45                    # au-dessus de la ligne des nez, le plafond de l'escalier
PLINTHE = 0.12                     # la plinthe rampante, au-dessus des nez

def mt(nom, couleur, rough=0.5, metal=0.0, emit=0.0, sale=None, coulures=0.0, rouille=None):
    return cl.materiau('qf_' + nom, couleur, rough, metal, emit, sale=sale, coulures=coulures, rouille=rouille)

def imp(var, face, couleur, rough=0.45, metal=0.0, sale=None, emit=0.0):
    """Une face imprimée (l'image de ville/textures/quai_fond/<var>/<face>.png) ; emit : rétroéclairée."""
    avant, ar.TEXTURES = ar.TEXTURES, TEXTURES
    try: return ar.imprime(f'qf_{var}_{face}', var, face, couleur, rough, metal, sale=sale, emit=emit)
    finally: ar.TEXTURES = avant

def lampe(coll, nom, centre, taille, puissance, rot=(0.0, 0.0, 0.0), couleur=FROID, ombre=True):
    """Une vraie lampe rectangulaire (vers −z, tournée par rot) : le rendu animé lit sa lumière et ses ombres."""
    d = bpy.data.lights.new(nom, 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = taille
    d.energy = puissance; d.color = couleur
    try: d.use_shadow = ombre
    except Exception: pass
    o = bpy.data.objects.new(nom, d); coll.objects.link(o); o.location = centre; o.rotation_euler = rot
    return o

def mats(var):
    sale = ((0.16, 0.16, 0.15), 0.3)
    M = dict(plafond=mt('plafond', (0.47, 0.47, 0.46), 0.9, sale=((0.36, 0.36, 0.35), 0.3)),
             beton=mt('beton', (0.30, 0.30, 0.30), 0.9),
             plinthe=mt('plinthe', (0.10, 0.105, 0.11), 0.5, sale=((0.07, 0.07, 0.07), 0.3)),
             joue=mt('joue', (0.44, 0.45, 0.45), 0.8, sale=((0.30, 0.30, 0.30), 0.35)),
             podo=mt('podo', (0.85, 0.66, 0.04), 0.55, sale=((0.55, 0.43, 0.08), 0.3)))
    if var == 'A':
        M.update(marche=mt('A_marche', (0.36, 0.36, 0.36), 0.7, sale=((0.22, 0.22, 0.22), 0.4)),
                 nez=mt('A_nez', (0.20, 0.20, 0.21), 0.45, 0.6, rouille=((0.22, 0.14, 0.09), 0.1)),
                 rampe=mt('A_rampe', (0.14, 0.15, 0.16), 0.4, 0.6, sale=((0.10, 0.10, 0.10), 0.3)),
                 cadre=mt('A_cadre', (0.27, 0.31, 0.34), 0.5, 0.5, sale=((0.16, 0.16, 0.15), 0.4), rouille=((0.30, 0.17, 0.10), 0.03)),
                 grille=mt('A_grille', (0.33, 0.38, 0.42), 0.5, 0.5, sale=((0.20, 0.21, 0.21), 0.35), rouille=((0.34, 0.19, 0.11), 0.025)),
                 seuil=mt('A_seuil', (0.17, 0.17, 0.18), 0.45, 0.7, sale=sale, rouille=((0.25, 0.15, 0.09), 0.05)))
    elif var == 'B':
        inox = mt('B_inox', (0.66, 0.67, 0.68), 0.28, 1.0, sale=((0.40, 0.40, 0.40), 0.15))
        M.update(marche=mt('B_marche', (0.56, 0.56, 0.55), 0.5, sale=((0.40, 0.40, 0.39), 0.3)),
                 nez=mt('B_nez', (0.16, 0.16, 0.17), 0.6), rampe=inox, cadre=inox, grille=inox,
                 seuil=mt('B_seuil', (0.55, 0.56, 0.57), 0.35, 1.0, sale=sale))
    else:
        inox = mt('C_inox', (0.74, 0.75, 0.76), 0.16, 1.0, sale=((0.50, 0.50, 0.50), 0.1))
        M.update(marche=murs.granit('qf_C_granit'), nez=mt('C_nez', (0.60, 0.61, 0.62), 0.3, 1.0), rampe=inox, cadre=inox,
                 grille=inox, seuil=mt('C_seuil', (0.62, 0.63, 0.64), 0.3, 1.0, sale=sale))
    return M

# ── l'escalier : une volée droite dans son repère (u le long de la montée, 0 au premier nez ; v en travers ; z) ──
class Volee:
    """n contremarches de h, giron g ; les n − 1 marches, puis le palier jusqu'à u_fin. 'droit' : u vers +y depuis o, v = x ;
    'travers' : u vers sens·x depuis o, v = y."""
    def __init__(s, sorte, o, sens, n, h, g, u_fin, Z):
        s.sorte, s.o, s.sens, s.n, s.h, s.g, s.u_fin, s.Z = sorte, o, sens, n, h, g, u_fin, Z
        s.u_der = (n - 1) * g
        s.u_a = ((Z + H_VESTIBULE - ECHAPPEE - Z) / h - 1) * g                 # où le plafond quitte celui du vestibule
    def w(s, u, v, z):
        return (v, s.o + u, z) if s.sorte == 'droit' else (s.o + s.sens * u, v, z)
    def boite(s, L, m, u0, u1, v0, v1, z0, z1):
        a, b = s.w(u0, v0, z0), s.w(u1, v1, z1)
        L.boite(m, min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1]), z0, z1)
    def nez(s, u): return s.Z + s.h * (u / s.g + 1)
    def ligne(s, u): return min(max(s.nez(u), s.Z), s.Z + s.n * s.h)            # la ligne des nez, bornée au sol et au palier
    def dessus(s, u):
        if u < 0: return s.Z
        if u >= s.u_der - 1e-9: return s.Z + s.n * s.h
        return s.Z + s.h * (math.floor(u / s.g + 1e-9) + 1)
    def plafond(s, u): return max(s.Z + H_VESTIBULE, s.ligne(u) + ECHAPPEE)
    def coupures(s, a, b, plafond=False):
        us = {a, b, -s.g, s.u_der} | {k * s.g for k in range(s.n)} | ({s.u_a} if plafond else set())
        return sorted(u for u in us if a - 1e-9 <= u <= b + 1e-9)
    def avant(s):                                                              # la normale d'une contremarche (vers le bas)
        return (0, -1, 0) if s.sorte == 'droit' else (-s.sens, 0, 0)

def plan_u(V, P):
    """Le u d'un plan (le long d'une paroi parallèle à la montée) pour un u de la volée."""
    return lambda u: V.o + u if V.sorte == 'droit' else V.o + V.sens * u

def paroi_volee(L, V, P, ua, ub, M, Mm, cf, rng, joue=False):
    """Une paroi le long de la montée : la plinthe rampante (ou, du côté ouvert, la joue de béton de 15 cm), le carrelage au-dessus
    jusqu'au plafond, le mur derrière."""
    pu = plan_u(V, P); ep = 0.15 if joue else 0.012; m = M['joue'] if joue else M['plinthe']
    us = V.coupures(ua, ub)
    for a, b in zip(us, us[1:]):
        if b - a < 1e-6: continue
        bas = V.Z if joue else V.dessus((a + b) / 2)
        L.prisme(m, [P.pt(pu(a), bas), P.pt(pu(b), bas), P.pt(pu(b), V.ligne(b) + PLINTHE), P.pt(pu(a), V.ligne(a) + PLINTHE)],
                 Vector(P.n) * ep)
    if joue: return
    cle = V.coupures(ua, ub, plafond=True)
    bas = sorted((pu(u), V.ligne(u) + PLINTHE) for u in cle); haut = sorted((pu(u), V.plafond(u)) for u in cle)
    u0, u1 = bas[0][0], bas[-1][0]
    descente.paroi(L, P, u0, u1, bas, haut, Mm['carreau'], Mm['joint'], cf['W'], cf['H'], cf['j'], u0, V.Z, rng, k=0.03,
                   couleur=lambda u, z: Mm['autre'] if rng.random() < 0.012 else None)
    zt = max(z for _, z in haut) + 0.25
    a, b = P.pt(u0, V.Z - 0.40, 0.006), P.pt(u1, zt, 0.30)
    L.boite(M['beton'], min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1]), V.Z - 0.40, zt)

def paroi_droite(L, P, u0, u1, Z, zh, M, Mm, cf, rng):
    """Une paroi plate (sol horizontal à Z, plafond à zh) : la plinthe, le carrelage, le mur derrière."""
    L.prisme(M['plinthe'], [P.pt(u0, Z), P.pt(u1, Z), P.pt(u1, Z + PLINTHE), P.pt(u0, Z + PLINTHE)], Vector(P.n) * 0.012)
    descente.paroi(L, P, u0, u1, [(u0, Z + PLINTHE), (u1, Z + PLINTHE)], [(u0, zh), (u1, zh)], Mm['carreau'], Mm['joint'],
                   cf['W'], cf['H'], cf['j'], u0, Z, rng, k=0.03, couleur=lambda u, z: Mm['autre'] if rng.random() < 0.012 else None)
    a, b = P.pt(u0, Z - 0.40, 0.006), P.pt(u1, zh + 0.25, 0.30)
    L.boite(M['beton'], min(a[0], b[0]), max(a[0], b[0]), min(a[1], b[1]), max(a[1], b[1]), Z - 0.40, zh + 0.25)

def marches(L, V, va, vb, M):
    """Les marches et le palier (des blocs posés sur la dalle), leurs nez (une bande sur le giron, une sur la contremarche)."""
    V.boite(L, M['beton'], -0.30, V.u_fin, va, vb, V.Z - 0.40, V.Z - 0.004)
    for k in range(V.n - 1):
        V.boite(L, M['marche'], k * V.g, (k + 1) * V.g, va, vb, V.Z, V.Z + V.h * (k + 1))
    V.boite(L, M['marche'], V.u_der, V.u_fin, va, vb, V.Z, V.Z + V.n * V.h)
    a, b = va + 0.013, vb - 0.013
    for k in range(V.n):
        zt = V.Z + V.h * (k + 1); u = k * V.g
        L.face(M['nez'], [V.w(u, a, zt + 0.0005), V.w(u + 0.05, a, zt + 0.0005), V.w(u + 0.05, b, zt + 0.0005), V.w(u, b, zt + 0.0005)], (0, 0, 1))
        L.face(M['nez'], [V.w(u - 0.0005, a, zt - 0.035), V.w(u - 0.0005, b, zt - 0.035), V.w(u - 0.0005, b, zt), V.w(u - 0.0005, a, zt)], V.avant())

def plafond_volee(L, V, ua, ub, va, vb, M):
    us = V.coupures(ua, ub, plafond=True)
    for a, b in zip(us, us[1:]):
        if b - a < 1e-6: continue
        za, zb = V.plafond(a), V.plafond(b)
        L.prisme(M['plafond'], [V.w(a, va, za), V.w(b, va, zb), V.w(b, vb, zb), V.w(a, vb, za)], (0, 0, 0.25))

def main_courante(L, V, v, m, z_haut=0.85, pas=1.2, cote=None, dessous=None):
    """Une main courante parallèle aux nez (prolongée de 30 cm en haut et en bas) ; ses consoles au mur (cote : la face du mur,
    en v), ou ses poteaux sur la joue (dessous(u) : le dessus de ce qui la porte)."""
    r = 0.021
    zb, zh = V.nez(0) + z_haut, V.nez(V.u_der) + z_haut
    pts = [V.w(-0.30, v, zb), V.w(0.0, v, zb), V.w(V.u_der, v, zh), V.w(V.u_der + 0.30, v, zh)]
    L.tube(m, pts, r, 12)
    def z_rail(u): return zb if u <= 0 else (zh if u >= V.u_der else V.nez(u) + z_haut)
    us = [-0.15] + [0.15 + pas * k for k in range(int(V.u_der / pas) + 1)] + [V.u_der + 0.15]
    for u in us:
        zr = z_rail(u)
        if cote is not None:                                        # la console : la rosace au mur, le bras, le support
            L.tube(m, [V.w(u, cote, zr - 0.075), V.w(u, cote + (v - cote) * 0.12, zr - 0.075)], 0.028, 12)
            L.tube(m, [V.w(u, cote + (v - cote) * 0.12, zr - 0.075), V.w(u, v, zr - 0.075), V.w(u, v, zr - r)], 0.007, 8)
        else:
            L.tube(m, [V.w(u, v, dessous(u)), V.w(u, v, zr - r)], 0.017, 10)

def escalier(var, L, coll, g, M, Mm, cf, rng):
    """Le vestibule derrière la baie, l'escalier, leurs plafonds et leurs lampes. Rend ce qu'il faut savoir pour la suite."""
    XG, Z, YE = g['XG'], g['Z'], g['YE']
    xs0, xs1 = XG + BAIE[0], XG + BAIE[1]; xc = (xs0 + xs1) / 2; y1 = YE + 0.30
    Mdal = Mm
    if var == 'B':                                                   # ── droit : l'escalier monte en s'éloignant
        y0 = YE + 2.10
        V = Volee('droit', y0, 1, 18, 0.16, 0.30, 6.90, Z)
        descente.dallage(L, Mdal['dalle'], Mdal['dalle_joint'], xs0, xs1, y1, y0 - 0.60, Z, Z, cf['pas'], 0.005, rng, k=0.05, ox=xs0, oy=y1)
        L.boite(M['beton'], xs0, xs1, y1, y0, Z - 0.40, Z - 0.004)
        for k in range(10):                                           # les dalles d'éveil jaunes, en bas et en haut
            descente.podo(L, M['podo'], xs0 + 0.30 * k, y0 - 0.60, lambda y: Z, 'plots')
            descente.podo(L, M['podo'], xs0 + 0.30 * k, y0 - 0.30, lambda y: Z, 'plots')
            zt = Z + V.n * V.h
            descente.podo(L, M['podo'], xs0 + 0.30 * k, y0 + V.u_der + 0.30, lambda y: zt, 'plots')
        marches(L, V, xs0, xs1, M)
        for P, cote, v in ((Plan('G', xs0), xs0, xs0 + 0.065), (Plan('D', xs1), xs1, xs1 - 0.065)):
            paroi_volee(L, V, P, y1 - y0, V.u_fin, M, Mm, cf, rng)
            main_courante(L, V, v, M['rampe'], cote=cote)
        main_courante(L, V, xc, M['rampe'], z_haut=0.85, pas=0.9, dessous=V.dessus)                 # la main courante du milieu
        paroi_droite(L, Plan('F', y0 + V.u_fin), xs0, xs1, Z + V.n * V.h, V.plafond(V.u_fin), M, Mm, cf, rng)
        plafond_volee(L, V, y1 - y0, V.u_fin, xs0, xs1, M)
        for k, u in enumerate((y1 - y0 + 0.90, 1.6, 3.4, V.u_der + 0.9)):
            reglette(L, coll, f'qf_lampe_{k}', V.w(u, xc, V.plafond(u)), (0, 1, 0), pente_en(V, u), 1.25)
        return dict(fond=y0 + V.u_fin)
    # ── en travers : derrière le vestibule, l'escalier monte le long de son mur du fond (A vers la droite, C vers la gauche)
    s = 1 if var == 'A' else -1
    vf, vb = YE + 1.90, YE + 3.40                                     # la bande de l'escalier (le vestibule devant)
    x0 = xs0 + 0.80 if s > 0 else xs1 - 0.80
    V = Volee('travers', x0, s, 14, 0.165, 0.30, 4.30, Z)
    xa = xs0 if s > 0 else xs1                                        # le mur du départ (la bande et le vestibule)
    xf = x0 + s * V.u_fin                                             # le mur du palier
    descente.dallage(L, Mdal['dalle'], Mdal['dalle_joint'], xs0, xs1, y1, vf, Z, Z, cf['pas'], 0.005, rng, k=0.05, ox=xs0, oy=y1)
    descente.dallage(L, Mdal['dalle'], Mdal['dalle_joint'], min(xa, x0), max(xa, x0), vf, vb, Z, Z, cf['pas'], 0.005, rng, k=0.05, ox=xs0, oy=y1)
    L.boite(M['beton'], xs0, xs1, y1, vf, Z - 0.40, Z - 0.004)
    marches(L, V, vf + 0.15, vb, M)
    # la joue (côté vestibule), sa rampe ; le mur du fond de la bande, sa main courante
    paroi_volee(L, V, Plan('R', vf), -V.g, V.u_fin, M, Mm, cf, rng, joue=True)
    main_courante(L, V, vf + 0.075, M['rampe'], z_haut=0.90, pas=0.9, dessous=lambda u: V.ligne(u) + PLINTHE)
    paroi_volee(L, V, Plan('F', vb), -abs(x0 - xa), V.u_fin, M, Mm, cf, rng)
    main_courante(L, V, vb - 0.065, M['rampe'], cote=vb)
    # les parois du vestibule et de la bande : au départ (x = xa), de l'autre côté (jusqu'à la bande), le mur du palier
    zh = Z + H_VESTIBULE
    paroi_droite(L, Plan('G' if s > 0 else 'D', xa), y1, vb, Z, zh, M, Mm, cf, rng)
    xo = xs1 if s > 0 else xs0
    paroi_droite(L, Plan('D' if s > 0 else 'G', xo), y1, vf, Z, zh, M, Mm, cf, rng)
    xm0, xm1 = (xo + 0.30, xf + 0.30) if s > 0 else (xf - 0.30, xo - 0.30)          # (le mur du vestibule tient ses 30 premiers cm)
    L.boite(M['beton'], xm0, xm1, vf - 0.30, vf, Z - 0.40, V.plafond(V.u_fin) + 0.25)
    paroi_droite(L, Plan('D' if s > 0 else 'G', xf), vf, vb, Z + V.n * V.h, V.plafond(V.u_fin), M, Mm, cf, rng)
    # les plafonds : le vestibule, la bande (et la retombée entre les deux, au-dessus de la joue)
    L.boite(M['plafond'], xs0, xs1, y1, vf, zh, zh + 0.25)
    plafond_volee(L, V, -abs(x0 - xa), V.u_fin, vf, vb, M)
    uo = abs(xo - x0)
    for a, b in zip(V.coupures(V.u_a, uo, plafond=True), V.coupures(V.u_a, uo, plafond=True)[1:]):
        L.face(M['plafond'], [V.w(a, vf, zh), V.w(b, vf, zh), V.w(b, vf, V.plafond(b)), V.w(a, vf, V.plafond(a))], (0, -1, 0))
    reglette(L, coll, 'qf_lampe_0', (xc, (y1 + vf) / 2, zh), (0, 1, 0), 0.0, 1.25)
    for k, u in enumerate((0.9, 2.4, V.u_der + 0.2)):
        reglette(L, coll, f'qf_lampe_{k + 1}', V.w(u, (vf + vb) / 2, V.plafond(u)), (s, 0, 0), pente_en(V, u), 1.25)
    return dict(fond=vb)

def pente_en(V, u):
    """La pente du plafond de la volée en u (0 sur les plats : le vestibule, le palier)."""
    return math.atan(V.h / V.g) if V.u_a + 0.1 < u < V.u_der - 0.1 else 0.0

def reglette(L, coll, nom, c, d_pente, pente, long):
    """Une réglette à deux tubes, en travers de d_pente, contre un plafond qui monte de `pente` vers d_pente ; sa vraie lampe."""
    c = Vector(c); d = Vector(d_pente)
    sp = d * math.cos(pente) + Vector((0, 0, 1)) * math.sin(pente)               # le long de la pente
    nb = Vector((0, 0, -1)) * math.cos(pente) + d * math.sin(pente)              # vers le bas, perpendiculaire au plafond
    ax = d.cross(Vector((0, 0, 1))).normalized()                                 # le long de la réglette
    M = mats_reglette()
    pts = [c + ax * (-long / 2) + sp * (-0.07), c + ax * (long / 2) + sp * (-0.07), c + ax * (long / 2) + sp * 0.07, c + ax * (-long / 2) + sp * 0.07]
    L.prisme(M['reglette'], [tuple(q) for q in pts], tuple(nb * 0.055))
    for o in (-0.035, 0.035):
        L.tube(M['tube'], [tuple(c + ax * (-long / 2 + 0.04) + sp * o + nb * 0.068), tuple(c + ax * (long / 2 - 0.04) + sp * o + nb * 0.068)], 0.013, 10)
    o = lampe(coll, nom, tuple(c + nb * 0.10), (long - 0.10, 0.12), 70.0)
    zl = -nb; yl = zl.cross(ax)
    o.rotation_euler = Matrix((ax, yl, zl)).transposed().to_euler()

_MR = {}
def mats_reglette():
    if not _MR:
        _MR.update(reglette=mt('reglette', (0.78, 0.79, 0.80), 0.4), tube=descente.emission('qf_tube', FROID, 7.0))
    return _MR

# ── la baie : son cadre d'acier, le seuil ──
def baie(var, g, M, G):
    XG, Z, YE = g['XG'], g['Z'], g['YE']
    xs0, xs1, hs = XG + BAIE[0], XG + BAIE[1], BAIE[2]
    m = M['cadre']
    G.boite(m, xs0, xs0 + 0.004, YE - 0.007, YE + 0.30, Z, Z + hs - 0.004)                     # les tableaux
    G.boite(m, xs1 - 0.004, xs1, YE - 0.007, YE + 0.30, Z, Z + hs - 0.004)
    G.boite(m, xs0, xs1, YE - 0.007, YE + 0.30, Z + hs - 0.004, Z + hs)                         # la sous-face du linteau
    G.boite(m, xs0 - 0.06, xs0, YE - 0.007, YE - 0.001, Z, Z + hs)                              # le chambranle sur le carrelage
    G.boite(m, xs1, xs1 + 0.06, YE - 0.007, YE - 0.001, Z, Z + hs)
    G.boite(m, xs0 - 0.06, xs1 + 0.06, YE - 0.007, YE - 0.001, Z + hs, Z + hs + 0.06)
    G.boite(M['beton'], xs0 + 0.004, xs1 - 0.004, YE, YE + 0.30, Z - 0.40, Z - 0.012)           # le seuil : la dalle, la tôle
    G.boite(M['seuil'], xs0 + 0.004, xs1 - 0.004, YE, YE + 0.30, Z - 0.012, Z)

# ── A : la grille extensible ──
def grille_A(g, M, G, Gr, L):
    XG, Z, YE = g['XG'], g['Z'], g['YE']
    xs0, xs1, hs = XG + BAIE[0], XG + BAIE[1], BAIE[2]; xc = (xs0 + xs1) / 2; m = M['grille']
    zr = Z + hs - 0.004                                               # le dessous du linteau
    G.boite(m, xs0 + 0.004, xs1 - 0.004, YE + 0.085, YE + 0.155, zr - 0.012, zr)                    # le rail haut (en U)
    for y in ((YE + 0.085, YE + 0.091), (YE + 0.149, YE + 0.155)):
        G.boite(m, xs0 + 0.004, xs1 - 0.004, y[0], y[1], zr - 0.080, zr - 0.012)
    G.boite(M['seuil'], xs0 + 0.004, xs1 - 0.004, YE + 0.100, YE + 0.140, Z, Z + 0.004)              # le rail bas
    zb, zh = Z + 0.012, zr - 0.086                                     # les fers en U : du rail bas au rail haut (5 mm de jeu)
    T = 6; l0, l1 = Z + 0.12, zh - 0.10; t = (l1 - l0) / T
    for a, b in ((xs0 + 0.004, xc - 0.003), (xc + 0.003, xs1 - 0.004)):                             # les deux vantaux
        G.boite(m, a, a + 0.042, YE + 0.105, YE + 0.135, zb, zh)                     # les montants (fixe au tableau, de serrure
        G.boite(m, b - 0.042, b, YE + 0.105, YE + 0.135, zb, zh)                     # au milieu)
        p0, p1 = a + 0.052 + 0.010, b - 0.052 - 0.010
        N = 11; p = (p1 - p0) / N; xs = [p0 + p * i for i in range(N + 1)]
        for x in xs:
            G.boite(m, x - 0.010, x + 0.010, YE + 0.110, YE + 0.130, zb, zh)
            G.boite(m, x - 0.006, x + 0.006, YE + 0.115, YE + 0.125, zh, zh + 0.005)                 # le galet sous le rail
        # les fers plats : les montants en biais (devant) et les descendants (derrière eux), d'un bord à l'autre du vantail
        def fer(i0, k0, di, dk, couche):
            i1, k1 = i0, k0
            while 0 <= i1 + 1 <= N and 0 <= k1 + dk <= T: i1 += 1; k1 += dk
            if i1 == i0: return
            A_ = Vector((xs[i0], 0, l0 + t * k0)); B_ = Vector((xs[i1], 0, l0 + t * k1)); d = (B_ - A_).normalized() * 0.008
            y = YE + (0.108 if couche == 1 else 0.1045)
            G.barre(m, (A_ - d) + Vector((0, y, 0)), (B_ + d) + Vector((0, y, 0)), 0.016, 0.003, (0, 1, 0))
        for i in range(N): fer(i, 0, 1, 1, 1); fer(i, T, 1, -1, 2)
        for k in range(1, T): fer(0, k, 1, 1, 1); fer(0, k, 1, -1, 2)
        for i in range(N + 1):                                         # les rivets : aux fers en U et aux croisements
            for k in range(T + 1):
                Gr.cyl(m, (xs[i], YE + 0.1030, l0 + t * k), (xs[i], YE + 0.0995, l0 + t * k), 0.0055, 8)
                if i < N and k < T:
                    Gr.cyl(m, (xs[i] + p / 2, YE + 0.1030, l0 + t * (k + 0.5)), (xs[i] + p / 2, YE + 0.0995, l0 + t * (k + 0.5)), 0.0055, 8)
    # le moraillon et le cadenas, au milieu, à 1,05 m
    zc = Z + 1.05
    for s in (-1, 1):
        x0, x1 = sorted((xc + s * 0.003, xc + s * 0.009))
        G.boite(m, x0, x1, YE + 0.085, YE + 0.105, zc - 0.022, zc + 0.022)
        G.boite(m, x0, x1, YE + 0.066, YE + 0.085, zc - 0.022, zc - 0.007)
        G.boite(m, x0, x1, YE + 0.066, YE + 0.085, zc + 0.007, zc + 0.022)
    laiton = mt('laiton', (0.55, 0.40, 0.16), 0.35, 1.0, sale=((0.25, 0.2, 0.1), 0.3)); acier = mt('anse', (0.6, 0.6, 0.6), 0.3, 1.0)
    G.boite(laiton, xc - 0.025, xc + 0.025, YE + 0.062, YE + 0.088, zc - 0.095, zc - 0.045)
    L.tube(acier, [(xc - 0.018, YE + 0.075, zc - 0.046), (xc - 0.018, YE + 0.075, zc - 0.008), (xc - 0.012, YE + 0.075, zc),
                   (xc + 0.012, YE + 0.075, zc), (xc + 0.018, YE + 0.075, zc - 0.008), (xc + 0.018, YE + 0.075, zc - 0.046)], 0.0045, 10)

# ── B : la grille roulante à tubes ──
def grille_B(g, M, G, Gr, L):
    XG, Z, YE = g['XG'], g['Z'], g['YE']
    xs0, xs1, hs = XG + BAIE[0], XG + BAIE[1], BAIE[2]; xc = (xs0 + xs1) / 2; m = M['grille']
    for xa, s in ((xs0 + 0.004, 1), (xs1 - 0.004, -1)):                # les coulisses (en U) dans les tableaux
        x0, x1 = sorted((xa, xa + s * 0.004)); G.boite(m, x0, x1, YE + 0.090, YE + 0.170, Z, Z + hs - 0.004)
        x0, x1 = sorted((xa + s * 0.004, xa + s * 0.064))
        G.boite(m, x0, x1, YE + 0.090, YE + 0.096, Z, Z + hs - 0.004); G.boite(m, x0, x1, YE + 0.164, YE + 0.170, Z, Z + hs - 0.004)
    xa, xb = xs0 + 0.034, xs1 - 0.034
    zs = [Z + 0.115 + 0.10 * k for k in range(25) if Z + 0.115 + 0.10 * k < Z + hs - 0.02]
    for z in zs: Gr.cyl(m, (xa, YE + 0.130, z), (xb, YE + 0.130, z), 0.0095, 12)
    for k, (za, zb) in enumerate(zip(zs, zs[1:])):                      # les maillons, en quinconce, devant les tubes
        x = xa + 0.10 + (0.15 if k % 2 else 0.0)
        while x < xb - 0.08:
            G.boite(m, x - 0.015, x + 0.015, YE + 0.1170, YE + 0.1200, za - 0.012, zb + 0.012); x += 0.30
    x = xa + 0.25
    while x < xb - 0.08:                                                  # la lame basse tient au premier tube
        G.boite(m, x - 0.015, x + 0.015, YE + 0.1170, YE + 0.1200, Z + 0.075, zs[0] + 0.012); x += 0.30
    G.boite(m, xa, xb, YE + 0.112, YE + 0.148, Z + 0.012, Z + 0.075)                                   # la lame basse
    G.boite(mt('joint_noir', (0.03, 0.03, 0.03), 0.8), xa, xb, YE + 0.115, YE + 0.145, Z, Z + 0.012)
    for x in (xc - 0.9, xc + 0.9):                                        # ses serrures, ses poignées
        Gr.cyl(m, (x, YE + 0.112, Z + 0.045), (x, YE + 0.106, Z + 0.045), 0.014, 16)
        G.boite(m, x + 0.06, x + 0.18, YE + 0.096, YE + 0.112, Z + 0.035, Z + 0.055)

# ── C : la grille pliante à lames ──
def grille_C(g, M, G, Gr, L):
    XG, Z, YE = g['XG'], g['Z'], g['YE']
    xs0, xs1, hs = XG + BAIE[0], XG + BAIE[1], BAIE[2]; xc = (xs0 + xs1) / 2; m = M['grille']
    zr = Z + hs - 0.004
    G.boite(m, xs0 + 0.004, xs1 - 0.004, YE + 0.080, YE + 0.180, zr - 0.060, zr)                       # le rail haut
    G.boite(M['seuil'], xs0 + 0.004, xs1 - 0.004, YE + 0.120, YE + 0.140, Z, Z + 0.003)                 # la rainure
    zb, zh = Z + 0.010, zr - 0.066
    ang = math.radians(52); d = Vector((math.cos(ang), math.sin(ang), 0)); n = Vector((-d.y, d.x, 0))
    for a, b in ((xs0 + 0.004, xc - 0.003), (xc + 0.003, xs1 - 0.004)):
        mf = a if a < xc else b - 0.040; G.boite(m, mf, mf + 0.040, YE + 0.110, YE + 0.150, zb, zh)      # le montant fixe
        ms = b - 0.050 if a < xc else a; G.boite(m, ms, ms + 0.050, YE + 0.105, YE + 0.155, zb, zh)      # le montant de serrure
        p0, p1 = (a + 0.080, b - 0.090) if a < xc else (a + 0.090, b - 0.080)
        N = 11; p = (p1 - p0) / (N - 1); cs = [Vector((p0 + p * i, YE + 0.130, 0)) for i in range(N)]
        for c in cs:                                                    # les lames de biais, de 6 cm
            G.barre(m, (c.x, c.y, zb), (c.x, c.y, zh), 0.060, 0.006, tuple(n))
        for z in (Z + 0.35, Z + 1.25, Z + 2.15):                         # les biellettes en zigzag, d'une lame à l'autre
            for c0, c1 in zip(cs, cs[1:]):
                A_ = c0 + d * 0.0315; B_ = c1 - d * 0.0315
                u = (B_ - A_).normalized(); nn = Vector((-u.y, u.x, 0))
                G.barre(m, (A_.x, A_.y, z), (B_.x, B_.y, z), 0.024, 0.004, tuple(nn))
    zc = Z + 1.05                                                         # la serrure : un boîtier sur le montant de gauche
    G.boite(m, xc - 0.050, xc - 0.003, YE + 0.090, YE + 0.105, zc - 0.10, zc + 0.10)
    Gr.cyl(mt('C_cylindre', (0.75, 0.62, 0.30), 0.3, 1.0), (xc - 0.026, YE + 0.090, zc + 0.04), (xc - 0.026, YE + 0.086, zc + 0.04), 0.011, 16)

# ── les panneaux de la sortie ──
def sortie(var, coll, g, dessous):
    XG, Z, YE, XE = g['XG'], g['Z'], g['YE'], g['XE']
    if var == 'A':                                                        # le caisson au mur, là où la référence a son vert
        x0, x1 = XE - 1.31, XE - 0.39
        m = qm.Meuble(coll, 'qf_sortie_A', ((x0 + x1) / 2, YE, Z)); G, F = m.G, m.F; w = (x1 - x0) / 2
        alu = mt('alu', (0.20, 0.21, 0.22), 0.4, 0.8)
        G.boite(alu, -w, w, -0.10, -0.002, 2.50, 2.76)
        F.avant(imp('A', 'sortie', (0.05, 0.62, 0.36), 0.35, emit=2.2), -w + 0.01, w - 0.01, 2.515, 2.745, -0.1005)
        m.tube(alu, [(w - 0.12, -0.03, 2.76), (w - 0.12, -0.03, dessous(XE - 0.51, YE - 0.03) - Z)], 0.012, lisse=False)
        m.fin()
    elif var == 'B':                                                      # le panneau à diodes, suspendu, à double face
        x, y = XE - 1.45, YE - 0.55                                   # (au-dessus du trumeau : hors de l'ombre du pilier)
        m = qm.Meuble(coll, 'qf_sortie_B', (x, y, Z)); G, P, F = m.G, m.P, m.F
        cadre = mt('B_cadre_led', (0.85, 0.86, 0.86), 0.35, 0.3)
        G.boite(cadre, -0.32, 0.32, -0.016, 0.016, 2.40, 2.64)
        face = imp('B', 'sortie', (0.05, 0.62, 0.36), 0.3, emit=2.6)
        F.avant(face, -0.30, 0.30, 2.42, 2.62, -0.0165); F.arriere(face, -0.30, 0.30, 2.42, 2.62, 0.0165)
        for xx in (-0.22, 0.22):
            zh = dessous(x + xx, y) - Z
            P.cyl(cadre, (xx, 0, 2.64), (xx, 0, zh), 0.005, 10)
            P.boite(cadre, xx - 0.03, xx + 0.03, -0.03, 0.03, zh - 0.008, zh)
        m.fin()
    else:                                                                 # le bandeau au-dessus de la baie
        xs0, xs1 = XG + BAIE[0], XG + BAIE[1]
        m = qm.Meuble(coll, 'qf_sortie_C', ((xs0 + xs1) / 2, YE, Z)); G, F = m.G, m.F; w = (xs1 - xs0) / 2
        noir = mt('C_bandeau', (0.06, 0.065, 0.07), 0.4, 0.3)
        G.boite(noir, -w, w, -0.12, -0.002, 2.68, 2.98)
        F.avant(imp('C', 'sortie', (0.08, 0.08, 0.09), 0.35, emit=1.6), -w + 0.005, w - 0.005, 2.685, 2.975, -0.1205)
        m.fin()

# ── le matériel d'incendie, sur le trumeau à droite de la baie ──
def extincteur(m, var, x, z0, y_axe=-0.095):
    """Un extincteur de 6 kg (le corps rouge, son dôme, la tête, les leviers, le manomètre, le tuyau, la lance, l'étiquette)."""
    G, P, F = m.G, m.P, m.F
    rouge = mt('extincteur', (0.62, 0.04, 0.03), 0.32, sale=((0.35, 0.05, 0.04), 0.15)); noir = mt('noir', (0.03, 0.03, 0.03), 0.5)
    tete = mt('tete', (0.12, 0.12, 0.12), 0.35, 0.8)
    G.tour(rouge, (x, y_axe, z0), (0, 0, 1), [(0.0, 0.0), (0.071, 0.0), (0.075, 0.006), (0.075, 0.44), (0.066, 0.48), (0.045, 0.50),
                                              (0.022, 0.505), (0.0, 0.505)], n=32)
    P.cyl(tete, (x, y_axe, z0 + 0.505), (x, y_axe, z0 + 0.56), 0.022, 16)
    P.barre(noir, (x, y_axe + 0.02, z0 + 0.565), (x, y_axe - 0.095, z0 + 0.585), 0.024, 0.006, (0, 0, 1))      # le levier
    P.barre(noir, (x, y_axe - 0.022, z0 + 0.548), (x, y_axe - 0.090, z0 + 0.543), 0.024, 0.006, (0, 0, 1))      # la poignée
    P.cyl(tete, (x, y_axe - 0.022, z0 + 0.522), (x, y_axe - 0.030, z0 + 0.522), 0.012, 16)                     # le manomètre
    P.cyl(mt('cadran', (0.9, 0.9, 0.88), 0.4), (x, y_axe - 0.030, z0 + 0.522), (x, y_axe - 0.031, z0 + 0.522), 0.0095, 16)
    m.tube(noir, [(x + 0.020, y_axe, z0 + 0.535), (x + 0.068, y_axe - 0.01, z0 + 0.515), (x + 0.096, y_axe - 0.012, z0 + 0.42),
                  (x + 0.096, y_axe - 0.012, z0 + 0.24)], 0.009)
    P.cyl(noir, (x + 0.096, y_axe - 0.012, z0 + 0.24), (x + 0.096, y_axe - 0.012, z0 + 0.17), 0.012, 12)
    # l'étiquette, collée sur le devant du corps (± 55°)
    et = imp(var, 'extincteur', (0.95, 0.94, 0.9), 0.4); r = 0.0755; k = 12
    for j in range(k):
        a0, a1 = math.radians(-55 + 110 * j / k), math.radians(-55 + 110 * (j + 1) / k)
        p = lambda a, z: (x + r * math.sin(a), y_axe - r * math.cos(a), z)
        F.quad(et, [p(a0, z0 + 0.13), p(a1, z0 + 0.13), p(a1, z0 + 0.37), p(a0, z0 + 0.37)],
               ((j / k, 0), ((j + 1) / k, 0), ((j + 1) / k, 1), (j / k, 1)))

def incendie(var, coll, g):
    XG, Z, YE = g['XG'], g['Z'], g['YE']
    xs1 = XG + BAIE[1]
    if var == 'A':                                                        # l'extincteur sur son étrier, sa plaque au-dessus
        x = xs1 + 0.55
        m = qm.Meuble(coll, 'qf_incendie_A', (x, YE, Z)); G, P, F = m.G, m.P, m.F
        fer = mt('etrier', (0.10, 0.10, 0.10), 0.5, 0.6)
        G.boite(fer, -0.04, 0.04, -0.006, -0.001, 0.70, 0.86)
        P.boite(fer, -0.012, 0.012, -0.014, -0.006, 0.78, 0.81)
        P.anneau(fer, (0, -0.095, 0), (0, 0, 1), 0.0755, 0.081, 0.78, 0.81, n=32)
        extincteur(m, 'A', 0.0, 0.40)
        plaque = imp('A', 'plaque_extincteur', (0.62, 0.05, 0.04), 0.4)
        G.boite(plaque, -0.15, 0.15, -0.004, -0.001, 1.30, 1.45)
        F.avant(plaque, -0.15, 0.15, 1.30, 1.45, -0.0042)
        m.fin()
    elif var == 'B':                                                      # l'armoire du dévidoir, le déclencheur à sa gauche
        x = xs1 + 0.70
        m = qm.Meuble(coll, 'qf_incendie_B', (x, YE, Z)); G, P, F = m.G, m.P, m.F
        rouge = mt('B_rouge', (0.60, 0.05, 0.035), 0.4, sale=((0.32, 0.05, 0.04), 0.2))
        vitre = armoire_devidoir(coll, m, rouge)
        declencheur(m, -0.51, 1.40, -0.001)                               # au mur, entre le chambranle et l'armoire, à 1,40 m
        m.fin()
        for o in vitre.objets(coll, 'qf_incendie_B_vitre', parent=m.racine, biseau=0.0): o.visible_shadow = False   # (la lumière entre)
        if quai_modeles.present('extincteur'):                            # l'extincteur de Sketchfab, au mur à droite de l'armoire,
            xe, z0e, h = 0.64, 0.40, 0.58                                 # sur son étrier ; son panneau au-dessus
            r = quai_modeles.R_EXTINCTEUR * h; ye = -0.030 - r
            quai_modeles.extincteur(coll, m.racine, xe, ye, z0e, h)
            et = qm.Meuble(coll, 'qf_etrier_B', (x, YE, Z)); fer = mt('etrier', (0.10, 0.10, 0.10), 0.5, 0.6)
            et.G.boite(fer, xe - 0.030, xe + 0.030, -0.006, -0.001, z0e + 0.28, z0e + 0.50)          # la plaque au mur
            zs = z0e + 0.36; R = r + 0.0035                                                           # la sangle, derrière le corps
            arc = [Vector((xe + R * math.cos(math.radians(a)), ye + R * math.sin(math.radians(a)), zs)) for a in range(35, 150, 10)]
            for A, B in zip(arc, arc[1:]): et.P.barre(fer, A, B, 0.025, 0.003, ((A + B) / 2 - Vector((xe, ye, zs))).normalized())
            et.G.boite(fer, xe - 0.012, xe + 0.012, ye + R + 0.0015, -0.006, zs - 0.0125, zs + 0.0125)   # le bras
            et.fin()
        if quai_modeles.present('signal_extincteur'):
            quai_modeles.signal_extincteur(coll, m.racine, 0.64, 1.20)
    else:                                                                 # le dévidoir dans son armoire, le déclencheur, la sonnerie
        x = xs1 + 0.62
        m = qm.Meuble(coll, 'qf_incendie_C', (x, YE, Z)); G, P, F = m.G, m.P, m.F
        rouge = mt('C_rouge', (0.62, 0.05, 0.035), 0.35, sale=((0.32, 0.05, 0.04), 0.15))
        fond_ = mt('C_fond', (0.30, 0.04, 0.03), 0.6)
        G.boite(fond_, -0.40, 0.40, -0.03, -0.001, 0.50, 1.50)                                                       # le fond
        for x0, x1, z0, z1 in ((-0.40, 0.40, 0.50, 0.55), (-0.40, 0.40, 1.45, 1.50), (-0.40, -0.35, 0.55, 1.45), (0.35, 0.40, 0.55, 1.45)):
            G.boite(rouge, x0, x1, -0.28, -0.001, z0, z1)                                                            # le caisson
        for x0, x1, z0, z1 in ((-0.40, 0.40, 0.50, 0.56), (-0.40, 0.40, 1.44, 1.50), (-0.40, -0.34, 0.56, 1.44), (0.34, 0.40, 0.56, 1.44)):
            G.boite(rouge, x0, x1, -0.30, -0.28, z0, z1)                                                             # le cadre de la porte
        tuyau = mt('C_tuyau', (0.70, 0.07, 0.04), 0.45)
        G.tour(rouge, (0.0, -0.03, 1.0), (0, -1, 0), [(0.0, 0.0), (0.33, 0.0), (0.33, 0.012), (0.0, 0.012)], n=48)    # la joue arrière
        for k in range(6):                                                # le tuyau enroulé : des spires, un peu d'écart
            r0 = 0.11 + 0.036 * k
            P.anneau(tuyau, (0.0, -0.042, 1.0), (0, -1, 0), r0, r0 + 0.033, 0.0, 0.16, n=48)
        P.cyl(mt('C_moyeu', (0.55, 0.55, 0.55), 0.3, 1.0), (0.0, -0.042, 1.0), (0.0, -0.215, 1.0), 0.10, 32)         # le moyeu
        P.cyl(mt('C_lance', (0.08, 0.08, 0.08), 0.4), (0.27, -0.24, 0.62), (0.27, -0.24, 0.78), 0.016, 12)            # la lance
        plaque = imp('C', 'devidoir', (0.62, 0.05, 0.035), 0.4)
        G.boite(plaque, -0.20, 0.20, -0.004, -0.001, 1.58, 1.70); F.avant(plaque, -0.20, 0.20, 1.58, 1.70, -0.0042)
        G.boite(rouge, 0.52, 0.61, -0.05, -0.001, 1.35, 1.44); F.avant(imp('C', 'declencheur', (0.62, 0.05, 0.035), 0.4), 0.52, 0.61, 1.35, 1.44, -0.0505)
        G.tour(mt('C_sonnerie', (0.62, 0.05, 0.035), 0.3, 0.3), (0.565, -0.001, 1.75), (0, -1, 0),
               [(0.0, 0.0), (0.075, 0.0), (0.075, 0.015), (0.06, 0.045), (0.0, 0.055)], n=32)
        # l'extincteur, sur son socle, au pied
        G.boite(mt('C_socle', (0.12, 0.12, 0.12), 0.5), 0.47, 0.67, -0.20, -0.001, 0.0, 0.02)
        extincteur(m, 'C', 0.57, 0.02)
        m.fin()

# ── l'armoire du dévidoir de B : imite le modèle « Fire Hose Cabinet » (NotAnotherApocalypticCo., Sketchfab, payant) que
#    l'utilisateur a montré le 12/12 ; tout est redessiné ici, à la vraie échelle ──
def rect_arrondi(x0, x1, z0, z1, r, n=8):
    """Le contour (x, z) d'un rectangle aux coins arrondis, dans le sens trigonométrique, n segments par coin."""
    pts = []
    for cx, cz, a0 in ((x1 - r, z0 + r, -90), (x1 - r, z1 - r, 0), (x0 + r, z1 - r, 90), (x0 + r, z0 + r, 180)):
        pts += [(cx + r * math.cos(math.radians(a0 + 90 * k / n)), cz + r * math.sin(math.radians(a0 + 90 * k / n))) for k in range(n + 1)]
    return pts

def cadre_troue(G, m, X0, X1, Z0, Z1, trou, y0, y1, n=8):
    """Une plaque X0..X1 × Z0..Z1, de y0 à y1, percée du contour `trou` (rect_arrondi, n segments par coin) : un seul maillage
    fermé (pas de joints entre des pièces). Chaque point du trou a son point sur le bord : le milieu de chaque arc va au coin."""
    coins = ((X1, Z0), (X1, Z1), (X0, Z1), (X0, Z0)); ext = []
    for q in range(4):
        arc = trou[q * (n + 1):(q + 1) * (n + 1)]; C = Vector(coins[q]); S, E = Vector(arc[0]), Vector(arc[-1])
        if q % 2 == 0: S2, E2 = Vector((S.x, C.y)), Vector((C.x, E.y))       # (q pair : l'arc part d'un bord horizontal)
        else: S2, E2 = Vector((C.x, S.y)), Vector((E.x, C.y))
        for k in range(n + 1):
            t = k / n; ext.append(S2.lerp(C, t * 2) if t <= 0.5 else C.lerp(E2, t * 2 - 1))
    bm = G._b(m); N = len(trou)
    fi = [bm.verts.new((x, y0, z)) for x, z in trou]; bi = [bm.verts.new((x, y1, z)) for x, z in trou]
    fe = [bm.verts.new((p.x, y0, p.y)) for p in ext]; be = [bm.verts.new((p.x, y1, p.y)) for p in ext]
    fs = []
    for i in range(N):
        j = (i + 1) % N
        fs += [bm.faces.new((fe[i], fe[j], fi[j], fi[i])), bm.faces.new((be[i], bi[i], bi[j], be[j]))]
        if (ext[i] - ext[j]).length > 1e-6: fs.append(bm.faces.new((fe[i], be[i], be[j], fe[j])))
        f = bm.faces.new((fi[i], fi[j], bi[j], bi[i])); f.smooth = True; fs.append(f)
    bmesh.ops.recalc_face_normals(bm, faces=fs)

def tore(G, m, c, axe, R, r, n=48, k=10):
    """Un tore (une spire de tuyau, la jante d'un volant) autour d'un axe passant par c."""
    bm = G._b(m); c = Vector(c); d = Vector(axe).normalized(); u = d.orthogonal().normalized(); v = d.cross(u)
    rangs = []
    for i in range(n):
        a = 2 * math.pi * i / n; e = u * math.cos(a) + v * math.sin(a)
        rangs.append([bm.verts.new(c + e * (R + r * math.cos(2 * math.pi * j / k)) + d * (r * math.sin(2 * math.pi * j / k))) for j in range(k)])
    fs = []
    for i in range(n):
        A, B = rangs[i], rangs[(i + 1) % n]
        for j in range(k):
            f = bm.faces.new((A[j], B[j], B[(j + 1) % k], A[(j + 1) % k])); f.smooth = True; fs.append(f)
    bmesh.ops.recalc_face_normals(bm, faces=fs)

def armoire_devidoir(coll, m, rouge):
    """L'armoire du dévidoir, dans le repère du meuble (x le long du mur, −y vers le quai) : 75 × 106 × 28 cm, posée à 22 cm du sol."""
    G, P, F = m.G, m.P, m.F
    W, z0, z1, D = 0.375, 0.22, 1.28, 0.255                              # le caisson : ±W, de z0 à z1, 25,5 cm de fond
    e = 0.012                                                           # (la tôle, son pli)
    interieur = mt('B_rouge_int', (0.46, 0.045, 0.03), 0.55, sale=((0.24, 0.045, 0.035), 0.25))
    laiton = mt('B_laiton', (0.62, 0.44, 0.17), 0.35, 1.0, sale=((0.32, 0.22, 0.10), 0.35))
    noir = mt('B_caoutchouc', (0.022, 0.022, 0.022), 0.7)
    tuyau = mt('B_tuyau', (0.035, 0.035, 0.036), 0.6)
    inox = mt('B_tige', (0.6, 0.6, 0.6), 0.3, 1.0)
    # le caisson : le fond, les côtés, le dessus, le dessous
    G.boite(interieur, -W, W, -e - 0.001, -0.001, z0, z1)
    for x0, x1 in ((-W, -W + e), (W - e, W)): G.boite(rouge, x0, x1, -D, -e - 0.001, z0, z1)
    for za, zb in ((z0, z0 + e), (z1 - e, z1)): G.boite(rouge, -W + e, W - e, -D, -e - 0.001, za, zb)
    for x0, x1 in ((-W + e, -W + e + 0.001), (W - e - 0.001, W - e)): G.boite(interieur, x0, x1, -D, -e - 0.001, z0 + e, z1 - e)
    # la porte : un cadre de tôle pliée percé d'une grande vitre aux coins arrondis, son joint noir, les gonds à droite
    X0, X1, Z0, Z1 = -0.362, 0.362, z0 + 0.010, z1 - 0.010
    wx0, wx1, wz0, wz1, r = -0.310, 0.310, Z0 + 0.040, Z1 - 0.060, 0.035  # la vitre vue de face (le bord intérieur du joint)
    y_av, y_ar = -0.280, -0.258
    cadre_troue(G, rouge, X0, X1, Z0, Z1, rect_arrondi(wx0 - 0.012, wx1 + 0.012, wz0 - 0.012, wz1 + 0.012, r + 0.012), y_av, y_ar)
    vitre = G4(); vitre.prisme(ar.verre('qf_B_vitre'), rect_arrondi(wx0 - 0.006, wx1 + 0.006, wz0 - 0.006, wz1 + 0.006, r + 0.006), -0.272, -0.268, axe='y')
    joint = rect_arrondi(wx0 - 0.006, wx1 + 0.006, wz0 - 0.006, wz1 + 0.006, r + 0.006)
    m.tube(noir, [(x, -0.270, z) for x, z in joint + joint[:1]], 0.006, lisse=False)
    for zc in (Z0 + 0.13, Z1 - 0.13): P.cyl(rouge, (0.369, -0.262, zc - 0.045), (0.369, -0.262, zc + 0.045), 0.006, 12)
    # le loquet, sur le montant gauche : son boîtier noir, sa fenêtre, son bouton rouge
    P.boite(mt('B_loquet', (0.045, 0.045, 0.048), 0.45), -0.350, -0.326, -0.289, -0.2801, 0.69, 0.765)
    P.boite(mt('B_loquet_fenetre', (0.55, 0.56, 0.57), 0.3, 0.6), -0.346, -0.330, -0.2895, -0.289, 0.728, 0.755)
    P.boite(mt('B_bouton', (0.80, 0.06, 0.04), 0.35), -0.343, -0.333, -0.2925, -0.289, 0.700, 0.711)
    # la plaque de repérage, au bas de la porte
    rep_ = imp('B', 'reperage', (0.95, 0.95, 0.94), 0.4)
    P.boite(rep_, -0.035, 0.035, -0.281, -0.2801, Z0 + 0.011, Z0 + 0.029); F.avant(rep_, -0.035, 0.035, Z0 + 0.011, Z0 + 0.029, -0.2812)
    # le dévidoir : la joue arrière et sa lèvre, le tambour, le tuyau enroulé, la joue avant à six rayons, le moyeu
    xr, zr = 0.025, 0.88
    P.cyl(inox, (xr, -0.0135, zr), (xr, -0.060, zr), 0.020, 16)                                     # l'axe, fixé au fond
    G.tour(rouge, (xr, -0.060, zr), (0, -1, 0), [(0.0, 0.0), (0.245, 0.0), (0.245, 0.004), (0.0, 0.004)], n=64)
    G.anneau(rouge, (xr, -0.060, zr), (0, -1, 0), 0.235, 0.245, 0.004, 0.016, n=64)
    G.cyl(rouge, (xr, -0.064, zr), (xr, -0.190, zr), 0.09, 32)
    for R in (0.1775, 0.2025):
        for j in range(5): tore(G, tuyau, (xr, -0.0765 - 0.025 * j, zr), (0, 1, 0), R, 0.0124, n=56, k=10)
    G.tour(rouge, (xr, -0.190, zr), (0, -1, 0), [(0.0, 0.0), (0.225, 0.0), (0.225, 0.004), (0.0, 0.004)], n=64)
    G.anneau(rouge, (xr, -0.190, zr), (0, -1, 0), 0.225, 0.245, -0.010, 0.012, n=64)
    for k in range(6):
        a = math.radians(90 + 60 * k); d = Vector((math.cos(a), 0, math.sin(a)))
        G.barre(rouge, Vector((xr, -0.197, zr)) + d * 0.05, Vector((xr, -0.197, zr)) + d * 0.222, 0.024, 0.006, (0, -1, 0))
    G.tour(rouge, (xr, -0.194, zr), (0, -1, 0), [(0.0, 0.0), (0.05, 0.0), (0.05, 0.012), (0.035, 0.018), (0.035, 0.030), (0.0, 0.030)], n=32)
    P.tour(inox, (xr, -0.224, zr), (0, -1, 0), [(0.0, 0.0), (0.018, 0.0), (0.018, 0.012), (0.0, 0.012)], n=6)
    # le bout du tuyau : il quitte la dernière spire en haut à gauche, contourne la joue, descend jusqu'à la lance qui pend
    def sur(a, R, y): return (xr + R * math.cos(math.radians(a)), y, zr + R * math.sin(math.radians(a)))
    m.tube(tuyau, [sur(120, 0.2025, -0.1265), sur(135, 0.235, -0.130), sur(150, 0.265, -0.140), (-0.245, -0.150, 0.97),
                   (-0.262, -0.150, 0.90), (-0.262, -0.150, 0.865)], 0.0124)
    P.tour(laiton, (-0.262, -0.150, 0.865), (0, 0, -1), [(0.0, 0.0), (0.017, 0.0), (0.017, 0.025), (0.014, 0.030), (0.013, 0.080),
                                                          (0.009, 0.120), (0.007, 0.140), (0.0, 0.140)], n=24)
    P.anneau(rouge, (-0.262, -0.150, 0.0), (0, 0, 1), 0.0135, 0.0165, 0.790, 0.810, n=20)            # le crochet de la lance
    P.boite(rouge, -W + e + 0.001, -0.2785, -0.155, -0.145, 0.792, 0.808)
    # l'eau : elle sort du mur de la station par le fond de l'armoire (sa rosace), en bas à droite, et monte le long de la paroi
    # droite ; un té envoie une branche à la vanne d'incendie, en bas ; en haut, à la hauteur de l'axe, la colonne repart vers
    # le fond et passe derrière la joue arrière jusqu'à l'axe du dévidoir, son raccord tournant de laiton (le dévidoir tourne
    # autour de cette arrivée ; vue de face, elle disparaît derrière lui)
    def boule(c, r_): G.tour(rouge, c, (0, 0, 1), [(r_ * math.sin(math.pi * k / 12), -r_ * math.cos(math.pi * k / 12)) for k in range(13)], n=24)
    xp, yp, zb, zh, yd, rp, zv = 0.32, -0.110, 0.30, zr, -0.036, 0.020, 0.44
    G.anneau(rouge, (xp, 0.0, zb), (0, -1, 0), rp, 0.036, 0.0135, 0.020, n=24)                      # la rosace, sur le fond
    G.cyl(rouge, (xp, -0.0135, zb), (xp, yp, zb), rp, 24)
    G.cyl(rouge, (xp, yp, zb), (xp, yp, zh), rp, 24)                                                  # la colonne
    boule((xp, yp, zb), rp); boule((xp, yp, zh), rp)                                                  # les coudes
    P.anneau(rouge, (xp, 0.0, zb), (0, -1, 0), rp, rp + 0.005, 0.070, 0.090, n=24)                    # leurs manchons
    P.anneau(rouge, (xp, yp, 0.0), (0, 0, 1), rp, rp + 0.005, zb + 0.020, zb + 0.040, n=24)
    P.anneau(rouge, (xp, yp, 0.0), (0, 0, 1), rp, rp + 0.007, zv - 0.030, zv + 0.030, n=24)            # le té
    P.anneau(rouge, (xp, yp, 0.0), (0, 0, 1), rp, rp + 0.005, zh - 0.040, zh - 0.020, n=24)
    G.cyl(rouge, (xp, yp, zh), (xp, yd, zh), 0.012, 20)                                               # vers le fond
    boule((xp, yd, zh), 0.012)
    G.cyl(rouge, (xp, yd, zh), (xr + 0.027, yd, zh), 0.012, 20)                                       # derrière la joue arrière
    P.anneau(laiton, (xr, 0.0, zr), (0, -1, 0), 0.020, 0.027, 0.022, 0.050, n=24)                    # le raccord tournant de l'axe
    # la vanne d'incendie, en bas, sur la branche du té (sa bague bleue) : le raccord, le corps de laiton, la sortie vers
    # l'avant et son bouchon (pour les pompiers), la tige, le volant rouge
    yv = yp
    G.cyl(rouge, (xp, yv, zv), (0.075, yv, zv), rp, 24)
    P.anneau(mt('B_bleu', (0.11, 0.30, 0.62), 0.4), (0.0, yv, zv), (1, 0, 0), rp, rp + 0.0012, 0.20, 0.24, n=24)
    P.tour(laiton, (0.075, yv, zv), (-1, 0, 0), [(0.0, 0.0), (0.034, 0.0), (0.034, 0.030), (0.0, 0.030)], n=6)
    P.tour(laiton, (0.045, yv, zv), (-1, 0, 0), [(0.0, 0.0), (0.030, 0.0), (0.040, 0.020), (0.042, 0.050), (0.036, 0.080),
                                                 (0.026, 0.090), (0.026, 0.120), (0.020, 0.125), (0.0, 0.125)], n=28)
    P.cyl(laiton, (-0.005, yv - 0.035, zv), (-0.005, yv - 0.075, zv), 0.026, 24)
    P.tour(laiton, (-0.005, yv - 0.075, zv), (0, -1, 0), [(0.0, 0.0), (0.034, 0.0), (0.034, 0.020), (0.030, 0.026), (0.0, 0.026)], n=8)
    P.cyl(inox, (-0.080, yv, zv), (-0.126, yv, zv), 0.008, 12)
    tore(P, rouge, (-0.133, yv, zv), (1, 0, 0), 0.048, 0.0065, n=40, k=8)
    P.cyl(rouge, (-0.126, yv, zv), (-0.140, yv, zv), 0.014, 16)
    for k in range(3):
        a = math.radians(90 + 120 * k); d = Vector((0, math.cos(a), math.sin(a)))
        P.barre(rouge, Vector((-0.133, yv, zv)) + d * 0.013, Vector((-0.133, yv, zv)) + d * 0.043, 0.010, 0.006, (1, 0, 0))
    # l'étiquette de contrôle, au fond, en haut à droite ; la plaque FIRE HOSE REEL, posée sur l'écrou du moyeu, ses quatre vis
    ctl = imp('B', 'controle', (0.95, 0.95, 0.94), 0.4)
    F.avant(ctl, 0.24, 0.30, 1.13, 1.17, -0.0136)
    pl = imp('B', 'devidoir', (0.60, 0.05, 0.035), 0.4, sale=((0.32, 0.05, 0.04), 0.15))
    px0, px1, pz0, pz1 = xr - 0.10, xr + 0.10, 0.85, 1.13
    P.boite(pl, px0, px1, -0.240, -0.236, pz0, pz1); F.avant(pl, px0, px1, pz0, pz1, -0.2402)
    for vx, vz in ((px0 + 0.012, pz0 + 0.012), (px1 - 0.012, pz0 + 0.012), (px0 + 0.012, pz1 - 0.012), (px1 - 0.012, pz1 - 0.012)):
        P.tour(inox, (vx, -0.2402, vz), (0, -1, 0), [(0.0, 0.0), (0.004, 0.0), (0.004, 0.0015), (0.0, 0.0025)], n=12)
    return vitre

def declencheur(m, cx, cz, y0):
    """Le déclencheur manuel d'alarme, comme les boîtiers rouges britanniques (« UK Fire Alarm Button », Sketchfab,
    CC BY-NC-ND : pas utilisable, redessiné le 12/12) : 8,7 cm de côté, 6 cm d'épaisseur, posé sur la face y0 (vers −y) ; le
    boîtier, le capot et sa face imprimée (la fenêtre, la maison en feu, la vitre à briser), ses montants entaillés, la lèvre du bas."""
    P, F = m.P, m.F; a = 0.0435
    capot = mt('B_decl_capot', (0.62, 0.06, 0.04), 0.35)
    P.boite(mt('B_decl_boitier', (0.50, 0.05, 0.035), 0.45), cx - 0.042, cx + 0.042, y0 - 0.040, y0 - 0.0001, cz - 0.042, cz + 0.042)
    P.boite(capot, cx - a, cx + a, y0 - 0.056, y0 - 0.040, cz - a, cz + a)
    F.avant(imp('B', 'declencheur', (0.62, 0.06, 0.04), 0.35), cx - a, cx + a, cz - a, cz + a, y0 - 0.0562)
    for sx in (-1, 1):
        x0, x1 = sorted((cx + sx * 0.0315, cx + sx * a))
        for za, zb in ((-a, -0.0315), (-0.0300, 0.0115), (0.0130, a)):
            P.boite(capot, x0, x1, y0 - 0.0605, y0 - 0.0562, cz + za, cz + zb)
    P.boite(capot, cx - 0.0300, cx + 0.0300, y0 - 0.0620, y0 - 0.0562, cz - a, cz - 0.0310)

# ── l'avis : la sortie est fermée ──
def avis(var, coll, g):
    XG, Z, YE = g['XG'], g['Z'], g['YE']
    xs0, xs1 = XG + BAIE[0], XG + BAIE[1]; xc = (xs0 + xs1) / 2
    if var == 'A':                                                        # la plaque émaillée, devant les fers plats du vantail gauche
        m = qm.Meuble(coll, 'qf_avis_A', (xc - 0.50, YE, Z)); G, F = m.G, m.F
        email = imp('A', 'avis', (0.93, 0.92, 0.88), 0.25)
        G.boite(email, -0.225, 0.225, 0.0950, 0.0990, 1.32, 1.62); F.avant(email, -0.225, 0.225, 1.32, 1.62, 0.0948)
        m.fin()
    elif var == 'B':                                                      # l'avis plastifié, scotché sur la grille
        m = qm.Meuble(coll, 'qf_avis_B', (xc - 0.55, YE, Z)); G, F, P = m.G, m.F, m.P
        F.avant(imp('B', 'avis', (1, 1, 1), 0.2), -0.21, 0.21, 1.15, 1.744, 0.1158)
        F.arriere(mt('dos_avis', (0.9, 0.9, 0.9), 0.4), -0.21, 0.21, 1.15, 1.744, 0.1164)
        scotch = mt('scotch', (0.80, 0.78, 0.70), 0.2)
        for xx in (-0.21, 0.21):
            for zz in (1.15, 1.744):
                F.avant(scotch, xx - 0.03, xx + 0.03, zz - 0.025, zz + 0.025, 0.1152)
        m.fin()
    else:                                                                 # le chevalet d'inox, devant la grille
        x, y = xc + 0.75, YE - 0.65
        m = qm.Meuble(coll, 'qf_avis_C', (x, y, Z), math.radians(-12)); G, P, F = m.G, m.P, m.F
        inox = mt('C_inox', (0.74, 0.75, 0.76), 0.16, 1.0, sale=((0.50, 0.50, 0.50), 0.1))
        G.tour(inox, (0, 0, 0), (0, 0, 1), [(0.0, 0.0), (0.20, 0.0), (0.20, 0.012), (0.17, 0.022), (0.0, 0.022)], n=40)
        P.cyl(inox, (0, 0, 0.022), (0, 0, 0.96), 0.022, 16)
        G.boite(inox, -0.27, 0.27, -0.012, 0.012, 0.96, 1.72)
        F.avant(imp('C', 'avis', (1, 1, 1), 0.3), -0.25, 0.25, 0.99, 1.69, -0.0122)
        m.fin()

def fond(var, coll, g, L, Mm, cf, dessous):
    """Élément 5 : la baie et sa grille, le vestibule et l'escalier derrière, les panneaux, le matériel d'incendie, l'avis."""
    M = mats(var); rng = random.Random(11); G, Gr = G4(), G4()
    escalier(var, L, coll, g, M, Mm, cf, rng)
    baie(var, g, M, G)
    {'A': grille_A, 'B': grille_B, 'C': grille_C}[var](g, M, G, Gr, L)
    G.objets(coll, f'quai_fond_{var}', biseau=0.0008)
    Gr.objets(coll, f'quai_fond_{var}_fin', biseau=0.0)
    sortie(var, coll, g, dessous)
    incendie(var, coll, g)
    avis(var, coll, g)
