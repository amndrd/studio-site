# La ville, le kit : la grappe de petites enseignes de l'immeuble de droite, en trois variantes. Les noms sont inventés.
# Retenu le 07/12 : A, les panneaux de la gare sur la potence en treillis (le défaut de la scène), noms gardés ; B et C restent dans le kit.
#   A  comme la référence : une potence en treillis (un poteau contre la façade, un bras de 1,7 m, une jambe de force,
#      deux tirants) qui porte les panneaux de la gare : une rangée de quatre carreaux, un panneau vert sombre suspendu
#      dessous, un panneau sarcelle plus haut contre le poteau ;
#   B  la même potence, avec les enseignes des locataires (un snack, un bar, un curry, un massage ; un izakaya, un karaoké) ;
#   C  pas de potence : cinq petites enseignes du quartier, chacune sur sa console (pharmacie, dentiste, laverie, tabac, clés).
# Chaque enseigne est un caisson lumineux : un boîtier, un cadre en aluminium, deux faces dessinées par ville/outils/grappe_faces.py.
# Toutes les pièces d'un même matériau sont réunies en un objet (comme pour l'auvent et l'enseigne rouge).
# Dans la scène (metro-entree.py grappe=A|B|C) : le plan des enseignes en x = 4,70, la façade en y = 12, le bout du bras en
# y = 9,95 ; la rangée de 3,86 à 4,20 m, le panneau vert de 3,10 à 3,50 m (projetés depuis la référence).
import bpy, bmesh, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl
from enseigne import G2, face_x

TEXTURES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'grappe'))
M = {}

def mats(var):
    corps = {'A': (0.07, 0.07, 0.068), 'B': (0.045, 0.043, 0.04), 'C': (0.62, 0.62, 0.6)}[var]
    return dict(
        corps=cl.materiau(f'gr_{var}_corps', corps, 0.45, 0.3, sale=((0.12, 0.11, 0.1), 0.35), coulures=0.4),
        cadre=cl.materiau(f'gr_{var}_cadre', (0.62, 0.62, 0.6), 0.35, 0.85),
        fer=cl.materiau('gr_fer', (0.15, 0.095, 0.065), 0.55, 0.2, sale=((0.07, 0.05, 0.04), 0.45), rouille=((0.13, 0.06, 0.03), 0.12)),
        boulon=cl.materiau('gr_boulon', (0.45, 0.45, 0.44), 0.35, 0.85),
        gaine=cl.materiau('gr_gaine', (0.05, 0.05, 0.05), 0.5, 0.0),
        boitier=cl.materiau('gr_boitier', (0.58, 0.58, 0.56), 0.5, 0.0, sale=((0.3, 0.29, 0.27), 0.45), coulures=0.4),
    )

