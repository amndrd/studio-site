# La ville, le kit : le plan du quartier (scène 1, l'entrée du métro), à l'angle de l'immeuble de gauche et de l'entrée.
# Relevé sur la référence (736 × 345, la caméra en (0, 0, 1,15), f = 613,3 px) : un panneau blanc à bandeau sombre, de px 191,7 à
# 223,5 ; ses bords haut et bas fuient vers le point de fuite (354 ; 172,5) : il est perpendiculaire à la façade, la face tournée
# vers l'entrée (+x). Son chant gauche, sombre, se voit de px 190,8 à 195 (7 cm de profondeur). Posé à x = −2,832 (le devant du
# cadre ; le mur de l'entrée est à −2,92), il va de y = 10,92 à 13,29 et de z = 1,22 à 2,185 : 2,37 × 0,965 m, dont 1,08 m devant
# l'angle, sur le trottoir. L'image du plan, 2,30 × 0,89 m, dans le cadre.
#   A  comme la référence : la vitrine d'aluminium sur deux pieds, la vitre, le plan imprimé, les serrures.
#   B  le totem lumineux : le même plan rétroéclairé, le corps gris sombre jusqu'au trottoir, la face du socle imprimée.
#   C  le vieux plan peint de l'association du quartier : la tôle dans son cadre de cornières vertes, sur deux poteaux, sous un
#      petit toit de tôle ; les plaques des commerçants en bas.
# Les faces imprimées viennent de ville/textures/plan_quartier/<variante> (ville/outils/plan_quartier_faces.py). Tout est inventé.
# usage : import plan_quartier ; plan_quartier.plan_quartier('A', coll, z_sol=0.15, pose='mur')
# Retenu le 08/12 : A, la vitrine d'aluminium, posée contre le mur de l'entrée (pose='mur', le défaut) : la référence la met devant
# l'angle sans rien pour la tenir, et sur ses deux pieds elle paraissait à moitié collée au mur. 'pieds' (le relevé), B et C
# restent dans le kit.
# Le 09/12, trois prototypes pour l'éloigner de l'angle (il commençait à 6 cm de l'angle et passait 53 cm dans l'allée des
# portiques ; entre l'angle et l'avant des portiques, le mur n'a que 1,90 m) : un plan compact de 1,32 × 1,00 m (l'image
# carte_compacte, 1,25 × 0,925 m), centré sur ces 1,90 m (29 cm de chaque côté) :
#   pose='centre'  la vitrine de A, plus petite, sur ses quatre entretoises ;
#   pose='niche'   la même, encastrée : sa lèvre au nu du parement, un cadre d'aluminium couvre la coupe du parement ;
#   pose='totem'   un totem double face de 1,32 × 2,27 m, debout sur le trottoir devant l'angle, à 30 cm de la façade, tourné
#                  vers l'entrée (où la référence met le plan) : le plan compact en haut, le nom de la station et les services en bas.
# Retenu le 09/12 : pose='centre' (le défaut), le plan compact centré sur le mur de l'entrée. 'mur', 'niche', 'totem' et 'pieds'
# restent dans le kit ; les poses compactes ne font que A.
import bpy, bmesh, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl
import armoire
from armoire import G4
import poteau

TEXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'plan_quartier')
XF, Y0, Y1, Z0, Z1 = -2.832, 10.92, 13.29, 1.22, 2.185              # le devant du cadre, ses bords
CY, CZ = 0.035, 0.0375                                              # la largeur du cadre : sur les côtés, en haut et en bas
X_MUR = -2.92                                                       # le mur de l'entrée (pour y > 12)
Y_MUR0 = 12.06                                                      # pose='mur' : le bout du cadre, 6 cm après l'angle
LC, HC = 1.32, 1.00                                                 # le plan compact (centre, niche, totem)
YC0 = 12.0 + (13.9 - 12.0 - LC) / 2                                 # centré entre l'angle (12) et l'avant des portiques (13,9)
ZC0 = 1.20                                                          # son bas (le milieu à 1,55 m du trottoir)
TOTEM = (-3.00, -2.84, 10.38, 11.70, 2.27)                          # x0, x1 (sa face vers l'entrée), y0, y1, le haut
OUVERTURE = []                                                      # pose='niche' : le trou dans le parement (y0, y1, z0, z1)

