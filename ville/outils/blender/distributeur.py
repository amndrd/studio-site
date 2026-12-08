# La ville, le kit : le distributeur de gauche, contre l'immeuble de gauche (scène 1, l'entrée du métro), entre le rideau de fer et
# les compteurs, en trois variantes.
# Dans la référence : une machine grise étroite (0,83 m de large, 0,30 m de profondeur, 2,33 m de haut), sous un chapeau qui
# déborde ; un fronton gris uni, un trait clair sous le chapeau ; entre 1,42 et 1,53 m, une visière qui avance de 25 cm entre deux
# joues ; dessous, un écran sombre en retrait, aux lignes vert d'eau ; sous l'écran, à droite, un petit lecteur noir ; une lampe
# rouge au-dessus de la visière, à droite. Le bas est caché par la barrière.
#   A  comme la référence : l'automate de la gare, dehors (les billets, la recharge des cartes). Le fronton imprimé sur la tôle,
#      la niche de l'écran sous la visière, le lecteur de cartes, la lampe d'appel ; la porte du bas : le mode d'emploi, l'interphone,
#      la fente à pièces, la fente à billets, le bac des billets et de la monnaie, la serrure, les charnières ; le socle et ses
#      pattes, l'étiquette du flanc, les ouïes.
#   B  le distributeur de boissons (Sorakaze, une marque inventée) : 0,83 × 0,60 × 1,83 m, le bandeau lumineux, la vitrine en trois
#      rangées (dix-huit factices, leurs prix, leurs boutons), le panneau des paiements, la trappe de sortie, le gobelet de la
#      monnaie, l'habillage des flancs ; la poubelle de tri à côté.
#   C  la consigne automatique : 0,93 × 0,52 × 1,95 m, dix portes numérotées (leur verrou, sa diode, leur poignée, leurs fentes
#      d'aération), le panneau de paiement au milieu (l'écran, les pièces, les billets, la carte), le bandeau rouge lumineux.
# B et C, plus profonds, avancent sur le trottoir ; les trois ont le dos à 1,5 cm du mur. Les faces imprimées viennent de
# ville/textures/distributeur/<variante>/ (ville/outils/distributeur_faces.py).
# usage : import distributeur ; distributeur.distributeur('A', coll, x0=-6.04, x1=-5.21, y_mur=12.0, z_sol=0.15)
# Retenu le 08/12 : A, l'automate de la gare (le défaut de la scène) ; B et C restent dans le kit.
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl                                           # le matériau sali, le booléen
import armoire as ar                                                # les faces imprimées, le verre, les pièces de l'armoire
from armoire import G4, Imp, verre, socle, ouies, charnieres, serrure
from pilier import G3

TEXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'distributeur')

def imprime(*a, **k):
    """armoire.imprime, avec les textures du distributeur."""
    avant, ar.TEXTURES = ar.TEXTURES, TEXTURES
    try: return ar.imprime(*a, **k)
    finally: ar.TEXTURES = avant

# les factices de B : l'étiquette, et le liquide (pour les bouteilles)
ETIQUETTES = dict(eau=(0.55, 0.75, 0.92), the_vert=(0.12, 0.38, 0.1), the=(0.55, 0.3, 0.08), sport=(0.08, 0.3, 0.75),
                  orange=(0.85, 0.32, 0.02), lait=(0.8, 0.74, 0.62), citron=(0.85, 0.72, 0.05), cafe=(0.16, 0.08, 0.035),
                  cafe_noir=(0.02, 0.02, 0.022), rouge=(0.6, 0.03, 0.02), bouchon=(0.85, 0.85, 0.84))
LIQUIDES = dict(l_eau=(0.6, 0.7, 0.75), l_the=(0.32, 0.14, 0.02), l_vert=(0.3, 0.32, 0.05), l_sport=(0.55, 0.65, 0.78),
                l_orange=(0.75, 0.3, 0.0), l_lait=(0.7, 0.6, 0.45))
