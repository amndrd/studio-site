# La ville, le kit : le rideau de fer de l'immeuble de gauche et son coffre (scène 1, l'entrée du métro), en trois variantes.
# Dans la référence, on n'en voit que le bout droit (70 cm) : des lames grises, des traces rouges à demi effacées, la coulisse
# sombre (x = −6,32 à −6,25), un coffre mince qui déborde (de 2,60 à 2,76 m au-dessus du trottoir, jusqu'en x = −6,17). La travée
# continue hors de l'image, jusqu'en x = −9,0 (le volume gris). Une travée de 2,70 m, posée devant la façade (« en applique »),
# sur un seuil en béton ; les lames, les coulisses, la barre basse viennent du kit du rideau de droite (rideau.py).
#   A  comme la référence : la tôle peinte en gris, le coffre gris ; un throw-up rouge passé, repeint à moitié au rouleau
#      (ville/textures/rideau/gauche_A, par ville/outils/rideau_gauche_faces.py).
#   B  le rideau peint d'un marchand de vélos (Kawase Cycle, inventé), le coffre et les coulisses en vert.
#   C  le rideau à grille de tubes (des tubes horizontaux, des maillons plats), galvanisé : on voit derrière une petite boutique
#      fermée, dans la pénombre (la vitrine en aluminium, sa porte, deux affiches, le comptoir, une étagère, une veilleuse).
#      L'ouverture de la façade : ouverture() rend la boîte à creuser (booléen) dans le mur, par la scène ou le studio.
# usage : import rideau_gauche as rg ; rg.rideau_gauche('A', coll) ; pour C : cl.trou(mur, rg.ouverture(coll))
# Retenu le 08/12 : A, le rideau gris et le throw-up rouge repeint à moitié (le défaut de la scène) ; B et C restent dans le kit.
import bpy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl
import rideau as ri                                                   # les lames, les coulisses, la barre basse, la peinture des lames
from auvent import Geo

X0, X1, Y_MUR, Z_SOL, Z_SEUIL, Z_HAUT, Z_COFFRE, X_COFFRE = -9.0, -6.30, 12.0, 0.15, 0.21, 2.75, 2.91, (-9.08, -6.17)
PROF = 1.6                                                            # C : la profondeur de la boutique, derrière la façade

def mats(var):
    def m(nom, c, r, me=0.0, sale=None, coul=0.4, rouille=None):
        return cl.materiau(f'rg_{var}_{nom}', c, r, me, sale=sale, coulures=coul, rouille=rouille)
    if var == 'A':
        tole = ((0.1, 0.1, 0.11), 0.5, 0.2, ((0.06, 0.055, 0.05), 0.3), 0.6, None)
        cadre = m('cadre', (0.03, 0.032, 0.036), 0.5, 0.3, ((0.05, 0.045, 0.04), 0.3))
        coffre = m('coffre', (0.12, 0.12, 0.125), 0.5, 0.2, ((0.06, 0.055, 0.05), 0.3), 0.6)
    elif var == 'B':
        tole = ((0.8, 0.75, 0.64), 0.5, 0.0, ((0.3, 0.27, 0.22), 0.3), 0.45, None)
        cadre = m('cadre', (0.025, 0.11, 0.07), 0.5, 0.1, ((0.05, 0.06, 0.05), 0.35))
        coffre = cadre
    else:
        tole = ((0.5, 0.51, 0.5), 0.38, 0.8, ((0.2, 0.19, 0.17), 0.3), 0.7, None)
        cadre = m('cadre', (0.45, 0.46, 0.45), 0.4, 0.8, ((0.2, 0.19, 0.17), 0.3))
        coffre = cadre
    return dict(tole=tole, cadre=cadre, coffre=coffre, barre=cadre,
                seuil=cl.materiau('rg_seuil', (0.3, 0.29, 0.27), 0.85, 0.0, sale=((0.16, 0.15, 0.14), 0.5), coulures=0.3),
                caoutchouc=cl.materiau('rg_caoutchouc', (0.02, 0.02, 0.02), 0.8, 0.0),
                acier=cl.materiau('rg_acier', (0.55, 0.55, 0.53), 0.3, 0.9),
                noir=cl.materiau('rg_noir', (0.01, 0.01, 0.01), 0.6, 0.0))