def imprime(*a, **k):
    """armoire.imprime, avec les textures du plan."""
    avant, armoire.TEXTURES = armoire.TEXTURES, TEXTURES
    try: return armoire.imprime(*a, **k)
    finally: armoire.TEXTURES = avant

def mats(var):
    mt = cl.materiau; crasse = ((0.16, 0.14, 0.12), 0.4)
    M = dict(noir=mt('pq_noir', (0.012, 0.012, 0.013), 0.5), acier=mt('pq_acier', (0.5, 0.5, 0.49), 0.35, 0.9),
             joint=mt('pq_joint', (0.025, 0.025, 0.027), 0.6))
    if var == 'A':
        M['alu'] = mt('pq_A_alu', (0.56, 0.57, 0.58), 0.32, 0.9, sale=crasse, coulures=0.25)
        M['fond'] = mt('pq_A_fond', (0.12, 0.125, 0.13), 0.5, 0.3, sale=crasse)
        M['pied'] = mt('pq_A_pied', (0.07, 0.074, 0.08), 0.45, 0.4, sale=crasse, coulures=0.3)
        M['carte'] = imprime('pq_A_carte', 'A', 'carte', (0.92, 0.92, 0.9), 0.35)
        M['carte_c'] = imprime('pq_A_carte_c', 'A', 'carte_compacte', (0.92, 0.92, 0.9), 0.35)
        M['socle_c'] = imprime('pq_A_socle_c', 'A', 'socle_compact', (0.055, 0.058, 0.064), 0.4, 0.3, sale=((0.09, 0.085, 0.08), 0.15))
        M['verre'] = vitre('pq_vitre')
    elif var == 'B':
        M['corps'] = mt('pq_B_corps', (0.055, 0.058, 0.064), 0.4, 0.5, sale=crasse, coulures=0.3)
        M['carte'] = imprime('pq_B_carte', 'B', 'carte', (0.92, 0.92, 0.9), 0.3, emit=1.6)
        M['socle'] = imprime('pq_B_socle', 'B', 'socle', (0.055, 0.058, 0.064), 0.4, 0.3, sale=((0.09, 0.085, 0.08), 0.15))
        M['diffuseur'] = mt('pq_B_diffuseur', (0.9, 0.92, 0.95), 0.08)
    else:
        rouille = ((0.2, 0.1, 0.05), 0.35)
        M['vert'] = mt('pq_C_vert', (0.04, 0.12, 0.075), 0.55, 0.2, sale=crasse, coulures=0.5, rouille=rouille)
        M['tole'] = mt('pq_C_tole', (0.42, 0.41, 0.38), 0.55, 0.3, sale=crasse, coulures=0.5, rouille=rouille)
        M['toit'] = mt('pq_C_toit', (0.06, 0.15, 0.1), 0.5, 0.3, sale=((0.18, 0.16, 0.13), 0.55), coulures=0.6, rouille=rouille)
        M['carte'] = imprime('pq_C_carte', 'C', 'carte', (0.9, 0.86, 0.76), 0.6, sale=((0.3, 0.27, 0.22), 0.3))
        M['beton'] = mt('pq_C_beton', (0.22, 0.215, 0.2), 0.85, sale=crasse)
    return M

def vitre(nom):
    """Une vitre mince : presque transparente, un léger reflet (la vitre transmissive d'EEVEE voilait le plan vu de biais)."""
    m = cl.materiau(nom, (0.86, 0.9, 0.9), 0.03)
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Alpha'].default_value = 0.1; b.inputs['Specular IOR Level'].default_value = 0.35
    try: m.surface_render_method = 'DITHERED'
    except AttributeError: m.blend_method = 'HASHED'
    return m

def plaque(nom, m, x0, x1, y0, y1, z0, z1, coll, racine):
    """Une image posée sur la face +x (vue depuis l'entrée)."""
    return poteau.plaque(nom, m, x0, x1, y0, y1, z0, z1, ('+x',), coll, racine)

def cadre(G, m, xa, xb, y0, y1, z0, z1, cy, cz):
    """Les quatre barres d'un cadre dans le plan y-z, de xa à xb en profondeur."""
    G.boite(m, xa, xb, y0, y1, z1 - cz, z1); G.boite(m, xa, xb, y0, y1, z0, z0 + cz)
    G.boite(m, xa, xb, y0, y0 + cy, z0 + cz, z1 - cz); G.boite(m, xa, xb, y1 - cy, y1, z0 + cz, z1 - cz)

