# La ville, le kit : les boîtiers, les gaines et les câbles du mur de l'immeuble de gauche (scène 1, l'entrée du métro).
# Relevés sur la référence (736 × 345, la caméra en (0, 0, 1,15), f = 613,3 px), chacun projeté sur le plan de sa face avant :
#   E1  le coffret du haut : x −4,06 à −3,58, z 3,10 à 3,81, la face à y = 11,80 ; une fente sombre verticale, un bas brun rouillé ;
#       deux tubes montent de son dessus, un évent pointe à droite ; un câble sort d'un tube au-dessus de lui, fait une boucle
#       d'égouttage à sa gauche (jusqu'à z 2,95) et rentre par-dessous ; deux tubes descendent de son dessous vers C1 et C2.
#   E2  le coffret du bas : x −5,15 à −4,61, z 1,70 à 2,39, la face à 11,82 ; une fente sombre, un voyant vert en bas de la fente.
#   E3  une petite boîte sous E2 : x −5,18 à −4,89, z 1,24 à 1,41.
#   A   la boîte au pied de la grande gaine (x −4,45, qui monte au-dessus de l'image) : x −4,55 à −4,28, z 2,01 à 2,36 ;
#       une petite fenêtre sombre, un câble en crochet dessous.
#   B, C1, C2  trois petites boîtes sous E1 : B x −4,09 à −3,89, z 2,13 à 2,54 ; C1 et C2 x −3,88 à −3,58, z 2,11 à 2,30, des
#       presse-étoupes dessous et un câble en boucle de B à C2 (jusqu'à z 1,91).
#   K1, K2  deux câbles noirs qui pendent du haut, en boucle (le bas à z 3,84), devant la gaine, et remontent vers les tubes de E1 :
#       ils viennent de crochets sur la façade, au-dessus de l'image, et finissent dans une boîte de tirage en haut des tubes.
# Les gaines passent à 2,5 cm du mur ; le bandeau brun de la façade (à z 4,14–4,22, pas encore fait) devra leur laisser la place.
#   A  comme la référence : des coffrets d'acier gris, les gaines d'acier sombre, les câbles qui pendent.
#   B  les compteurs électriques : E1 devient le panneau des deux compteurs communicants (Minato Keiki), E2 le tableau
#      électrique beige, les boîtes et les gaines en PVC gris ; les câbles tenus plus court.
#   C  le gaz : E1 devient un chauffe-eau à gaz (Nagi) et son cache-tuyaux, B le compteur de gaz (Hotaru Gas) sur sa colonne jaune,
#      C2 la prise étanche du chauffe-eau ; les câbles du haut entrent dans le mur par un fourreau.
# Les faces imprimées viennent de ville/textures/compteurs/<variante> (ville/outils/compteurs_faces.py). Tout est inventé.
# usage : import compteurs ; compteurs.compteurs('A', coll)
# Retenu le 08/12 : A, les coffrets gris, les gaines sombres, les deux câbles qui pendent devant la gaine (le défaut de la scène) ; B et C restent dans le kit.
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl                                           # le matériau sali, les tubes
from armoire import G4                                              # les boîtes, les cylindres, les anneaux, les tours
import poteau                                                       # les plaques imprimées

TEXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'compteurs')
RG, RP = 0.019, 0.016                                               # les rayons de la grande gaine et des tubes

def imprime(*a, **k):
    """poteau.imprime, avec les textures des boîtiers."""
    avant, poteau.TEXTURES = poteau.TEXTURES, TEXTURES
    try: return poteau.imprime(*a, **k)
    finally: poteau.TEXTURES = avant