def coffre(G, m, mt, ca, cb, y_mur, z0, z1, prof=0.30):
    """Le coffre mince : la face, la lèvre, le fond (fendu pour les lames), le dessus, les joues, les vis."""
    yf = y_mur - prof; yS = y_mur - 0.04
    G.boite(m, ca, cb, yf, yf + 0.002, z0, z1)
    G.boite(m, ca, cb, yf + 0.002, yf + 0.03, z0, z0 + 0.002)
    G.boite(m, ca, cb, yf + 0.03, yS - 0.02, z0, z0 + 0.002); G.boite(m, ca, cb, yS + 0.02, y_mur, z0, z0 + 0.002)
    G.boite(m, ca, cb, yf, y_mur, z1 - 0.002, z1)
    for xj in (ca, cb - 0.002):
        G.boite(m, xj, xj + 0.002, yf + 0.002, y_mur, z0 + 0.002, z1 - 0.002)
    n = int((cb - ca) / 0.5)
    for k in range(n + 1):
        x = ca + 0.06 + k * (cb - ca - 0.12) / n
        G.cyl(mt, (x, yf, (z0 + z1) / 2), (x, yf - 0.004, (z0 + z1) / 2), 0.005, 8)

def grille(G, m, xa, xb, yS, z0, z1):
    """Le rideau à grille : des tubes horizontaux Ø 19 mm tous les 10 cm, liés par des maillons plats tous les 20 cm, en quinconce."""
    k = 0; z = z0 + 0.04
    while z < z1 - 0.01:
        G.cyl(m, (xa - 0.03, yS, z), (xb + 0.03, yS, z), 0.0095, 10)
        x = xa + (0.10 if k % 2 else 0.0) + 0.05
        while x < xb - 0.02:
            G.boite(m, x - 0.0075, x + 0.0075, yS - 0.0125, yS - 0.0095, z - 0.005, min(z + 0.105, z1))
            G.boite(m, x - 0.0075, x + 0.0075, yS + 0.0095, yS + 0.0125, z - 0.005, min(z + 0.105, z1))
            x += 0.20
        z += 0.10; k += 1

def ouverture(coll, x0=X0, x1=X1, y_mur=Y_MUR, z_sol=Z_SOL, z_haut=Z_HAUT):
    """C : la boîte à creuser dans le mur (la baie et la boutique derrière)."""
    cl.RACINE[0] = None
    o = cl.boite('rideau_gauche_ouverture', x0 + 0.02, x1 - 0.02, y_mur - 0.01, y_mur + PROF, z_sol, z_haut - 0.01,
                 cl.materiau('rg_C_mur', (0.16, 0.155, 0.15), 0.85, sale=((0.08, 0.075, 0.07), 0.5)), coll)
    return o

def boutique(G, M, x0, x1, y_mur, z_sol, z_haut):
    """C : la boutique fermée derrière la grille : la vitrine en aluminium (deux châssis, la porte et sa barre), deux affiches,
    le comptoir, l'étagère, la veilleuse verte de la sortie."""
    a, b, yv = x0 + 0.02, x1 - 0.02, y_mur + 0.25
    alu = M['alu']
    G.boite(M['sol'], a, b, y_mur - 0.01, y_mur + PROF, z_sol, z_sol + 0.01)
    for xx in (a, (a + b) / 2 - 0.02, (a + b) / 2 + 0.42, b - 0.04):                         # les montants
        G.boite(alu, xx, xx + 0.04, yv, yv + 0.05, z_sol + 0.01, z_haut - 0.02)
    for zz in (z_sol + 0.01, z_sol + 2.1, z_haut - 0.06):                                    # les traverses
        G.boite(alu, a, b, yv, yv + 0.05, zz, zz + 0.04)
    for xa, xb in ((a + 0.04, (a + b) / 2 - 0.02), ((a + b) / 2 + 0.02, (a + b) / 2 + 0.42), ((a + b) / 2 + 0.46, b - 0.04)):
        G.boite(M['verre'], xa, xb, yv + 0.022, yv + 0.028, z_sol + 0.05, z_sol + 2.1)
    xp = (a + b) / 2 + 0.02                                                                  # la porte, sa barre
    G.cyl(alu, (xp + 0.06, yv - 0.04, z_sol + 1.0), (xp + 0.34, yv - 0.04, z_sol + 1.0), 0.012, 10)
    for xx in (xp + 0.08, xp + 0.32):
        G.cyl(alu, (xx, yv - 0.04, z_sol + 1.0), (xx, yv, z_sol + 1.0), 0.008, 8)
    # le comptoir, l'étagère et ses boîtes, la veilleuse
    G.boite(M['bois'], a + 0.25, a + 1.25, y_mur + 0.95, y_mur + 1.45, z_sol, z_sol + 0.95)
    G.boite(M['bois'], a + 0.1, b - 0.1, y_mur + PROF - 0.35, y_mur + PROF - 0.01, z_sol + 1.2, z_sol + 1.23)
    import random
    rnd = random.Random(5); x = a + 0.15
    while x < b - 0.4:
        w = rnd.uniform(0.15, 0.35); h = rnd.uniform(0.12, 0.3)
        G.boite(M[rnd.choice(('carton', 'carton', 'bleu'))], x, x + w, y_mur + PROF - 0.32, y_mur + PROF - 0.06, z_sol + 1.23, z_sol + 1.23 + h)
        x += w + rnd.uniform(0.02, 0.08)
    G.boite(M['veille'], b - 0.5, b - 0.2, y_mur + PROF - 0.012, y_mur + PROF - 0.01, z_haut - 0.35, z_haut - 0.22)