def pied(G, M, y, z_sol, z_haut, xc):
    """Un pied de tube carré de 60 mm sur sa platine boulonnée (étroite : le mur de l'entrée est à 2 cm)."""
    G.boite(M['pied'], xc - 0.03, xc + 0.03, y - 0.03, y + 0.03, z_sol + 0.008, z_haut)
    G.boite(M['pied'], xc - 0.045, xc + 0.045, y - 0.095, y + 0.095, z_sol, z_sol + 0.008)
    for dy in (-0.068, 0.068):
        G.cyl(M['acier'], (xc, y + dy, z_sol + 0.008), (xc, y + dy, z_sol + 0.016), 0.008, 6)

def vitrine(G, M, coll, racine, XB, y0, y1, z0, z1, carte='carte', chapeau=True):
    """La vitrine d'aluminium de A, le dos en XB, le devant (la lèvre qui tient la vitre) en XB + 0,073."""
    XF = XB + 0.073; ya, yb, za, zb = y0 + CY, y1 - CY, z0 + CZ, z1 - CZ    # l'image
    G.boite(M['fond'], XB, XB + 0.012, y0, y1, z0, z1)                  # le fond
    cadre(G, M['alu'], XB + 0.012, XB + 0.059, y0, y1, z0, z1, CY, CZ)  # le corps du cadre, derrière la vitre
    cadre(G, M['alu'], XB + 0.059, XB + 0.065, y0, y1, z0, z1, 0.025, 0.0275)   # le pourtour de la vitre
    cadre(G, M['alu'], XB + 0.065, XF, y0, y1, z0, z1, CY, CZ)          # la lèvre de devant, qui tient la vitre
    G.boite(M['verre'], XB + 0.059, XB + 0.065, y0 + 0.025, y1 - 0.025, z0 + 0.0275, z1 - 0.0275)   # la vitre
    plaque(f'plan_quartier_A_{carte}', M[carte], XB + 0.029, XB + 0.031, ya, yb, za, zb, coll, racine)   # le plan, 2,8 cm derrière
    G.boite(M['fond'], XB + 0.012, XB + 0.029, ya, yb, za, zb)          # le support du plan
    if chapeau: G.boite(M['alu'], XB - 0.004, XF + 0.012, y0 - 0.012, y1 + 0.012, z1, z1 + 0.012)   # le chapeau, qui déborde devant
    e = min(0.5, (y1 - y0) * 0.25)
    for y in (y0 + e, y1 - e):                                          # les deux serrures, sur la lèvre du bas
        G.cyl(M['acier'], (XF, y, z0 + CZ / 2), (XF + 0.004, y, z0 + CZ / 2), 0.008, 12)
        G.boite(M['noir'], XF + 0.004, XF + 0.0045, y - 0.0012, y + 0.0012, z0 + CZ / 2 - 0.004, z0 + CZ / 2 + 0.004)
    return XF