RANGEES = [    # de bas en haut : (sorte, étiquette, liquide)
    [('b', 'eau', 'l_eau'), ('b', 'the_vert', 'l_vert'), ('b', 'the_vert', 'l_vert'), ('b', 'sport', 'l_sport'), ('b', 'orange', 'l_orange'), ('b', 'eau', 'l_eau')],
    [('b', 'the', 'l_the'), ('b', 'lait', 'l_lait'), ('b', 'sport', 'l_sport'), ('b', 'the_vert', 'l_vert'), ('b', 'eau', 'l_eau'), ('b', 'citron', 'l_orange')],
    [('c', 'cafe', None), ('c', 'cafe_noir', None), ('c', 'rouge', None), ('c', 'citron', None), ('c', 'orange', None), ('c', 'cafe', None)],
]
OCCUPEES = (102, 105, 108, 110)                                    # C : les portes fermées sur un sac (la diode rouge)

def mats(var):
    mt = cl.materiau
    M = dict(inox=mt('di_inox', (0.58, 0.58, 0.57), 0.3, 1.0, sale=((0.25, 0.24, 0.22), 0.3)),
             noir=mt('di_noir', (0.015, 0.015, 0.016), 0.45),
             fente=mt('di_fente', (0.002, 0.002, 0.002), 0.9),
             caoutchouc=mt('di_caoutchouc', (0.02, 0.02, 0.02), 0.75),
             socle=mt('di_socle', (0.03, 0.03, 0.031), 0.6, 0.3, sale=((0.06, 0.055, 0.05), 0.5), rouille=((0.1, 0.05, 0.025), 0.2)),
             led=mt('di_led', (0.2, 1.0, 0.35), 0.3, emit=4.0),
             verre=verre('di_verre'))
    if var == 'A':
        gris, sale = (0.14, 0.146, 0.152), ((0.07, 0.066, 0.06), 0.4)
        M.update(peinture=mt('di_A_peinture', gris, 0.42, sale=sale, coulures=0.45),
                 interieur=mt('di_A_interieur', (0.04, 0.042, 0.045), 0.55, sale=((0.03, 0.03, 0.03), 0.4)),
                 fronton=imprime('di_A_fronton', 'A', 'entete', gris, 0.42, sale=sale, coulures=0.4),
                 ecran=imprime('di_A_ecran', 'A', 'ecran', (0.01, 0.012, 0.014), 0.25, emit=0.9),
                 mode=imprime('di_A_mode', 'A', 'mode', (0.8, 0.8, 0.78), 0.4, sale=((0.4, 0.38, 0.33), 0.3)),
                 cote=imprime('di_A_cote', 'A', 'cote', gris, 0.42, sale=sale),
                 lampe=mt('di_A_lampe', (0.9, 0.05, 0.03), 0.15, emit=3.0),
                 gris=mt('di_A_gris', (0.33, 0.33, 0.34), 0.4))
    elif var == 'B':
        blanc, sale = (0.72, 0.74, 0.75), ((0.35, 0.34, 0.31), 0.35)
        M.update(peinture=mt('di_B_peinture', blanc, 0.35, sale=sale, coulures=0.3),
                 interieur=mt('di_B_interieur', (0.05, 0.05, 0.055), 0.6),
                 vitrine=imprime('di_B_vitrine', 'B', 'vitrine', blanc, 0.4, emit=1.3),
                 prix=imprime('di_B_prix', 'B', 'prix', (0.01, 0.015, 0.03), 0.4, emit=1.2),
                 entete=imprime('di_B_entete', 'B', 'entete', (0.05, 0.25, 0.6), 0.3, emit=1.0),
                 panneau=imprime('di_B_panneau', 'B', 'panneau', blanc, 0.4, sale=sale),
                 cote=imprime('di_B_cote', 'B', 'cote', blanc, 0.35, sale=sale, coulures=0.3),
                 poubelle=imprime('di_B_poubelle', 'B', 'poubelle', blanc, 0.45, sale=((0.35, 0.33, 0.3), 0.45)),
                 bouton=mt('di_B_bouton', (0.3, 0.6, 1.0), 0.3, emit=1.5),
                 etagere=mt('di_B_etagere', (0.75, 0.76, 0.78), 0.4),
                 fume=mt('di_B_fume', (0.03, 0.035, 0.04), 0.15),
                 gris=mt('di_B_gris', (0.3, 0.31, 0.32), 0.45))
        for nom, c in {**ETIQUETTES, **LIQUIDES}.items(): M[nom] = mt(f'di_B_{nom}', c, 0.25 if nom in ETIQUETTES else 0.1)
    else:
        porte, sale = (0.266, 0.296, 0.402), ((0.12, 0.12, 0.12), 0.35)
        M.update(peinture=mt('di_C_peinture', (0.10, 0.11, 0.15), 0.45, sale=sale, coulures=0.3),
                 porte=mt('di_C_porte', porte, 0.4, sale=sale, coulures=0.3),
                 entete=imprime('di_C_entete', 'C', 'entete', (0.55, 0.03, 0.02), 0.35, emit=0.7),
                 panneau=imprime('di_C_panneau', 'C', 'panneau', (0.65, 0.68, 0.7), 0.4, sale=sale),
                 ecran=imprime('di_C_ecran', 'C', 'panneau', (0.65, 0.68, 0.7), 0.3, emit=0.9),    # la même image : l'écran s'allume
                 numeros=imprime('di_C_numeros', 'C', 'numeros', (0.9, 0.9, 0.9), 0.4),
                 cote=imprime('di_C_cote', 'C', 'cote', porte, 0.4, sale=sale, coulures=0.3),
                 rouge=mt('di_C_rouge', (1.0, 0.08, 0.04), 0.3, emit=4.0))
    return M

