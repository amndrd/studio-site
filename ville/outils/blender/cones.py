# La ville, le kit : les cônes devant l'entrée du métro (scène 1), en trois variantes.
# Dans la référence : trois cônes orange unis, sans bande claire, sur une base carrée large. Deux sur la route, la base contre la
# bordure, hauts de 0,48 m ; un sur le trottoir, plus petit (0,41 m, 14 % de moins en largeur comme en hauteur).
#   A  comme la référence : le cône de PVC orange, moulé d'une pièce (la base carrée aux coins arrondis, son rebord, le bourrelet
#      au pied du cône, le trou du sommet), sali et éraflé.
#   B  le cône japonais rouge à deux bandes blanches réfléchissantes, et son lest de caoutchouc noir posé sur la base.
#   C  le cône orange à bande blanche, coiffé d'un panneau sur cône (NO PARKING sur la route, NO BICYCLES sur le trottoir, tournés
#      vers la caméra de la référence) ; une lampe clignotante ambre sur le cône du trottoir.
# Chaque cône est construit autour de son axe, puis posé (x, y, z) et tourné de `angle` degrés.
# Les panneaux de C viennent de ville/textures/cones/C/ (ville/outils/cones_faces.py).
# usage : import cones ; cones.cones('A', coll, [(x, y, z, angle, echelle, panneau), …])
# Retenu le 08/12 : A, les cônes orange unis (le défaut de la scène) ; B et C restent dans le kit.
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl                                           # le matériau sali
from armoire import G4                                              # les boîtes, les tours ; les prismes, les anneaux
from poteau import imprime as _imprime, plaque                     # une plaque imprimée, objet à part

TEXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'cones')
# le cône de la route (échelle 1) : la hauteur, le côté de la base, son épaisseur, le rayon au pied et au sommet
H, S, EB, RB, RT = 0.48, 0.32, 0.035, 0.105, 0.016

def imprime(*a, **k):
    """poteau.imprime, avec les textures des cônes."""
    import poteau
    avant, poteau.TEXTURES = poteau.TEXTURES, TEXTURES
    try: return _imprime(*a, **k)
    finally: poteau.TEXTURES = avant

def mats(var):
    mt = cl.materiau
    sale = ((0.1, 0.085, 0.07), 0.6)
    M = dict(blanc=mt('co_blanc', (0.78, 0.79, 0.79), 0.32, sale=((0.35, 0.33, 0.3), 0.35)),
             caoutchouc=mt('co_caoutchouc', (0.018, 0.018, 0.019), 0.8, sale=((0.08, 0.075, 0.07), 0.35)),
             trou=mt('co_trou', (0.01, 0.006, 0.003), 0.9))
    if var == 'B': M['pvc'] = mt('co_B_pvc', (0.5, 0.028, 0.02), 0.48, sale=sale, coulures=0.2)
    else: M['pvc'] = mt(f'co_{var}_pvc', (0.62, 0.17, 0.012), 0.52, sale=sale, coulures=0.2)
    if var == 'C':
        M['parking'] = imprime('co_C_parking', 'C', 'parking', (0.95, 0.95, 0.93), 0.35, sale=((0.4, 0.38, 0.34), 0.3))
        M['velo'] = imprime('co_C_velo', 'C', 'velo', (0.95, 0.95, 0.93), 0.35, sale=((0.4, 0.38, 0.34), 0.3))
        M['support'] = mt('co_C_support', (0.04, 0.04, 0.042), 0.5)
        M['ambre'] = mt('co_C_ambre', (1.0, 0.45, 0.02), 0.2, emit=3.0)
        M['jaune'] = mt('co_C_jaune', (0.7, 0.5, 0.02), 0.45)
    return M

def rayon(z, k):
    """Le rayon du cône à la hauteur z (au-dessus du sol), à l'échelle k."""
    zb, zt = EB * k, H * k
    return (RB - (RB - RT) * (z - zb) / (zt - zb)) * k

def base(G, m, k):
    """La base carrée aux coins arrondis : la plaque, son rebord en pente, le bourrelet au pied du cône."""
    a, r = S / 2 * k, 0.04 * k
    def carre(a, r, n=6):
        pts = []
        for cx, cy, t0 in ((a - r, a - r, 0), (-a + r, a - r, 90), (-a + r, -a + r, 180), (a - r, -a + r, 270)):
            pts += [(cx + r * math.cos(math.radians(t0 + 90 * i / n)), cy + r * math.sin(math.radians(t0 + 90 * i / n))) for i in range(n + 1)]
        return pts
    G.prisme(m, carre(a, r), 0.0, 0.022 * k, axe='z')
    G.prisme(m, carre(a - 0.012 * k, r - 0.008 * k), 0.022 * k, EB * k, axe='z')
    G.anneau(m, (0, 0, EB * k), (0, 0, 1), RB * k * 0.9, RB * k + 0.016 * k, 0.0, 0.014 * k, n=40, r_out2=RB * k + 0.002 * k)

def corps(G, M, k):
    """Le cône moulé : le flanc lisse, le rebord du sommet, le trou."""
    zb, zt = EB * k, H * k
    prof = [(0.0, zb), (rayon(zb, k), zb)]
    for i in range(1, 9):
        z = zb + (zt - 0.006 * k - zb) * i / 9; prof.append((rayon(z, k), z))
    prof += [(RT * k + 0.0015 * k, zt - 0.004 * k), (RT * k, zt), (RT * k - 0.006 * k, zt), (RT * k - 0.007 * k, zt - 0.03 * k), (0.0, zt - 0.03 * k)]
    G.tour(M['pvc'], (0, 0, 0), (0, 0, 1), prof, n=40)                       # le trou : une coupe de 3 cm au sommet
    G.tour(M['trou'], (0, 0, zt - 0.03 * k + 0.0003), (0, 0, 1), [(RT * k - 0.0075 * k, 0), (0.0, 0.0002)], n=24)