def niche(coll, y0, y1, z0, z1, x_fond, M):
    """Le creux dans le volume de l'immeuble de gauche (booléen) ; le trou dans le parement est laissé à murs.py (OUVERTURE)."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector(((x_fond, X_MUR + 0.02)[v.co.x > 0], (y0, y1)[v.co.y > 0], (z0, z1)[v.co.z > 0]))
    me = bpy.data.meshes.new('plan_quartier_niche'); bm.to_mesh(me); bm.free(); me.materials.append(M['fond'])
    o = bpy.data.objects.new('plan_quartier_niche', me); coll.objects.link(o)
    cl.trou(bpy.data.objects['gauche_immeuble'], o)
    OUVERTURE[:] = [(y0, y1, z0, z1)]

def totem(G, M, coll, racine, z_sol):
    """Le totem double face : un corps gris sombre sur un joint creux, le plan compact sous vitre en haut des deux faces,
    la face basse imprimée (le nom de la station, la sortie 4, les services), un chapeau d'aluminium."""
    x0, x1, y0, y1, zh = TOTEM
    z0, z1 = ZC0, ZC0 + HC                                              # la fenêtre du plan
    ya, yb, za, zb = y0 + CY, y1 - CY, z0 + CZ, z1 - CZ
    G.boite(M['noir'], x0 + 0.012, x1 - 0.012, y0 + 0.012, y1 - 0.012, z_sol, z_sol + 0.04)     # le joint creux au pied
    G.boite(M['pied'], x0 + 0.02, x1 - 0.02, y0, y1, z_sol + 0.04, zh)  # l'âme
    for xa, xb, sens in ((x1 - 0.02, x1, '+x'), (x0, x0 + 0.02, '-x')):  # les deux faces
        G.boite(M['pied'], xa, xb, y0, y1, z_sol + 0.04, za)           # le bas
        G.boite(M['pied'], xa, xb, y0, y1, zb, zh)                     # le haut
        G.boite(M['pied'], xa, xb, y0, ya, za, zb); G.boite(M['pied'], xa, xb, yb, y1, za, zb)   # les côtés de la fenêtre
        xv = (xb - 0.006, xb - 0.002) if sens == '+x' else (xa + 0.002, xa + 0.006)
        G.boite(M['verre'], xv[0], xv[1], ya, yb, za, zb)              # la vitre
        xp = (xa + 0.002, xa + 0.004) if sens == '+x' else (xb - 0.004, xb - 0.002)
        poteau.plaque(f'plan_quartier_totem_carte{sens}', M['carte_c'], xp[0], xp[1], ya, yb, za, zb, (sens,), coll, racine)
        xs = (xb, xb + 0.0005) if sens == '+x' else (xa - 0.0005, xa)
        poteau.plaque(f'plan_quartier_totem_socle{sens}', M['socle_c'], xs[0], xs[1], ya, yb, z_sol + 0.10, z0 - 0.05,
                      (sens,), coll, racine)
    G.boite(M['alu'], x0 - 0.004, x1 + 0.004, y0 - 0.004, y1 + 0.004, zh, zh + 0.014)   # le chapeau