def mats(var):
    mt = cl.materiau
    crasse = ((0.16, 0.14, 0.12), 0.45)
    M = dict(noir=mt('cp_noir', (0.012, 0.012, 0.013), 0.45, sale=((0.08, 0.075, 0.07), 0.25)),
             vitre=mt('cp_vitre', (0.006, 0.007, 0.008), 0.12),
             vert=mt('cp_vert', (0.2, 1.0, 0.45), 0.3, emit=6.0),
             acier=mt('cp_acier', (0.5, 0.5, 0.49), 0.35, 0.9),
             joint=mt('cp_joint', (0.03, 0.03, 0.032), 0.6),
             cable=mt('cp_cable', (0.014, 0.014, 0.015), 0.42, sale=((0.1, 0.09, 0.08), 0.2)))
    if var == 'A':
        M['tole'] = mt('cp_A_tole', (0.34, 0.33, 0.32), 0.5, 0.15, sale=crasse, coulures=0.55)
        M['brun'] = mt('cp_A_brun', (0.085, 0.05, 0.035), 0.65, 0.1, sale=crasse, rouille=((0.16, 0.08, 0.04), 0.4))
        M['gaine'] = mt('cp_A_gaine', (0.05, 0.052, 0.056), 0.45, 0.5, sale=crasse, coulures=0.3)
    elif var == 'B':
        M['tole'] = mt('cp_B_tole', (0.58, 0.56, 0.5), 0.45, 0.0, sale=crasse, coulures=0.45)
        M['pvc'] = mt('cp_B_pvc', (0.36, 0.37, 0.37), 0.5, 0.0, sale=crasse, coulures=0.35)
        M['gaine'] = M['pvc']
        M['compteur'] = mt('cp_B_compteur', (0.82, 0.83, 0.8), 0.35, sale=((0.3, 0.28, 0.25), 0.3))
        M['cadran_1'] = imprime('cp_B_cadran_1', 'B', 'compteur_1', (0.82, 0.83, 0.8), 0.3)
        M['cadran_2'] = imprime('cp_B_cadran_2', 'B', 'compteur_2', (0.82, 0.83, 0.8), 0.3)
        M['tableau'] = imprime('cp_B_tableau', 'B', 'tableau', (0.9, 0.9, 0.88), 0.35)
        M['danger'] = imprime('cp_B_danger', 'B', 'danger', (0.9, 0.7, 0.1), 0.4)
        M['cache'] = mt('cp_B_cache', (0.1, 0.105, 0.11), 0.45)
    else:
        M['tole'] = mt('cp_C_tole', (0.34, 0.33, 0.32), 0.5, 0.15, sale=crasse, coulures=0.55)
        M['gaine'] = mt('cp_C_gaine', (0.05, 0.052, 0.056), 0.45, 0.5, sale=crasse, coulures=0.3)
        M['chauffe'] = imprime('cp_C_chauffe', 'C', 'chauffe_eau', (0.66, 0.65, 0.61), 0.4, sale=((0.3, 0.28, 0.25), 0.35))
        M['chauffe_corps'] = mt('cp_C_chauffe_corps', (0.66, 0.65, 0.61), 0.4, sale=((0.3, 0.28, 0.25), 0.35), coulures=0.5)
        M['gaz'] = imprime('cp_C_gaz', 'C', 'gaz', (0.75, 0.76, 0.73), 0.35)
        M['gaz_corps'] = mt('cp_C_gaz_corps', (0.62, 0.63, 0.6), 0.4, sale=crasse, coulures=0.3)
        M['jaune'] = mt('cp_C_jaune', (0.75, 0.52, 0.04), 0.45, sale=crasse, coulures=0.3)
        M['ruban'] = imprime('cp_C_ruban', 'C', 'ruban', (0.75, 0.52, 0.04), 0.45)
        M['isolant'] = mt('cp_C_isolant', (0.72, 0.71, 0.66), 0.6, sale=crasse, coulures=0.4)
        M['prise'] = mt('cp_C_prise', (0.7, 0.7, 0.68), 0.45, sale=crasse)
    if var != 'B':
        M['etiq_bas'] = imprime(f'cp_{var}_etiq_bas', var, 'etiquette_bas', (0.75, 0.75, 0.72), 0.35, 0.4)
    if var == 'A':
        M['etiq_haut'] = imprime('cp_A_etiq_haut', 'A', 'etiquette_haut', (0.75, 0.75, 0.72), 0.35, 0.4)
    return M