def rideau_gauche(var, coll, x0=X0, x1=X1, y_mur=Y_MUR, z_sol=Z_SOL, z_seuil=Z_SEUIL, z_haut=Z_HAUT, z_coffre=Z_COFFRE, x_coffre=X_COFFRE):
    Mt = mats(var); G = Geo()
    racine = bpy.data.objects.new(f'rideau_gauche_{var}', None); coll.objects.link(racine)
    yS = y_mur - 0.04
    zl = z_seuil + 0.07
    if var in ('A', 'B'):
        ri.lames(f'rideau_gauche_{var}_lames', ri.mat_lames(var, Mt['tole'], 'b1', f'gauche_{var}'), x0, x1, yS, zl, z_haut + 0.06,
                 z_seuil, z_haut, coll, racine)
        ri.barre_basse(G, Mt, var, x0, x1, yS, z_seuil)
    else:
        grille(G, Mt['cadre'], x0, x1, yS, z_seuil, z_haut + 0.04)
        G.boite(Mt['cadre'], x0 - 0.03, x1 + 0.03, yS - 0.02, yS + 0.02, z_seuil, z_seuil + 0.04)          # la barre basse
        M2 = dict(alu=cl.materiau('rg_C_alu', (0.6, 0.6, 0.58), 0.35, 0.9, sale=((0.25, 0.24, 0.22), 0.3)),
                  verre=ri_verre(), sol=cl.materiau('rg_C_sol', (0.12, 0.11, 0.1), 0.6, sale=((0.05, 0.05, 0.05), 0.4)),
                  bois=cl.materiau('rg_C_bois', (0.25, 0.14, 0.07), 0.55, sale=((0.1, 0.07, 0.05), 0.3)),
                  carton=cl.materiau('rg_C_carton', (0.42, 0.28, 0.15), 0.8),
                  bleu=cl.materiau('rg_C_bleu', (0.05, 0.12, 0.3), 0.6),
                  veille=cl.materiau('rg_C_veille', (0.1, 1.0, 0.3), 0.4, emit=3.0))
        boutique(G, M2, x0, x1, y_mur, z_sol, z_haut)
    ri.coulisse(G, Mt['cadre'], x0, +1, yS, z_seuil, z_haut, y_mur)
    ri.coulisse(G, Mt['cadre'], x1, -1, yS, z_seuil, z_haut, y_mur)
    G.boite(Mt['seuil'], x0 - 0.11, x1 + 0.11, y_mur - 0.30, y_mur, z_sol, z_seuil)              # le seuil en béton
    coffre(G, Mt['coffre'], Mt['acier'], x_coffre[0], x_coffre[1], y_mur, z_haut, z_coffre)
    G.objets(coll, f'rideau_gauche_{var}', racine)
    return racine

def ri_verre():
    m = cl.materiau('rg_C_verre', (0.75, 0.8, 0.8), 0.05)
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Transmission Weight'].default_value = 1.0; b.inputs['IOR'].default_value = 1.5
    return m