def bande(G, m, k, z0, z1):
    """Une bande réfléchissante : un manchon de 1,5 mm sur le flanc, de z0 à z1."""
    G.tour(m, (0, 0, 0), (0, 0, 1), [(rayon(z0, k) + 0.0015, z0 * 1.0), (rayon(z1, k) + 0.0015, z1)], n=40)

def cone(var, M, coll, racine, nom, x, y, z, angle, k=1.0, panneau=None):
    G = G4(); Gp = G4()
    base(G, M['pvc'], k)
    corps(G, M, k)
    if var == 'B':
        bande(G, M['blanc'], k, 0.30 * k, 0.37 * k); bande(G, M['blanc'], k, 0.18 * k, 0.225 * k)
        zl = EB * k                                                            # le lest, posé sur la base
        G.anneau(M['caoutchouc'], (0, 0, zl), (0, 0, 1), RB * k + 0.02 * k, S / 2 * k - 0.005, 0.0, 0.05 * k,
                 n=48, r_out2=S / 2 * k - 0.016)
    if var == 'C':
        bande(G, M['blanc'], k, 0.20 * k, 0.27 * k)
    objs = G.objets(coll, f'cone_{var}_{nom}', parent=racine, biseau=0.0015)
    if var == 'C' and panneau:
        # le panneau sur cône : la plaque penchée comme le flanc, à 2,2 cm de lui, tournée vers −y ; son collier, sa patte
        alpha = math.atan((RB - RT) / (H - EB)); zc = min(0.30 * k, H * k - 0.012 - 0.135 * math.cos(alpha))
        d = rayon(zc, k) + 0.022
        zr = zc + 0.07; rr = rayon(zr, k)
        Gp.anneau(M['support'], (0, 0, zr), (0, 0, 1), rr + 0.0005, rr + 0.005, 0.0, 0.02, n=32)          # touche le flanc par son bord bas
        yp = -d + (zr + 0.015 * k - zc) * math.tan(alpha)                      # le dos de la plaque, à la hauteur de la patte
        Gp.boite(M['support'], -0.02, 0.02, yp + 0.0005, -rr - 0.005, zr + 0.004 * k, zr + 0.026 * k)
        objs += Gp.objets(coll, f'cone_{var}_{nom}_support', parent=racine, biseau=0.0006)
        p = plaque(f'cone_{var}_{nom}_panneau', M[panneau], -0.11, 0.11, -0.004, 0.0, -0.135, 0.135, ('-y',), coll, racine)
        p.location = (0, -d + 0.0, zc); p.rotation_euler = (-alpha, 0, 0)
        objs.append(p)
    if var == 'C' and panneau == 'velo':
        # la lampe clignotante, sur le sommet : son ergot dans le trou, le culot noir, le globe ambre, le chapeau
        zt = H * k; Gl = G4()
        Gl.cyl(M['support'], (0, 0, zt - 0.02), (0, 0, zt + 0.004), 0.008, 12)
        Gl.tour(M['support'], (0, 0, zt), (0, 0, 1), [(0.0, 0), (0.034, 0), (0.034, 0.022), (0.03, 0.026), (0.0, 0.026)], n=28)
        Gl.tour(M['ambre'], (0, 0, zt + 0.026), (0, 0, 1), [(0.03, 0), (0.03, 0.05), (0.0, 0.05)], n=28)
        Gl.tour(M['jaune'], (0, 0, zt + 0.076), (0, 0, 1), [(0.033, 0), (0.033, 0.012), (0.02, 0.02), (0.0, 0.022)], n=28)
        objs += Gl.objets(coll, f'cone_{var}_{nom}_lampe', parent=racine, biseau=0.0008)
    # poser le cône : chaque objet tourne autour de l'axe du cône, puis va en (x, y, z)
    from mathutils import Matrix
    T = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(angle), 4, 'Z')
    for o in objs: o.matrix_world = T @ o.matrix_basis
    return objs

def poses_scene(var, bordure=6.97, trottoir=0.15):
    """Les trois cônes de la référence : deux sur la route, la base à 1 cm de la bordure ; le petit sur le trottoir. Ceux de C sont
    tournés vers la caméra de la référence (en x = 0, y = 0), pour leur panneau ; ceux de A et B un peu de travers."""
    out = []
    for x, y, z, k, tourne, panneau in ((-3.684, None, 0.0, 1.0, 8, 'parking'), (-3.153, None, 0.0, 1.0, -5, 'parking'),
                                        (-3.266, 7.66, trottoir, 0.86, 15, 'velo')):
        a = None
        for _ in range(3):                                                    # l'angle de C dépend de y, y de l'angle (la bordure)
            a = math.degrees(math.atan2(-x, y or 6.75)) if var == 'C' else tourne
            if y is None or z == 0.0:
                e = S / 2 * k * (abs(math.cos(math.radians(a))) + abs(math.sin(math.radians(a))))
                y = bordure - 0.01 - e
        out.append((x, y, z, a, k, panneau if var == 'C' else None))
    return out

def cones(var, coll, poses):
    """poses : [(x, y, z, angle, échelle, panneau), …] ; le panneau ('parking', 'velo' ou None) ne sert qu'à C."""
    M = mats(var)
    racine = bpy.data.objects.new(f'cones_{var}', None); coll.objects.link(racine)
    for i, (x, y, z, angle, k, panneau) in enumerate(poses):
        cone(var, M, coll, racine, str(i), x, y, z, angle, k, panneau)
    return racine