def mat_face(var, face, eclat):
    nom = f'gr_{var}_{face}'
    if nom in M: return M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES, var, f'{face}.png')); im.interpolation = 'Cubic'
    hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 1.3   # AgX désature les couleurs vives
    nt.links.new(im.outputs['Color'], hs.inputs['Color'])
    nt.links.new(hs.outputs['Color'], b.inputs['Base Color']); nt.links.new(hs.outputs['Color'], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = eclat; b.inputs['Roughness'].default_value = 0.22
    try: b.inputs['Coat Weight'].default_value = 0.3
    except KeyError: pass
    M[nom] = m; return m

def caisson(G, Mt, var, face, X, T, y0, y1, z0, z1, coll, parent, c=0.025, eclat=1.0):
    """Un caisson lumineux à deux faces (−x et +x), centré en x = X, épais de T, de y0 à y1 et de z0 à z1."""
    a0, a1 = X - T / 2, X + T / 2
    G.boite(Mt['corps'], a0 + 0.012, a1 - 0.012, y0, y1, z0, z1)
    mf = mat_face(var, face, eclat)
    for cote, xf, (a, b) in ((-1, a0, (a0 - 0.006, a0 + 0.012)), (1, a1, (a1 - 0.012, a1 + 0.006))):
        face_x(f'grappe_{var}_{face}_{"g" if cote < 0 else "d"}', mf, xf, y0 + c, y1 - c, z0 + c, z1 - c, cote, coll, parent)
        G.boite(Mt['cadre'], a, b, y0, y1, z0, z0 + c); G.boite(Mt['cadre'], a, b, y0, y1, z1 - c, z1)
        G.boite(Mt['cadre'], a, b, y0, y0 + c, z0 + c, z1 - c); G.boite(Mt['cadre'], a, b, y1 - c, y1, z0 + c, z1 - c)
    G.boite(Mt['corps'], a0 - 0.01, a1 + 0.01, y0 - 0.01, y1 + 0.01, z1, z1 + 0.015)      # le chapeau

def croix(G, m, X, ya, yb, za, zb, ep=0.005, larg=0.03):
    """Deux fers plats en croix dans un panneau (de ya à yb, de za à zb), décalés en x pour ne pas se toucher."""
    for k, (p, q) in enumerate((((ya, za), (yb, zb)), ((ya, zb), (yb, za)))):
        x = X + (-0.006 if k == 0 else 0.006)
        G.barre(m, (x, p[0], p[1]), (x, q[0], q[1]), larg, ep, (1, 0, 0))

def potence(G, Mt, X, y_mur, y_bout, z_bas, z_bras, z_haut):
    """Le poteau en treillis contre la façade, le bras en treillis, la jambe de force, deux tirants."""
    fer, bo = Mt['fer'], Mt['boulon']; t = 0.02
    yf, yr = y_mur - 0.36, y_mur - 0.08                          # les deux montants du poteau (leur face avant)
    for y in (yf, yr):
        G.boite(fer, X - t, X + t, y, y + 0.04, z_bas, z_haut)
    zb0, zb1 = z_bras - t, z_bras + 0.18                         # les axes des membrures du bras (basse, haute)
    zs = [z_bas + t, zb0, zb1, (zb1 + z_haut - t) / 2, z_haut - t]   # les axes des traverses du poteau (le bras s'y accroche)
    for z in zs:
        G.boite(fer, X - t, X + t, yf + 0.04, yr, z - t, z + t)
    for za, zb in zip(zs, zs[1:]):
        croix(G, fer, X, yf + 0.04 + 0.015, yr - 0.015, za + t + 0.015, zb - t - 0.015)
    for z in (z_bas + 0.15, z_bras + 0.4, z_haut - 0.2):            # les pattes et les platines à la façade, 4 chevilles
        G.boite(fer, X - t, X + t, yr + 0.04, y_mur - 0.012, z - 0.03, z + 0.03)
        G.boite(fer, X - 0.07, X + 0.07, y_mur - 0.012, y_mur, z - 0.08, z + 0.08)
        for dx in (-0.045, 0.045):
            for dz in (-0.05, 0.05):
                G.cyl(bo, (X + dx, y_mur - 0.012, z + dz), (X + dx, y_mur - 0.022, z + dz), 0.009, 6)
    # le bras : deux membrures, des montants, une diagonale par panneau (le dernier panneau s'arrête au poteau)
    for z in (zb0, zb1):
        G.boite(fer, X - t, X + t, y_bout, yf, z - t, z + t)
    n = max(2, round((yf - y_bout) / 0.42)); pas = (yf - y_bout) / n
    ys = [y_bout + i * pas for i in range(n)]
    for i, y in enumerate(ys):
        a0, a1 = (y, y + 0.04) if i == 0 else (y - 0.02, y + 0.02)
        G.boite(fer, X - t, X + t, a0, a1, zb0 + t, zb1 - t)
        ya, yb = a1 + 0.01, (ys[i + 1] - 0.03) if i + 1 < n else yf - 0.01
        p, q = ((ya, zb0 + t + 0.01), (yb, zb1 - t - 0.01)) if i % 2 == 0 else ((ya, zb1 - t - 0.01), (yb, zb0 + t + 0.01))
        G.barre(fer, (X, p[0], p[1]), (X, q[0], q[1]), 0.03, 0.006, (1, 0, 0))
    # la jambe de force, du bas du poteau au-dessous du bras
    G.barre(fer, (X, yf - 0.002, z_bas + 0.1), (X, yf - 0.66, zb0 - t - 0.025), 0.04, 0.04, (1, 0, 0))
    # les tirants : du haut du poteau au bout du bras, de part et d'autre des enseignes
    G.boite(fer, X - 0.13, X + 0.13, yf + 0.14, yf + 0.18, z_haut, z_haut + 0.04)
    G.boite(fer, X - 0.13, X + 0.13, y_bout - 0.03, y_bout, zb0 + 0.04, zb0 + 0.1)
    for s in (-1, 1):
        a = Vector((X + s * 0.11, yf + 0.16, z_haut)); b = Vector((X + s * 0.11, y_bout - 0.015, zb0 + 0.1))
        G.cyl(fer, a, a + (b - a) * 0.45, 0.007, 10); G.cyl(fer, a + (b - a) * 0.55, b, 0.007, 10)
        G.cyl(fer, a + (b - a) * 0.45, a + (b - a) * 0.55, 0.014, 10)                       # le ridoir
    return yf, zb0, zb1

def grappe(var, coll, X=4.70, y_mur=12.0, y_bout=9.95, eclat=1.0):
    Mt = mats(var); G = G2()
    racine = bpy.data.objects.new(f'grappe_{var}', None); coll.objects.link(racine)
    if var in ('A', 'B'):
        z_bas, z_bras, z_haut = 3.15, 3.64, 4.98
        yf, zb0, zb1 = potence(G, Mt, X, y_mur, y_bout, z_bas, z_bras, z_haut)
        r0, r1 = zb1 + 0.04, zb1 + 0.38                                   # la rangée, posée sur deux selles
        caisson(G, Mt, var, 'rangee', X, 0.15, y_bout, yf - 0.02, r0, r1, coll, racine, eclat=eclat)
        for y in (y_bout + 0.35, yf - 0.4):
            G.boite(Mt['fer'], X - 0.05, X + 0.05, y - 0.04, y + 0.04, zb1 + 0.02, r0)
        b1 = 3.50                                                        # le panneau suspendu sous le bras, au bout (3,10–3,50 m)
        caisson(G, Mt, var, 'bas', X, 0.12, y_bout + 0.02, y_bout + 1.02, b1 - 0.40, b1, coll, racine, eclat=eclat)
        for y in (y_bout + 0.15, y_bout + 0.89):
            G.boite(Mt['fer'], X - 0.015, X + 0.015, y - 0.02, y + 0.02, b1 + 0.015, zb0 - 0.02)
        h0 = z_haut - 0.58                                               # le panneau du haut, contre le poteau
        caisson(G, Mt, var, 'haut', X, 0.12, yf - 0.64, yf - 0.02, h0, h0 + 0.32, coll, racine, eclat=eclat)
        for z in (h0 + 0.06, h0 + 0.26):
            G.boite(Mt['fer'], X - 0.015, X + 0.015, yf - 0.02, yf, z - 0.02, z + 0.02)
        xb = X + 0.25                                                    # l'alimentation : un boîtier sur la façade, un câble
        G.boite(Mt['boitier'], xb - 0.06, xb + 0.06, y_mur - 0.08, y_mur, r0 + 0.08, r0 + 0.2)
        G.tube(Mt['gaine'], [(xb, y_mur - 0.08, r0 + 0.14), (xb, yf - 0.1, r0 + 0.14), (X + 0.081, yf - 0.1, r0 + 0.14)], 0.007)
    else:
        # cinq enseignes du quartier, chacune sur sa console (une ou deux selon sa hauteur)
        for face, L, z0, H in (('c1', 0.61, 4.62, 0.29), ('c2', 0.69, 4.25, 0.27), ('c5', 0.65, 3.90, 0.29),
                               ('c3', 0.47, 3.33, 0.47), ('c4', 0.65, 2.96, 0.25)):
            y1 = y_mur - 0.14; y0 = y1 - L
            caisson(G, Mt, var, face, X, 0.12, y0, y1, z0, z0 + H, coll, racine, eclat=eclat)
            for z in ([z0 + H / 2] if H < 0.4 else [z0 + 0.1, z0 + H - 0.1]):
                G.boite(Mt['fer'], X - 0.05, X + 0.05, y1, y1 + 0.008, z - 0.07, z + 0.07)                   # la platine soudée
                G.boite(Mt['fer'], X - 0.003, X + 0.003, y1 + 0.008, y_mur - 0.01, z - 0.03, z + 0.03)       # la console en U
                for za in (z - 0.035, z + 0.03):
                    G.boite(Mt['fer'], X - 0.003, X + 0.035, y1 + 0.008, y_mur - 0.01, za, za + 0.005)
                G.boite(Mt['fer'], X - 0.06, X + 0.06, y_mur - 0.01, y_mur, z - 0.07, z + 0.07)
                for dx in (-0.04, 0.04):
                    for dz in (-0.045, 0.045):
                        G.cyl(Mt['boulon'], (X + dx, y_mur - 0.01, z + dz), (X + dx, y_mur - 0.019, z + dz), 0.008, 6)
    G.objets(coll, f'grappe_{var}', racine)
    return racine