def plan_quartier(var, coll, z_sol=0.15, pose='centre'):
    """pose : 'pieds', où la référence le met (1,08 m devant l'angle, A sur deux pieds) ; 'mur', le même panneau reculé dans
    l'entrée, à plat contre son mur dès l'angle (A sur quatre entretoises, sans pieds)."""
    M = mats(var); G = G4()
    y0, y1 = (Y0, Y1) if pose == 'pieds' else (Y_MUR0, Y_MUR0 + Y1 - Y0)
    racine = bpy.data.objects.new(f'plan_quartier_{var}', None); coll.objects.link(racine); cl.RACINE[0] = racine
    ya, yb, za, zb = y0 + CY, y1 - CY, Z0 + CZ, Z1 - CZ                  # l'image
    if pose in ('centre', 'niche', 'totem'):                            # les prototypes du 09/12 (A seulement)
        M = mats('A'); yc0, yc1, zc0, zc1 = YC0, YC0 + LC, ZC0, ZC0 + HC
        if pose == 'centre':                                            # sur quatre entretoises, à 1,5 cm du mur
            XB = X_MUR + 0.015
            vitrine(G, M, coll, racine, XB, yc0, yc1, zc0, zc1, 'carte_c')
            for y in (yc0 + 0.16, yc1 - 0.16):
                for z in (zc0 + 0.16, zc1 - 0.16):
                    G.cyl(M['alu'], (X_MUR, y, z), (XB, y, z), 0.011, 16)
        elif pose == 'niche':                                           # la lèvre à 5 mm devant le parement
            XB = X_MUR + 0.005 - 0.073
            vitrine(G, M, coll, racine, XB, yc0, yc1, zc0, zc1, 'carte_c', chapeau=False)
            niche(coll, yc0 - 0.003, yc1 + 0.003, zc0 - 0.003, zc1 + 0.003, XB - 0.008, M)
            ext, ep = 0.022, 0.005                                      # le cadre d'aluminium qui couvre la coupe du parement
            cadre(G, M['alu'], X_MUR, X_MUR + ep, yc0 - ext, yc1 + ext, zc0 - ext, zc1 + ext, ext, ext)
        else:
            totem(G, M, coll, racine, z_sol)
        G.objets(coll, f'plan_quartier_{pose}', racine, biseau=0.0012)
        return racine
    if var == 'A':
        XB = X_MUR + 0.015                                              # le dos de la vitrine, à 1,5 cm du mur de l'entrée
        vitrine(G, M, coll, racine, XB, y0, y1, Z0, Z1)
        if pose == 'pieds':
            xc = (XB + XF) / 2
            for y in (y0 + 0.28, y1 - 0.28):
                pied(G, M, y, z_sol, Z0, xc)
        else:                                                           # chevillée au mur, sur quatre entretoises
            for y in (y0 + 0.16, y1 - 0.16):
                for z in (Z0 + 0.16, Z1 - 0.16):
                    G.cyl(M['alu'], (X_MUR, y, z), (XB, y, z), 0.011, 16)
    elif var == 'B':
        XB = X_MUR + 0.012                                              # le corps, du trottoir au haut du plan
        G.boite(M['corps'], XB, XF, y0, y1, z_sol + 0.04, Z0 - 0.01)    # le socle (sa face imprimée dessus)
        G.boite(M['noir'], XB + 0.01, XF - 0.01, y0 + 0.01, y1 - 0.01, z_sol, z_sol + 0.04)    # le joint creux au pied
        G.boite(M['corps'], XB, XF, y0, y1, Z0 - 0.01, za); G.boite(M['corps'], XB, XF, y0, y1, zb, Z1)    # le cadre du caisson lumineux
        G.boite(M['corps'], XB, XF, y0, ya, za, zb); G.boite(M['corps'], XB, XF, yb, y1, za, zb)
        G.boite(M['corps'], XB, -2.85, ya, yb, za, zb)                  # le fond du caisson
        G.boite(M['diffuseur'], -2.85, -2.836, ya, yb, za, zb)          # le diffuseur
        plaque('plan_quartier_B_carte', M['carte'], -2.836, -2.8355, ya, yb, za, zb, coll, racine)
        plaque('plan_quartier_B_socle', M['socle'], XF, XF + 0.0005, y0, y1, z_sol + 0.04, Z0 - 0.01, coll, racine)
        G.boite(M['corps'], XB - 0.002, XF + 0.006, y0 - 0.006, y1 + 0.006, Z1, Z1 + 0.014)   # le chapeau
    else:
        XS = -2.866                                                     # la tôle peinte, ses cornières devant
        G.boite(M['tole'], XS, XS + 0.004, y0, y1, Z0, Z1)
        cadre(G, M['vert'], XS + 0.004, -2.838, y0, y1, Z0, Z1, CY, CZ)
        plaque('plan_quartier_C_carte', M['carte'], XS + 0.004, XS + 0.0045, ya, yb, za, zb, coll, racine)
        # les deux poteaux ronds derrière la tôle, scellés dans le trottoir, et leurs colliers
        xp, r = -2.893, 0.022
        z_toit = lambda x: 2.266 - (x + 2.915) * (0.055 / 0.215)        # le dessous du toit
        for y in (y0 + 0.30, y1 - 0.30):
            G.cyl(M['vert'], (xp, y, z_sol + 0.02), (xp, y, z_toit(xp + r) - 0.002), r, 16)
            G.cyl(M['beton'], (xp, y, z_sol), (xp, y, z_sol + 0.02), 0.06, 16)                # le scellement
            for z in (Z0 + 0.12, Z1 - 0.12):                                                 # les colliers qui tiennent la tôle
                G.anneau(M['vert'], (xp, y, 0), (0, 0, 1), r + 0.0005, r + 0.0045, z - 0.02, z + 0.02)
                G.boite(M['vert'], xp + r + 0.0045, XS, y - 0.012, y + 0.012, z - 0.02, z + 0.02)   # la patte, jusqu'à la tôle
                G.cyl(M['acier'], (XS + 0.004, y, z), (XS + 0.012, y, z), 0.007, 6)        # le boulon
        # le petit toit de tôle, en pente vers l'entrée
        G.prisme(M['toit'], [(-2.915, 2.266), (-2.70, 2.211), (-2.70, 2.215), (-2.915, 2.270)], y0 - 0.06, y1 + 0.06, axe='y')
        G.boite(M['toit'], -2.700, -2.694, y0 - 0.06, y1 + 0.06, 2.191, 2.215)                  # son rebord, devant
    G.objets(coll, f'plan_quartier_{var}', racine, biseau=0.0012)
    return racine