def corps(var, M, coll, parent, x0, x1, yf, yb, zb, zt, creux):
    """Le corps : une boîte en tôle, creusée (booléen) par les niches."""
    Gc = G3(); Gc.boite(M['peinture'], x0, x1, yf, yb, zb, zt)
    o = Gc.objets(coll, f'distributeur_{var}_corps', parent=parent, biseau=0.003)[0]
    for k, c in enumerate(creux):
        cl.RACINE[0] = parent
        cl.trou(o, cl.boite(f'distributeur_{var}_creux_{k}', *c, M.get('interieur', M['noir']), coll))
    return o

def flancs(Gi, m, x0, x1, yf, yb, z0, z1, zi):
    """L'habillage imprimé des deux flancs (lisible de chaque côté), de zi (le bas de la tôle) à z1."""
    Gi.boite(m, (yf, yb, z0, z1), x1, x1 + 0.0006, yf + 0.003, yb - 0.003, zi, z1 - 0.003, face='+x')
    Gi.boite(m, (yb, yf, z0, z1), x0 - 0.0006, x0, yf + 0.003, yb - 0.003, zi, z1 - 0.003, face='-x')

# ── A : l'automate de la gare ──
def var_A(M, coll, racine, G, Gp, Gi, x0, x1, yf, yb, zs):
    zb, zc, zt = zs + 0.08, zs + 2.24, zs + 2.33
    socle(G, M, x0, x1, yf, yb, zs, zb)
    n0, n1, nz0, nz1, npf = x0 + 0.025, x1 - 0.09, zs + 1.07, zs + 1.42, 0.09          # la niche de l'écran
    corps('A', M, coll, racine, x0, x1, yf, yb, zb, zc, [(n0, n1, yf - 0.01, yf + npf, nz0, nz1)])
    # le chapeau qui déborde, son larmier ; le fronton imprimé sur la tôle
    G.boite(M['peinture'], x0 - 0.02, x1 + 0.02, yf - 0.03, yb, zc, zt)
    G.boite(M['peinture'], x0 - 0.02, x1 + 0.02, yf - 0.03, yf - 0.024, zc - 0.012, zc)
    Gi.boite(M['fronton'], (x0 + 0.02, x1 - 0.02, zs + 1.56, zc - 0.01), x0 + 0.02, x1 - 0.02, yf - 0.0006, yf, zs + 1.56, zc - 0.01)
    # la visière (le dessus en pente vers l'avant, le larmier) et ses deux joues
    ya, yj = yf - 0.25, yf - 0.22
    G.prisme(M['peinture'], [(ya, zs + 1.42), (yf, zs + 1.42), (yf, zs + 1.56), (ya, zs + 1.53)], x0 - 0.012, x1 + 0.012, axe='x')
    G.boite(M['peinture'], x0 - 0.012, x1 + 0.012, ya, ya + 0.008, zs + 1.405, zs + 1.42)
    for xa, xb in ((x0 - 0.01, x0), (x1, x1 + 0.01)):
        G.prisme(M['peinture'], [(yj, zs + 1.06), (yf, zs + 1.03), (yf, zs + 1.42), (yj, zs + 1.42)], xa, xb, axe='x')
    # l'écran au fond de la niche, dans son cadre noir
    xm = (n0 + n1) / 2; sx0, sx1, ys = xm - 0.34, xm + 0.34, yf + npf
    G.boite(M['noir'], sx0 - 0.012, sx1 + 0.012, ys - 0.006, ys, zs + 1.088, zs + 1.409)
    Gi.boite(M['ecran'], (sx0, sx1, zs + 1.10, zs + 1.397), sx0, sx1, ys - 0.008, ys - 0.006, zs + 1.10, zs + 1.397)
    # le lecteur de cartes, sous la niche à droite ; sa diode
    rx0, rx1 = x1 - 0.25, x1 - 0.10
    G.boite(M['noir'], rx0, rx1, yf - 0.018, yf, zs + 0.98, zs + 1.06)
    Gp.boite(M['led'], rx0 + 0.012, rx1 - 0.012, yf - 0.0185, yf - 0.018, zs + 1.050, zs + 1.053)
    # la lampe d'appel rouge, au-dessus de la visière à droite
    lx, lz = x1 - 0.065, zs + 1.60
    G.tour(M['peinture'], (lx, yf - 0.0006, lz), (0, -1, 0), [(0.0, 0), (0.028, 0), (0.028, 0.008), (0.0, 0.008)], n=24)
    G.tour(M['lampe'], (lx, yf - 0.0086, lz), (0, -1, 0), [(0.022, 0), (0.021, 0.008), (0.017, 0.017), (0.01, 0.022), (0.0, 0.024)], n=24)
    # la porte du bas, rapportée
    xd0, xd1, zd0, zd1, yd = x0 + 0.02, x1 - 0.02, zs + 0.12, zs + 0.94, yf - 0.015
    G.boite(M['peinture'], xd0, xd1, yd, yf, zd0, zd1)
    def X(px): return xd0 + px / 1000
    def Z(py): return zd1 - py / 1000
    Gi.boite(M['mode'], (X(30), X(350), Z(270), Z(30)), X(30), X(350), yd - 0.0015, yd, Z(270), Z(30))          # le mode d'emploi
    for px in (40, 340):
        for py in (40, 260): G.tour(M['inox'], (X(px), yd - 0.0015, Z(py)), (0, -1, 0), [(0.003, 0), (0.0, 0.0015)], n=8)
    # l'interphone : le bouton d'appel, la grille du haut-parleur
    G.tour(M['caoutchouc'], (X(75), yd, Z(335)), (0, -1, 0), [(0.026, 0), (0.026, 0.004), (0.0, 0.004)], n=24)
    G.tour(M['gris'], (X(75), yd - 0.004, Z(335)), (0, -1, 0), [(0.019, 0), (0.018, 0.006), (0.0, 0.008)], n=24)
    G.boite(M['inox'], X(130), X(250), yd - 0.003, yd, Z(380), Z(290))
    for i in range(5):
        Gp.boite(M['fente'], X(145), X(235), yd - 0.0035, yd - 0.003, Z(306 + i * 16), Z(302 + i * 16))
    # la fente à pièces : sa platine, la fente verticale, le bouton de retour
    G.boite(M['inox'], X(420), X(510), yd - 0.008, yd, Z(150), Z(40))
    G.boite(M['fente'], X(450), X(454), yd - 0.0085, yd - 0.008, Z(130), Z(60))
    G.tour(M['inox'], (X(488), yd - 0.008, Z(95)), (0, -1, 0), [(0.011, 0), (0.011, 0.004), (0.0, 0.006)], n=16)
    # la fente à billets : un bec noir, sa fente, deux témoins verts
    G.boite(M['noir'], X(540), X(760), yd - 0.024, yd, Z(130), Z(62))
    G.boite(M['fente'], X(560), X(740), yd - 0.0245, yd - 0.024, Z(100), Z(96))
    for px in (552, 748): Gp.boite(M['led'], X(px - 3), X(px + 3), yd - 0.0245, yd - 0.024, Z(102), Z(94))
    # le bac des billets et de la monnaie : un bec inox ouvert en haut, sa trappe
    bx0, bx1, bz0, bz1 = X(420), X(760), Z(400), Z(260)
    G.boite(M['fente'], bx0 + 0.004, bx1 - 0.004, yd - 0.0005, yd, bz0 + 0.004, bz1 - 0.004)
    G.boite(M['inox'], bx0, bx1, yd - 0.045, yd, bz0, bz0 + 0.003)
    for xa in (bx0, bx1 - 0.003): G.boite(M['inox'], xa, xa + 0.003, yd - 0.045, yd, bz0 + 0.003, bz1)
    G.boite(M['inox'], bx0 + 0.003, bx1 - 0.003, yd - 0.045, yd - 0.042, bz0 + 0.003, bz0 + 0.035)
    G.barre(M['noir'], ((bx0 + bx1) / 2, yd - 0.006, bz1 - 0.004), ((bx0 + bx1) / 2, yd - 0.04, bz1 - 0.03), bx1 - bx0 - 0.008, 0.003, (0, -1, 1))
    serrure(G, M, X(770), yd, Z(560))
    charnieres(G, M, xd0, yd, yf, (zd0 + 0.08, zd1 - 0.17))
    # l'étiquette du flanc droit (celui que voit la caméra), les ouïes du flanc gauche
    Gi.boite(M['cote'], (yf + 0.012, yf + 0.272, zs + 0.95, zs + 1.37), x1, x1 + 0.0006, yf + 0.012, yf + 0.272, zs + 0.95, zs + 1.37, face='+x')
    ouies(Gp, M['peinture'], x0, yf + 0.06, yb - 0.06, zb + 0.12)

