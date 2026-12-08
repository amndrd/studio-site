# La ville, le kit : les enseignes suspendues et le bandeau brun de l'immeuble de gauche (scène 1, l'entrée du métro).
# Relevés sur la référence (736 × 345, la caméra en (0, 0, 1,15), f = 613,3 px) :
#   les enseignes : deux longues caisses noires à texte cyan, en haut à gauche ; leurs bords fuient vers le point de fuite (354 ;
#   172,5) : elles sont perpendiculaires à la façade. Sous chacune, contre le mur, un bloc sombre (px 101–106, 58–63, 13–18) et,
#   devant lui, un treillis rayé en biais : chaque enseigne est au bout d'une potence en treillis, dans son plan. La première
#   (Karaoke Utage) : la face +x à x = −4,86, de y = 9,18 à 11,33, de z = 3,60 à 3,91 (2,15 × 0,31 m) ; le treillis de 11,33 à
#   11,78, le bloc de 11,78 au mur. La deuxième (Bar Kurage) à x = −5,69, la troisième (Mahjong Haku, hors de l'image) à −6,57 :
#   leurs blocs sont à 0,85 m les uns des autres. Le dessous des caisses, brun, se voit d'en bas.
#   le bandeau brun : une bavette de tôle, à z = 4,13–4,21 sur toute la façade (px 16 à 20), jusqu'à l'angle (x = −2,92) ; il
#   s'interrompt où passent les gaines des boîtiers (à 2,5 cm du mur : x = −4,446 et −3,936 / −3,878), ses bouts coupés net.
#   A  comme la référence : des afficheurs à LED cyan dans des caisses d'acier brun sombre.
#   B  des caissons lumineux : le cadre d'aluminium, l'acrylique imprimé éclairé de l'intérieur.
#   C  de vieilles enseignes de tôle peinte, plus minces, sans lumière ; la peinture passée, la rouille.
# Les potences, les blocs (les alimentations) et le bandeau sont les mêmes dans les trois. Les faces viennent de
# ville/textures/panneaux_suspendus/<variante> (ville/outils/panneaux_suspendus_faces.py). Tout est inventé.
# usage : import panneaux_suspendus as ps ; ps.panneaux_suspendus('A', coll, y_mur=12.0) ; ps.bandeau(coll, y_mur=12.0)
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl
import armoire
from armoire import G4
import poteau

TEXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'panneaux_suspendus')
XS = (-4.86, -5.69, -6.57)                                          # la face +x de chaque enseigne
YN, YE, ZB, ZT = 9.18, 11.33, 3.60, 3.91                            # le bout, le bout côté mur, le bas, le haut
EP = {'A': 0.12, 'B': 0.12, 'C': 0.06}                              # l'épaisseur des caisses
Y_BLOC = 11.78                                                      # le devant du bloc (le treillis va de YE à Y_BLOC)
ZB_BANDEAU, ZH_BANDEAU, P_BANDEAU = 4.13, 4.21, 0.045               # le bandeau : le bas, le haut, la saillie
X_ANGLE, X_GAUCHE = -2.92, -16.0                                    # ses bouts : l'angle, le bout de l'immeuble
ENCOCHES = ((-4.477, -4.415), (-3.964, -3.850))                     # où passent les gaines (x −4,446, r 19 mm ; −3,936 et −3,878, r 16)

def imprime(*a, **k):
    """armoire.imprime, avec les textures des enseignes."""
    avant, armoire.TEXTURES = armoire.TEXTURES, TEXTURES
    try: return armoire.imprime(*a, **k)
    finally: armoire.TEXTURES = avant

def mats(var):
    mt = cl.materiau; crasse = ((0.14, 0.12, 0.1), 0.4)
    M = dict(noir=mt('ps_noir', (0.012, 0.012, 0.013), 0.5), acier=mt('ps_acier', (0.5, 0.5, 0.49), 0.35, 0.9),
             galva=mt('ps_galva', (0.36, 0.355, 0.345), 0.5, 0.8, sale=crasse, coulures=0.4, rouille=((0.2, 0.1, 0.05), 0.3)),
             bloc=mt('ps_bloc', (0.05, 0.047, 0.047), 0.45, 0.4, sale=crasse, coulures=0.4),
             gaine=mt('ps_gaine', (0.02, 0.02, 0.022), 0.55))
    if var == 'A':
        M['caisse'] = mt('ps_A_caisse', (0.07, 0.045, 0.035), 0.45, 0.35, sale=crasse, coulures=0.4)
        for n in (1, 2, 3): M[f'face_{n}'] = imprime(f'ps_A_led_{n}', 'A', f'led_{n}', (0.02, 0.02, 0.022), 0.35, emit=3.0)
    elif var == 'B':
        M['caisse'] = mt('ps_B_caisse', (0.62, 0.62, 0.6), 0.35, 0.85, sale=crasse, coulures=0.35)
        for n in (1, 2, 3): M[f'face_{n}'] = imprime(f'ps_B_caisson_{n}', 'B', f'caisson_{n}', (0.85, 0.85, 0.83), 0.15, emit=1.8)
    else:
        rouille = ((0.2, 0.1, 0.05), 0.4)
        M['caisse'] = mt('ps_C_caisse', (0.05, 0.11, 0.075), 0.55, 0.25, sale=crasse, coulures=0.6, rouille=rouille)
        for n in (1, 2, 3): M[f'face_{n}'] = imprime(f'ps_C_peinte_{n}', 'C', f'peinte_{n}', (0.75, 0.7, 0.6), 0.55,
                                                       sale=((0.25, 0.22, 0.18), 0.35), coulures=0.5)
    M['bandeau'] = mt('ps_bandeau', (0.11, 0.05, 0.04), 0.5, 0.3, sale=((0.08, 0.06, 0.05), 0.35), coulures=0.5)
    return M