# ── les pièces ──
def coffret(G, m, x0, x1, z0, z1, yf, y_mur, couvercle=True, pattes=True, vis=True, M=None):
    """Un coffret d'acier plié contre le mur : le corps, le couvercle qui déborde (le larmier), les pattes vissées sur les flancs,
    les vis de la face."""
    G.boite(m, x0, x1, yf, y_mur, z0, z1)
    if couvercle:
        G.boite(m, x0 - 0.006, x1 + 0.006, yf - 0.008, y_mur, z1, z1 + 0.009)
    if pattes:
        for x, sx in ((x0, -1), (x1, 1)):
            for z in (z0 + (z1 - z0) * 0.22, z0 + (z1 - z0) * 0.78):
                a, b = (x - 0.032, x) if sx < 0 else (x, x + 0.032)
                G.boite(m, a, b, y_mur - 0.003, y_mur, z - 0.022, z + 0.022)
                G.cyl(M['acier'], (x + sx * 0.019, y_mur - 0.003, z), (x + sx * 0.019, y_mur - 0.006, z), 0.0045, 10)
    if vis:
        for x in (x0 + 0.015, x1 - 0.015):
            for z in (z0 + 0.015, z1 - 0.015):
                G.cyl(M['acier'], (x, yf, z), (x, yf - 0.002, z), 0.0035, 8)

def presse(G, m, x, y, z, r=0.009):
    """Un presse-étoupe sous une boîte (z : la face du dessous)."""
    G.tour(m, (x, y, z), (0, 0, -1), [(r + 0.004, 0.0), (r + 0.004, 0.008), (r + 0.002, 0.011), (r, 0.011), (r, 0.022), (0.0, 0.022)], n=16)

def gaine(G, M, m, x, y_mur, za, zb, r, selles=(), manchons=()):
    """Une gaine verticale à r + 6 mm du mur, de za à zb : ses selles vissées, ses manchons."""
    y = y_mur - r - 0.006
    G.cyl(m, (x, y, za), (x, y, zb), r, 16)
    for z in selles:
        G.anneau(m, (x, y, z), (0, 0, 1), r + 0.0005, r + 0.003, -0.011, 0.011, n=20)
        for sx in (-1, 1):
            a, b = sorted((x + sx * (r + 0.003), x + sx * (r + 0.021)))
            G.boite(m, a, b, y_mur - 0.003, y_mur, z - 0.011, z + 0.011)
            G.cyl(M['acier'], ((a + b) / 2, y_mur - 0.003, z), ((a + b) / 2, y_mur - 0.0055, z), 0.004, 8)
        G.boite(m, x - r - 0.003, x - r - 0.0005, y, y_mur - 0.003, z - 0.011, z + 0.011)
        G.boite(m, x + r + 0.0005, x + r + 0.003, y, y_mur - 0.003, z - 0.011, z + 0.011)
    for z in manchons:
        G.anneau(m, (x, y, z), (0, 0, 1), r + 0.0005, r + 0.004, -0.028, 0.028, n=20)
    return y

def cloche(G, m, mn, x, y, z, r):
    """Le bout d'une gaine qui finit en l'air, tourné vers le bas : une cloche (pour que l'eau n'entre pas), son fond sombre."""
    G.tour(m, (x, y, z), (0, 0, 1), [(r + 0.009, 0.0), (r + 0.009, 0.03), (r + 0.002, 0.05), (0.0, 0.05)], n=20)
    G.cyl(mn, (x, y, z - 0.0004), (x, y, z - 0.001), r + 0.006, 16)

def cable(nom, pts, M, coll, r=0.0065, m=None):
    return cl.tube(nom, pts, r, m or M['cable'], coll)