# ── B : le distributeur de boissons ──
def factice(G, M, sorte, etiq, liq, c, y, z):
    """Une bouteille (le fond, l'étiquette, l'épaule, le bouchon) ou une canette (le corps, le couvercle), debout en (c, y, z)."""
    if sorte == 'b':
        r = 0.031
        G.tour(M[liq], (c, y, z), (0, 0, 1), [(0.0, 0), (r - 0.004, 0), (r, 0.006), (r, 0.025)], n=20)
        G.tour(M[etiq], (c, y, z + 0.025), (0, 0, 1), [(r + 0.0005, 0), (r + 0.0005, 0.065)], n=20)
        G.tour(M[liq], (c, y, z + 0.09), (0, 0, 1), [(r, 0), (r, 0.01), (0.022, 0.03), (0.013, 0.043), (0.013, 0.048)], n=20)
        G.tour(M['bouchon'], (c, y, z + 0.138), (0, 0, 1), [(0.0145, 0), (0.0145, 0.016)], n=20)
    else:
        G.tour(M[etiq], (c, y, z), (0, 0, 1), [(0.0, 0), (0.028, 0), (0.033, 0.008), (0.033, 0.104), (0.027, 0.112)], n=24)
        G.tour(M['inox'], (c, y, z + 0.112), (0, 0, 1), [(0.026, 0), (0.026, 0.0015)], n=24)