def potence(G, M, xc, y_mur, coll):
    """Le bloc contre le mur (l'alimentation, sur sa platine chevillée) et le treillis de fers ronds jusqu'au bout de l'enseigne."""
    G.boite(M['bloc'], xc - 0.09, xc + 0.09, y_mur - 0.012, y_mur, 3.52, 3.93)                 # la platine
    for dx in (-0.065, 0.065):
        for z in (3.55, 3.90):                                                                   # les chevilles, leurs écrous
            G.cyl(M['acier'], (xc + dx, y_mur - 0.012, z), (xc + dx, y_mur - 0.026, z), 0.008, 6)
            G.cyl(M['acier'], (xc + dx, y_mur - 0.026, z), (xc + dx, y_mur - 0.032, z), 0.0045, 10)
    G.boite(M['bloc'], xc - 0.04, xc + 0.04, Y_BLOC, y_mur - 0.012, 3.55, 3.87)                 # le bloc
    G.boite(M['bloc'], xc - 0.043, xc + 0.043, Y_BLOC - 0.004, Y_BLOC + 0.02, 3.547, 3.873)    # la lèvre du couvercle
    for z in (3.64, 3.81):
        G.cyl(M['acier'], (xc + 0.043, Y_BLOC + 0.008, z), (xc + 0.047, Y_BLOC + 0.008, z), 0.005, 8)   # les vis du couvercle
    # le treillis : deux membrures carrées, des diagonales en fers ronds, une plaque à chaque bout
    y0, y1 = YE + 0.012, Y_BLOC - 0.004
    G.boite(M['galva'], xc - 0.02, xc + 0.02, y0, y1, 3.82, 3.86)
    G.boite(M['galva'], xc - 0.02, xc + 0.02, y0, y1, 3.56, 3.60)
    n = 3; pas = (y1 - y0 - 0.02) / n
    for k in range(n + 1):
        ya = y0 + 0.01 + k * pas
        if k < n:
            yb = ya + pas
            a, b = ((ya, 3.595), (yb, 3.825)) if k % 2 == 0 else ((ya, 3.825), (yb, 3.595))     # soudées dans les membrures
            G.cyl(M['galva'], (xc, a[0], a[1]), (xc, b[0], b[1]), 0.011, 10)
    G.boite(M['galva'], xc - 0.045, xc + 0.045, YE, YE + 0.012, 3.56, ZT)                      # la plaque du bout, boulonnée
    for dx in (-0.03, 0.03):
        for z in (3.58, 3.89):
            G.cyl(M['acier'], (xc + dx, YE + 0.012, z), (xc + dx, YE + 0.022, z), 0.007, 6)
    # le câble de l'enseigne : du dessous du bloc, le long de la membrure basse, dans la plaque du bout
    G.cyl(M['gaine'], (xc - 0.028, Y_BLOC + 0.04, 3.55), (xc - 0.028, Y_BLOC + 0.04, 3.53), 0.009, 10)     # le presse-étoupe
    cl.tube('ps_cable', [(xc - 0.028, Y_BLOC + 0.04, 3.535), (xc - 0.028, Y_BLOC + 0.015, 3.522), (xc - 0.028, Y_BLOC - 0.06, 3.535),
                         (xc - 0.028, YE + 0.06, 3.545), (xc - 0.028, YE + 0.028, 3.56), (xc - 0.028, YE + 0.012, 3.57)],
            0.0065, M['gaine'], coll)