# ── l'ensemble ──
def compteurs(var, coll, y_mur=12.0):
    M = mats(var); G = G4(); Gi = G4()
    racine = bpy.data.objects.new(f'compteurs_{var}', None); coll.objects.link(racine); cl.RACINE[0] = racine
    dy = y_mur - 12.0
    Y = lambda y: y + dy
    W = y_mur
    plaques = []
    def plaque(nom, m, x0, x1, z0, z1, yf):
        plaques.append(poteau.plaque(f'compteurs_{var}_{nom}', m, x0, x1, yf - 0.0015, yf, z0, z1, ('-y',), coll, racine))

    tole = M['tole']; gm = M['gaine']
    # ── E1, le coffret du haut (A), le panneau des compteurs (B), le chauffe-eau (C) ──
    e1 = (-4.06, -3.58, 3.10, 3.81)
    if var == 'A':
        x0, x1, z0, z1 = e1; yf = Y(11.80)
        G.boite(M['brun'], x0, x1, yf, W, z0, z0 + 0.04)                            # le bas rouillé
        coffret(G, tole, x0, x1, z0 + 0.04, z1, yf, W, M=M)
        G.boite(M['vitre'], -3.771, -3.713, yf - 0.002, yf, 3.20, 3.74)               # la fente sombre
        G.boite(M['joint'], -3.775, -3.709, yf - 0.0012, yf, 3.196, 3.744)
        plaque('etiq_haut', M['etiq_haut'], -4.035, -3.885, 3.60, 3.686, yf)
    elif var == 'B':
        x0, x1, z0, z1 = -4.08, -3.56, 3.05, 3.86
        coffret(G, tole, x0, x1, z0, z1, W - 0.018, W, couvercle=False, M=M)       # le panneau de fond
        for k, (a, nom) in enumerate(((-4.04, 'cadran_1'), (-3.77, 'cadran_2'))):
            b = a + 0.17; yf = W - 0.018 - 0.11
            G.boite(M['compteur'], a, b, yf, W - 0.018, 3.46, 3.72)                 # le compteur
            G.boite(M['cache'], a + 0.01, b - 0.01, yf + 0.01, W - 0.018, 3.38, 3.46)    # le cache-bornes
            G.cyl(M['acier'], ((a + b) / 2, yf + 0.01, 3.40), ((a + b) / 2, yf + 0.005, 3.40), 0.004, 8)   # son scellé
            plaque(nom, M[nom], a, b, 3.48, 3.72, yf)
        plaque('danger', M['danger'], -3.70, -3.62, 3.12, 3.21, W - 0.018)
    else:
        x0, x1, z0, z1 = e1; yf = Y(11.76)
        G.boite(M['chauffe_corps'], x0, x1, yf, W, z0, z1)
        G.boite(M['chauffe_corps'], x0 - 0.004, x1 + 0.004, yf - 0.004, W, z1 - 0.004, z1 + 0.006)     # le dessus
        G.boite(M['noir'], x0 + 0.05, x1 - 0.05, yf - 0.002, yf, 3.65, 3.76)                          # la grille d'évacuation
        for z in (3.665, 3.69, 3.715, 3.74):
            G.boite(M['chauffe_corps'], x0 + 0.05, x1 - 0.05, yf - 0.008, yf - 0.002, z, z + 0.008)
        G.boite(M['joint'], x0, x1, yf - 0.0006, yf, 3.615, 3.618)                                   # le joint du panneau
        plaques.append(poteau.plaque(f'compteurs_{var}_face', M['chauffe'], x0 + 0.01, x1 - 0.01, yf - 0.0012, yf, 3.33, 3.53, ('-y',), coll, racine))
        # le cache-tuyaux, en trapèze, sous le chauffe-eau
        G.prisme(M['chauffe_corps'], [(-4.02, W), (-4.02, W - 0.17), (-3.62, W - 0.17), (-3.62, W)], 2.66, 3.10, axe='z')
        G.boite(M['joint'], -4.02, -3.62, W - 0.1706, W - 0.17, 3.06, 3.063)
    # les deux tubes qui montent de E1 et la boîte de tirage en haut ; l'évent
    yp1 = gaine(G, M, gm, -3.936, W, 3.93, 5.45, RP, selles=(4.45, 5.1))
    cloche(G, gm, M['noir'], -3.936, yp1, 3.90, RP)
    yp2 = gaine(G, M, gm, -3.878, W, 3.819 if var == 'A' else 3.93, 5.45, RP, selles=(4.45, 5.1))
    if var != 'A': cloche(G, gm, M['noir'], -3.878, yp2, 3.90, RP)
    coffret(G, gm if var == 'B' else tole, -4.03, -3.79, 5.45, 5.66, W - 0.12, W, couvercle=True, pattes=False, M=M)
    if var == 'A':
        G.cyl(gm, (-3.712, Y(11.90), 3.818), (-3.712, Y(11.90), 3.97), 0.009, 12)                     # l'évent et son chapeau
        G.tour(gm, (-3.712, Y(11.90), 3.97), (0, 0, 1), [(0.019, 0.0), (0.019, 0.01), (0.012, 0.018), (0.0, 0.021)], n=16)
    # le câble qui sort du tube 1 : la boucle d'égouttage à gauche de E1
    if var != 'B':
        fin = [(-4.0, Y(11.90), 3.07), (-4.0, Y(11.90), 3.10 - 0.022)] if var == 'A' else [(-4.131, Y(11.93), 2.99), (-4.131, Y(11.98), 3.0), (-4.131, W, 3.0)]
        bas = [(-4.10, Y(11.90), 2.965), (-4.05, Y(11.90), 2.945), (-4.01, Y(11.90), 2.98)] if var == 'A' else [(-4.125, Y(11.90), 3.05)]
        cable(f'compteurs_{var}_boucle', [(-3.936, yp1, 3.92), (-3.98, Y(11.95), 3.875), (-4.07, Y(11.92), 3.86), (-4.115, Y(11.90), 3.80),
                                          (-4.125, Y(11.90), 3.5), (-4.125, Y(11.90), 3.1)] + bas + fin, M, coll)
        if var == 'A': presse(G, M['noir'], -4.0, Y(11.90), 3.10)
        else:                                                                                         # le fourreau dans le mur
            G.anneau(M['noir'], (-4.125, W, 3.0), (0, 1, 0), 0.016, 0.03, -0.014, 0.0, n=24)
            cable(f'compteurs_{var}_boucle_2', [(-3.878, yp2, 3.92), (-3.92, Y(11.95), 3.87), (-4.04, Y(11.93), 3.85), (-4.095, Y(11.915), 3.78),
                                                (-4.112, Y(11.915), 3.4), (-4.116, Y(11.92), 3.05), (-4.119, Y(11.96), 3.005), (-4.119, W, 3.0)], M, coll)
    else:                                                                                             # B : les câbles des tubes aux compteurs
        cable('compteurs_B_entree_1', [(-3.936, yp1, 3.92), (-3.936, yp1, 3.89), (-3.945, Y(11.95), 3.80), (-3.955, Y(11.93), 3.74), (-3.955, Y(11.93), 3.715)], M, coll)
        cable('compteurs_B_entree_2', [(-3.878, yp2, 3.92), (-3.878, yp2, 3.89), (-3.83, Y(11.95), 3.80), (-3.70, Y(11.93), 3.76), (-3.685, Y(11.93), 3.715)], M, coll)

    # ── les boîtes sous E1 et les tubes qui y descendent ──
    if var == 'A':
        coffret(G, tole, -4.087, -3.894, 2.128, 2.535, Y(11.88), W, pattes=False, M=M)                # B
        for x0, x1 in ((-3.875, -3.759), (-3.748, -3.583)):
            coffret(G, tole, x0, x1, 2.109, 2.302, Y(11.88), W, pattes=False, M=M)                     # C1, C2
        for x in (-3.817, -3.666):
            gaine(G, M, gm, x, W, 2.311, 3.10, RP, selles=(2.70,))
            presse(G, M['noir'], x, Y(11.94), 2.109, 0.007)
        presse(G, M['noir'], -4.06, Y(11.94), 2.128, 0.007); presse(G, M['noir'], -3.91, Y(11.94), 2.128, 0.007)
        cable('compteurs_A_boucle_bas', [(-3.91, Y(11.94), 2.105), (-3.905, Y(11.935), 2.0), (-3.86, Y(11.93), 1.925), (-3.78, Y(11.93), 1.91),
                                         (-3.70, Y(11.93), 1.93), (-3.668, Y(11.935), 2.01), (-3.666, Y(11.94), 2.086)], M, coll)
        cable('compteurs_A_bout', [(-4.06, Y(11.94), 2.105), (-4.06, Y(11.94), 2.05), (-4.064, Y(11.94), 2.03)], M, coll)
    elif var == 'B':
        pvc = M['pvc']
        coffret(G, pvc, -4.087, -3.894, 2.128, 2.535, Y(11.88), W, couvercle=False, pattes=False, M=M)
        coffret(G, pvc, -3.748, -3.583, 2.109, 2.302, Y(11.88), W, couvercle=False, pattes=False, M=M)
        gaine(G, M, pvc, -3.955, W, 2.535, 3.03, RP, selles=(2.80,))
        gaine(G, M, pvc, -3.666, W, 2.302, 3.03, RP, selles=(2.70,))
        for x in (-3.955, -3.666):                                                                   # les raccords sous le panneau
            G.anneau(pvc, (x, W - RP - 0.006, 3.03), (0, 0, 1), RP - 0.002, RP + 0.005, 0.0, 0.02, n=20)
    else:
        # le compteur de gaz : son corps, son cadran, la colonne jaune qui monte du sol, son robinet ; le tube vers le chauffe-eau
        x0, x1, yf = -4.09, -3.89, Y(11.86)
        G.boite(M['gaz_corps'], x0, x1, yf, W - 0.03, 2.14, 2.44)
        plaque('gaz', M['gaz'], x0 + 0.005, x1 - 0.005, 2.18, 2.40, yf)
        yj = gaine(G, M, M['jaune'], -4.06, W, 0.15, 2.14, 0.014, selles=(0.7, 1.4))
        gaine(G, M, M['jaune'], -3.95, W, 2.44, 2.66, 0.014)
        for x, z, a0, a1 in ((-4.06, 2.14, -0.03, 0.0), (-3.95, 2.44, 0.0, 0.03)):                    # les raccords
            G.anneau(M['gaz_corps'], (x, yj, z), (0, 0, 1), 0.0142, 0.021, a0, a1, n=20)
        G.boite(M['gaz_corps'], -4.0, -3.98, W - 0.03, W, 2.28, 2.30)                                 # la patte du compteur
        G.cyl(M['jaune'], (-4.06, yj, 1.86), (-4.06, yj, 1.94), 0.022, 16)                            # le robinet, son levier
        G.cyl(M['noir'], (-4.06, yj - 0.022, 1.90), (-4.06, yj - 0.06, 1.90), 0.007, 10)
        G.boite(M['noir'], -4.10, -4.02, yj - 0.068, yj - 0.056, 1.89, 1.91)
        plaques.append(poteau.plaque('compteurs_C_ruban', M['ruban'], -4.06 - 0.035, -4.06 + 0.035, yj - 0.0162, yj - 0.0142, 1.05, 1.0755, ('-y',), coll, racine))
        # les tuyaux d'eau sous le cache, qui rentrent dans le mur (calorifugés)
        for x in (-3.86, -3.78, -3.70):
            cl.tube(f'compteurs_C_eau_{x}', [(x, W - 0.06, 2.66), (x, W - 0.06, 2.60), (x, W - 0.03, 2.57), (x, W, 2.57)], 0.0125, M['isolant'], coll)
        # la prise étanche du chauffe-eau, son câble
        coffret(G, M['prise'], -3.748, -3.583, 2.109, 2.302, Y(11.90), W, couvercle=True, pattes=False, M=M)
        G.boite(M['prise'], -3.73, -3.60, Y(11.90) - 0.04, Y(11.90), 2.24, 2.26)                      # le volet
        cable('compteurs_C_prise', [(-3.66, W - 0.06, 2.66), (-3.66, Y(11.93), 2.55), (-3.64, Y(11.86), 2.40), (-3.665, Y(11.845), 2.30),
                                    (-3.665, Y(11.845), 2.235), (-3.665, Y(11.88), 2.22)], M, coll, r=0.005, m=M['prise'])
        G.boite(M['prise'], -3.68, -3.65, Y(11.875), Y(11.90), 2.20, 2.235)                            # la fiche

    # ── E2, le coffret du bas (A, C), le tableau électrique (B) ; E3 sous lui ──
    x0, x1, z0, z1 = -5.146, -4.606, 1.699, 2.393
    yf = Y(11.82 if var != 'B' else 11.84)
    coffret(G, tole, x0, x1, z0, z1, yf, W, M=M)
    for a, b, c, d in ((x0 + 0.018, x1 - 0.018, z0 + 0.018, z0 + 0.021), (x0 + 0.018, x1 - 0.018, z1 - 0.021, z1 - 0.018),
                       (x0 + 0.018, x0 + 0.021, z0 + 0.018, z1 - 0.018), (x1 - 0.021, x1 - 0.018, z0 + 0.018, z1 - 0.018)):
        G.boite(M['joint'], a, b, yf - 0.0006, yf, c, d)                                               # le joint de la porte
    G.cyl(M['acier'], (-5.10, yf, 1.84), (-5.10, yf - 0.007, 1.84), 0.009, 16)                         # la serrure
    G.boite(M['noir'], -5.1012, -5.0988, yf - 0.0074, yf - 0.0068, 1.834, 1.846)
    if var != 'B':
        G.boite(M['vitre'], -4.857, -4.780, yf - 0.002, yf, 1.75, 2.335)                              # la fente, le voyant
        G.boite(M['joint'], -4.861, -4.776, yf - 0.0012, yf, 1.746, 2.339)
        G.cyl(M['vert'], (-4.8185, yf - 0.002, 1.768), (-4.8185, yf - 0.0045, 1.768), 0.0055, 12)
        plaque('etiq_bas', M['etiq_bas'], -5.12, -4.97, 2.26, 2.346, yf)
    else:
        plaque('tableau', M['tableau'], -5.026, -4.726, 2.24, 2.33, yf)
        for k in range(6):                                                                            # les ouïes
            z = 1.78 + k * 0.022
            G.boite(M['cache'], -4.98, -4.77, yf - 0.002, yf, z, z + 0.008)
        G.cyl(M['vert'], (-4.66, yf, 1.76), (-4.66, yf - 0.0035, 1.76), 0.0055, 12)
    x0, x1, z0, z1 = -5.181, -4.890, 1.237, 1.412
    coffret(G, tole, x0, x1, z0, z1, Y(11.90), W, pattes=False, M=M)
    gaine(G, M, gm, -5.10, W, 1.435, 1.699, 0.011)                                                    # le flexible vers E2, son raccord
    G.anneau(gm, (-5.10, W - 0.017, 1.421), (0, 0, 1), 0.0105, 0.016, 0.0, 0.014, n=16)

    # ── la boîte au pied de la grande gaine, la gaine, son crochet ──
    x0, x1, z0, z1 = -4.548, -4.277, 2.011, 2.360
    coffret(G, gm if var == 'B' else tole, x0, x1, z0, z1, Y(11.87), W, pattes=False, M=M)
    if var != 'B':
        G.boite(M['vitre'], -4.51, -4.452, Y(11.87) - 0.002, Y(11.87), 2.108, 2.302)
    yg = gaine(G, M, gm, -4.446, W, z1 + 0.009, 5.35, RG, selles=(2.75, 3.55, 4.6, 5.1), manchons=(3.38, 4.0))
    coffret(G, gm if var == 'B' else tole, -4.56, -4.33, 5.35, 5.6, W - 0.12, W, pattes=False, M=M)
    presse(G, M['noir'], -4.43, Y(11.93), z0, 0.008)
    cable(f'compteurs_{var}_crochet', [(-4.43, Y(11.93), 1.99), (-4.43, Y(11.93), 1.92), (-4.415, Y(11.94), 1.878), (-4.39, Y(11.96), 1.895),
                                        (-4.385, Y(11.985), 1.93), (-4.385, W, 1.935)], M, coll)
    G.anneau(M['noir'], (-4.385, W, 1.935), (0, 1, 0), 0.0068, 0.016, -0.008, 0.0, n=16)

    # ── les câbles qui pendent du haut : des crochets sur la façade, la boucle devant la gaine, la boîte de tirage ──
    creux = {'A': (3.843, 3.93), 'B': (4.32, 4.38), 'C': (3.80, 3.90)}[var]
    for k, (dx, bas) in enumerate(zip((0.0, 0.05), creux)):
        yc = Y(11.84 + 0.012 * k)
        rk = 0.0075 - 0.0015 * k; yk = Y(11.906 + 0.016 * k); zk = 5.389 + rk + 0.0005              # sur le bras des crochets
        pts = [(-7.6, W, 5.43), (-7.5, Y(11.93), 5.42), (-7.0, yk, zk), (-6.5, yk, zk - 0.05), (-6.0, yk, zk), (-5.56, yk, zk - 0.045),
               (-5.12, yk, zk), (-4.99 + dx, yc, 5.1), (-4.94 + dx, yc, 4.75), (-4.92 + dx, yc, 4.48)]
        if var == 'B':
            pts += [(-4.75 + dx, yc, bas + 0.1), (-4.50 + dx, yc, bas), (-4.25 + dx, yc, bas + 0.06), (-4.05 + dx, yc, 4.6)]
        else:
            pts += [(-4.70 + dx, yc, bas + 0.21), (-4.50 + dx, yc, bas + 0.03), (-4.38 + dx, yc, bas), (-4.24 + dx, yc, bas + 0.045),
                    (-4.10 + dx * 0.5, yc, bas + 0.28), (-3.99, yc, 4.45)]
        pts += [(-3.97 + 0.04 * k, Y(11.90), 5.0), (-3.96 + 0.05 * k, Y(11.92), 5.43), (-3.96 + 0.05 * k, Y(11.92), 5.452)]
        cable(f'compteurs_{var}_pendant_{k}', pts, M, coll, r=rk)
    for x in (-7.0, -6.0, -5.12):                                                                     # les crochets
        G.boite(M['acier'], x - 0.012, x + 0.012, W - 0.004, W, 5.37, 5.47)
        G.cyl(M['acier'], (x, W - 0.004, 5.45), (x, Y(11.89), 5.45), 0.004, 8)
        G.cyl(M['acier'], (x, Y(11.89), 5.45), (x, Y(11.89), 5.38), 0.004, 8)
        G.cyl(M['acier'], (x, Y(11.89), 5.385), (x, Y(11.93), 5.385), 0.004, 8)
    for x in (-3.96, -3.91):
        presse(G, M['noir'], x, Y(11.92), 5.45, 0.008)

    G.objets(coll, f'compteurs_{var}', racine, biseau=0.0012)
    cl.RACINE[0] = None
    return racine