def var_B(M, coll, racine, G, Gp, Gi, x0, x1, yb, zs):
    yf = yb - 0.60
    zb, zt = zs + 0.06, zs + 1.83
    w0, w1, vz0, vz1, vp = x0 + 0.035, x1 - 0.035, zs + 0.98, zs + 1.68, 0.17       # la vitrine
    o0, o1, oz0, oz1 = x0 + 0.16, x1 - 0.16, zs + 0.16, zs + 0.40                     # la trappe de sortie
    g0, g1, gz0, gz1 = x1 - 0.15, x1 - 0.05, zs + 0.47, zs + 0.56                     # le gobelet de la monnaie
    G.boite(M['noir'], x0 + 0.03, x1 - 0.03, yf + 0.04, yb - 0.03, zs, zb)               # le socle en retrait
    corps('B', M, coll, racine, x0, x1, yf, yb, zb, zt,
          [(w0, w1, yf - 0.01, yf + vp, vz0, vz1), (o0, o1, yf - 0.01, yf + 0.22, oz0, oz1), (g0, g1, yf - 0.01, yf + 0.06, gz0, gz1)])
    # le fond lumineux, trois rangées : la bande des boutons et des prix, l'étagère, les factices, la vitre
    Gi.boite(M['vitrine'], (w0, w1, vz0, vz1), w0, w1, yf + vp - 0.002, yf + vp, vz0, vz1)
    hr = (vz1 - vz0) / 3
    for k, rang in enumerate(RANGEES):
        zk = vz0 + k * hr
        G.boite(M['peinture'], w0, w1, yf - 0.01, yf + 0.02, zk, zk + 0.06)
        Gi.boite(M['prix'], (w0, w1, zk + 0.024, zk + 0.058), w0, w1, yf - 0.0106, yf - 0.01, zk + 0.024, zk + 0.058)
        G.boite(M['etagere'], w0, w1, yf + 0.02, yf + vp - 0.002, zk + 0.052, zk + 0.06)
        G.boite(M['verre'], w0, w1, yf - 0.004, yf, zk + 0.06, zk + hr)
        for j, (sorte, etiq, liq) in enumerate(rang):
            c = w0 + 0.062 + j * 0.125
            Gp.boite(M['bouton'], c - 0.03, c + 0.03, yf - 0.016, yf - 0.01, zk + 0.006, zk + 0.02)
            factice(G, M, sorte, etiq, liq, c, yf + 0.09, zk + 0.06)
    # le bandeau lumineux, en haut
    Gi.boite(M['entete'], (x0, x1, zs + 1.72, zs + 1.81), x0, x1, yf - 0.02, yf, zs + 1.72, zs + 1.81)
    # le panneau des paiements : imprimé ; la fente à pièces, la fente à billets, la carte en relief, le levier, la serrure
    pz1 = zs + 0.95
    cadre = (x0, x1, zs + 0.62, pz1)
    Gi.boite(M['panneau'], cadre, x0, x1, yf - 0.0006, yf, zs + 0.62, pz1)
    def X(px): return x0 + px / 1000
    def Z(py): return pz1 - py / 1000
    yd = yf - 0.0006 - 0.008
    G.boite(M['inox'], X(250), X(330), yd, yf - 0.0006, Z(190), Z(95))
    G.boite(M['fente'], X(286), X(290), yd - 0.0005, yd, Z(175), Z(110))
    G.boite(M['noir'], X(430), X(590), yf - 0.0226, yf - 0.0006, Z(150), Z(95))
    G.boite(M['fente'], X(445), X(575), yf - 0.0231, yf - 0.0226, Z(124), Z(120))
    Gi.boite(M['panneau'], cadre, X(610), X(800), yf - 0.0046, yf - 0.0006, Z(118), Z(26))
    G.boite(M['inox'], X(120), X(200), yf - 0.0156, yf - 0.0006, Z(190), Z(150))
    G.tour(M['inox'], (X(775), yf - 0.0006, Z(195)), (0, -1, 0), [(0.022, 0), (0.022, 0.012), (0.018, 0.016), (0.0, 0.016)], n=24)
    G.boite(M['fente'], X(773), X(777), yf - 0.0171, yf - 0.0166, Z(207), Z(183))
    # la trappe de sortie : un volet fumé pendu en biais ; le gobelet : son cadre inox
    G.prisme(M['fume'], [(yf + 0.008, oz1 - 0.005), (yf + 0.013, oz1 - 0.005), (yf + 0.034, oz0 + 0.02), (yf + 0.029, oz0 + 0.02)], o0 + 0.01, o1 - 0.01, axe='x')
    G.cyl(M['inox'], (o0 + 0.004, yf + 0.011, oz1 - 0.006), (o1 - 0.004, yf + 0.011, oz1 - 0.006), 0.004, 10)
    for a, b, c_, d in ((g0 - 0.008, g1 + 0.008, gz0 - 0.008, gz0), (g0 - 0.008, g1 + 0.008, gz1, gz1 + 0.008),
                        (g0 - 0.008, g0, gz0, gz1), (g1, g1 + 0.008, gz0, gz1)):
        Gp.boite(M['inox'], a, b, yf - 0.004, yf, c_, d)
    flancs(Gi, M['cote'], x0, x1, yf, yb, zs, zt, zb)
    # la poubelle de tri, à droite : son couvercle qui déborde, deux trous ronds dans leur bague
    px0, px1, py0, py1, ph = x1 + 0.035, x1 + 0.355, yb - 0.40, yb - 0.005, zs + 0.92
    G.boite(M['peinture'], px0, px1, py0, py1, zs, ph)
    G.boite(M['peinture'], px0 - 0.008, px1 + 0.008, py0 - 0.008, py1, ph, ph + 0.03)
    Gi.boite(M['poubelle'], (px0, px1, zs + 0.60, zs + 0.90), px0, px1, py0 - 0.0006, py0, zs + 0.60, zs + 0.90)
    for hx in (px0 + 0.085, px1 - 0.085):
        G.tour(M['gris'], (hx, py0 - 0.0006, zs + 0.77), (0, -1, 0), [(0.052, 0), (0.052, 0.005), (0.0, 0.005)], n=32)
        G.tour(M['fente'], (hx, py0 - 0.0056, zs + 0.77), (0, -1, 0), [(0.042, 0), (0.0, 0.0005)], n=32)