def enseigne(G, M, var, n, xs, coll, racine):
    """La caisse, sa face à chaque côté (la même image, à l'endroit des deux côtés)."""
    e = EP[var]; xb = xs - e; c = M['caisse']
    if var == 'C':                                                  # la tôle peinte double face sur un cadre de cornières
        G.boite(c, xb + 0.0045, xs - 0.0045, YN, YE, ZB, ZT)
        for x0, x1 in ((xs - 0.004, xs), (xb, xb + 0.004)):
            G.boite(c, x0, x1, YN, YE, ZT - 0.012, ZT); G.boite(c, x0, x1, YN, YE, ZB, ZB + 0.012)
            G.boite(c, x0, x1, YN, YN + 0.012, ZB + 0.012, ZT - 0.012); G.boite(c, x0, x1, YE - 0.012, YE, ZB + 0.012, ZT - 0.012)
        for f, x0, x1 in (('+x', xs - 0.0045, xs - 0.004), ('-x', xb + 0.004, xb + 0.0045)):
            poteau.plaque(f'ps_C_face_{n}_{f}', M[f'face_{n}'], x0, x1, YN + 0.012, YE - 0.012, ZB + 0.012, ZT - 0.012, (f,), coll, racine)
        for y in (YN + 0.05, YE - 0.05):                            # les rivets des cornières
            for z in (ZB + 0.006, ZT - 0.006):
                G.cyl(M['acier'], (xs, y, z), (xs + 0.003, y, z), 0.004, 8); G.cyl(M['acier'], (xb, y, z), (xb - 0.003, y, z), 0.004, 8)
        return
    r = 0.025 if var == 'A' else 0.020                              # la largeur du cadre autour de la fenêtre
    G.boite(c, xb + 0.006, xs - 0.006, YN, YE, ZB, ZT)              # le corps
    for x0, x1 in ((xs - 0.005, xs), (xb, xb + 0.005)):             # les cadres des deux faces
        G.boite(c, x0, x1, YN, YE, ZT - r, ZT); G.boite(c, x0, x1, YN, YE, ZB, ZB + r)
        G.boite(c, x0, x1, YN, YN + r, ZB + r, ZT - r); G.boite(c, x0, x1, YE - r, YE, ZB + r, ZT - r)
    for f, x0, x1 in (('+x', xs - 0.006, xs - 0.005), ('-x', xb + 0.005, xb + 0.006)):
        poteau.plaque(f'ps_{var}_face_{n}_{f}', M[f'face_{n}'], x0, x1, YN + r, YE - r, ZB + r, ZT - r, (f,), coll, racine)
    for y in (YN + 0.3, (YN + YE) / 2, YE - 0.3):                   # les trous d'écoulement, dessous
        G.cyl(M['noir'], (xs - e / 2, y, ZB - 0.0005), (xs - e / 2, y, ZB + 0.002), 0.006, 10)
    if var == 'B':                                                  # le joint du capot, sur le dessus et le dessous
        for z0, z1 in ((ZT, ZT + 0.0015), (ZB - 0.0015, ZB)):
            G.boite(M['noir'], xs - e / 2 - 0.002, xs - e / 2 + 0.002, YN + 0.01, YE - 0.01, z0, z1)

def panneaux_suspendus(var, coll, y_mur=12.0):
    M = mats(var); G = G4()
    racine = bpy.data.objects.new(f'panneaux_suspendus_{var}', None); coll.objects.link(racine); cl.RACINE[0] = racine
    for n, xs in enumerate(XS, start=1):
        xc = xs - EP[var] / 2
        enseigne(G, M, var, n, xs, coll, racine)
        potence(G, M, xc, y_mur, coll)
    G.objets(coll, f'panneaux_suspendus_{var}', racine)
    return racine

def bandeau(coll, y_mur=12.0, x0=X_GAUCHE, x1=X_ANGLE, encoches=ENCOCHES, joints=1.82):
    """La bavette de tôle brune : le profil (le devant, le dessus en pente contre le mur), coupée aux gaines ; les couvre-joints."""
    M = mats('A'); G = G4()
    racine = bpy.data.objects.new('bandeau_brun', None); coll.objects.link(racine); cl.RACINE[0] = racine
    yf = y_mur - P_BANDEAU
    prof = [(y_mur, ZB_BANDEAU), (yf + 0.002, ZB_BANDEAU), (yf, ZB_BANDEAU + 0.002), (yf, ZH_BANDEAU - 0.004), (yf + 0.004, ZH_BANDEAU),
            (y_mur, ZH_BANDEAU + 0.022)]
    bornes = [x0] + [b for e in encoches for b in e] + [x1]
    for a, b in zip(bornes[::2], bornes[1::2]):
        G.prisme(M['bandeau'], prof, a, b, axe='x')
        x = a + joints
        while x < b - 0.3:
            if all(not (e[0] - 0.1 < x < e[1] + 0.1) for e in encoches):
                G.prisme(M['bandeau'], [(y_mur, ZB_BANDEAU - 0.003), (yf - 0.002, ZB_BANDEAU - 0.003), (yf - 0.002, ZH_BANDEAU),
                                        (y_mur, ZH_BANDEAU + 0.024)], x - 0.03, x + 0.03, axe='x')
            x += joints
    G.objets(coll, 'bandeau_brun', racine)
    return racine