# ── C : la consigne automatique ──
def var_C(M, coll, racine, G, Gp, Gi, x1, yb, zs):
    yf, x0 = yb - 0.52, x1 - 0.93
    zb, zh, zt = zs + 0.08, zs + 1.79, zs + 1.95
    G.boite(M['socle'], x0 + 0.03, x1 - 0.03, yf + 0.03, yb - 0.03, zs, zb)
    G.boite(M['peinture'], x0, x1, yf, yb, zb, zt)
    G.boite(M['peinture'], x0 - 0.01, x1 + 0.01, yf - 0.03, yb, zt, zt + 0.02)                 # le chapeau
    Gi.boite(M['entete'], (x0, x1, zh, zt), x0, x1, yf - 0.02, yf, zh, zt)                    # le bandeau lumineux
    flancs(Gi, M['cote'], x0, x1, yf, yb, zs, zt, zb)
    xa, xb, xc = x0 + 0.27, x0 + 0.66, x1
    hp = (zh - zb) / 5
    portes = [(x0, xa, zh - (k + 1) * hp, zh - k * hp, 101 + k) for k in range(5)]
    portes += [(xa, xb, zs + 1.49, zh, 106), (xa, xb, zb, zs + 0.78, 107)]
    portes += [(xb, xc, zh - hp, zh, 108), (xb, xc, zh - 2 * hp, zh - hp, 109), (xb, xc, zb, zh - 2 * hp, 110)]
    yd = yf - 0.014
    for a, b, za, zc, num in portes:
        a, b, za, zc = a + 0.004, b - 0.004, za + 0.004, zc - 0.004
        G.boite(M['porte'], a, b, yd, yf, za, zc)
        # le numéro (sa plaque dans la bande des numéros)
        k = num - 101; p0, q0 = a + 0.016, zc - 0.05
        Gi.boite(M['numeros'], (p0 - (k * 60 + 2) / 1000, p0 - (k * 60 + 2) / 1000 + 0.6, q0 - 0.002, q0 + 0.034),
                 p0, p0 + 0.056, yd - 0.001, yd, q0, q0 + 0.032)
        # le verrou électrique et sa diode, la poignée, les fentes d'aération
        zv = zc - min(0.17, (zc - za) / 2)
        G.boite(M['noir'], b - 0.05, b - 0.02, yd - 0.008, yd, zv - 0.035, zv + 0.035)
        Gp.boite(M['rouge'] if num in OCCUPEES else M['led'], b - 0.039, b - 0.031, yd - 0.0085, yd - 0.008, zv + 0.018, zv + 0.026)
        G.boite(M['inox'], b - 0.058, b - 0.012, yd - 0.022, yd - 0.016, zv - 0.075, zv - 0.065)
        for xx in (b - 0.055, b - 0.018): G.boite(M['inox'], xx, xx + 0.003, yd - 0.016, yd, zv - 0.075, zv - 0.065)
        xm = (a + b) / 2
        for i in range(3): Gp.boite(M['fente'], xm - 0.05, xm + 0.05, yd - 0.0005, yd, za + 0.03 + i * 0.015, za + 0.034 + i * 0.015)
    # le panneau de paiement, au milieu : imprimé, l'écran allumé, la fente à pièces, la fente à billets, le lecteur de cartes
    pz0, pz1 = zs + 0.80, zs + 1.47
    cadre = (xa, xb, pz0, pz1)
    Gi.boite(M['panneau'], cadre, xa + 0.003, xb - 0.003, yf - 0.02, yf, pz0, pz1)
    def X(px): return xa + px / 1000
    def Z(py): return pz1 - py / 1000
    yp = yf - 0.02
    Gi.boite(M['ecran'], cadre, X(25), X(365), yp - 0.0005, yp, Z(380), Z(150))
    G.boite(M['inox'], X(25), X(105), yp - 0.008, yp, Z(520), Z(430))
    G.boite(M['fente'], X(63), X(67), yp - 0.0085, yp - 0.008, Z(505), Z(445))
    G.boite(M['noir'], X(140), X(250), yp - 0.02, yp, Z(490), Z(440))
    G.boite(M['fente'], X(150), X(240), yp - 0.0205, yp - 0.02, Z(467), Z(463))
    G.boite(M['noir'], X(140), X(250), yp - 0.008, yp, Z(550), Z(530))
    G.boite(M['fente'], X(150), X(240), yp - 0.0085, yp - 0.008, Z(542), Z(538))
    G.boite(M['noir'], X(272), X(362), yp - 0.012, yp, Z(520), Z(430))
    Gp.boite(M['led'], X(282), X(352), yp - 0.0125, yp - 0.012, Z(436), Z(433))

def distributeur(var, coll, x0=-6.04, x1=-5.21, y_mur=12.0, z_sol=0.15):
    M = mats(var); G = G4(); Gp = G4(); Gi = Imp()
    racine = bpy.data.objects.new(f'distributeur_{var}', None); coll.objects.link(racine)
    yb = y_mur - 0.015
    if var == 'A': var_A(M, coll, racine, G, Gp, Gi, x0, x1, yb - 0.285, yb, z_sol)
    elif var == 'B': var_B(M, coll, racine, G, Gp, Gi, x0, x1, yb, z_sol)
    else: var_C(M, coll, racine, G, Gp, Gi, x1, yb, z_sol)
    G.objets(coll, f'distributeur_{var}', parent=racine, biseau=0.0015)
    Gp.objets(coll, f'distributeur_{var}_petit', parent=racine, biseau=0.0006)
    Gi.objets(coll, f'distributeur_{var}_imprime', parent=racine)
    return racine
