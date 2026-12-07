# La ville, le kit : le grand rideau de fer de l'immeuble de droite et son coffre, en trois variantes. Les noms sont inventés.
# Deux travées de 1,73 m, un poteau amovible entre elles, posées sur un seuil en béton, devant la façade (un rideau « en applique ») :
#   - les lames profilées (pas de 75 mm, bombées), qui entrent dans des coulisses en U ;
#   - la barre basse, son joint en caoutchouc, deux poignées et une serrure par travée ;
#   - le coffre en tôle pliée (la face, les lèvres, les joues, les vis) et, au-dessus, la poutre de l'immeuble ;
#   - les peintures des lames (ville/outils/rideau_faces.py), posées sous la crasse et les coulures.
#   A  comme la référence : la tôle peinte en brun, la face du coffre plus claire ; sur la travée de gauche, le message
#      DON'T DIE / WONDERING à la bombe blanche. Retenu le 07/12 : le défaut de la scène ; B et C restent dans le kit, et les
#      autres graffitis essayés sur A (ville/textures/rideau/A1–A3) se chargent avec peinture=.
#   B  la tôle galvanisée brute, salie et coulée ; le graffiti rempli, une affiche « For rent », des autocollants, un cadenas ;
#   C  une peinture de rideau (la quincaillerie Mori, un coucher de soleil sur la mer), les coulisses et le coffre peints en vert,
#      une boîte aux lettres dans les lames.
# Dans la scène (metro-entree.py rideau=A|B|C) : les lames de x = 5,25 à 8,83, le poteau de 6,98 à 7,10, la façade en y = 12,
# le seuil de 0,15 à 0,25 m, le haut des lames à 2,79 m, le coffre jusqu'à 3,02 m, la poutre jusqu'à 3,15 m (projetés depuis la référence).
import bpy, bmesh, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl
from auvent import Geo

TEXTURES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'rideau'))
PAS = 0.075                                                   # le pas des lames
PROFIL = ((0.0, 0.003), (0.003, 0.003), (0.0055, -0.0015), (0.012, -0.0032), (0.0375, -0.0045),
          (0.063, -0.0032), (0.0695, -0.0015), (0.072, 0.003))  # (z dans le pas, décalage en y : négatif = vers la rue) : une face
                                                                 # à peine bombée, un joint étroit et net entre deux lames

def mats(var):
    tole = {'A': ((0.22, 0.12, 0.065), 0.55, 0.15, ((0.1, 0.07, 0.05), 0.22), 0.6, None),
            'B': ((0.5, 0.51, 0.5), 0.38, 0.8, ((0.2, 0.19, 0.17), 0.3), 0.8, None),
            'C': ((0.8, 0.74, 0.62), 0.5, 0.0, ((0.3, 0.27, 0.22), 0.3), 0.45, None)}[var]
    cadre = {'A': tole, 'B': tole, 'C': ((0.07, 0.17, 0.13), 0.5, 0.1, ((0.05, 0.06, 0.05), 0.35), 0.45, None)}[var]
    coffre = {'A': ((0.3, 0.19, 0.11), 0.55, 0.15, ((0.12, 0.09, 0.06), 0.25), 0.6, None), 'B': tole, 'C': cadre}[var]   # A : la face plus claire, comme la référence
    def m(nom, t): return cl.materiau(f'ri_{var}_{nom}', t[0], t[1], t[2], sale=t[3], coulures=t[4], rouille=t[5])
    return dict(
        tole=tole, cadre=m('cadre', cadre), coffre=m('coffre', coffre), barre=m('barre', cadre),
        poutre=cl.materiau('ri_poutre', (0.055, 0.04, 0.03), 0.6, 0.2, sale=((0.03, 0.025, 0.02), 0.4), coulures=0.5),
        seuil=cl.materiau('ri_seuil', (0.3, 0.29, 0.27), 0.85, 0.0, sale=((0.16, 0.15, 0.14), 0.5), coulures=0.3),
        caoutchouc=cl.materiau('ri_caoutchouc', (0.02, 0.02, 0.02), 0.8, 0.0),
        acier=cl.materiau('ri_acier', (0.55, 0.55, 0.53), 0.3, 0.9),
        laiton=cl.materiau('ri_laiton', (0.55, 0.4, 0.16), 0.35, 0.9),
        noir=cl.materiau('ri_noir', (0.01, 0.01, 0.01), 0.6, 0.0),
    )

def mat_lames(var, tole, baie, peinture=None):
    """La tôle des lames, et la peinture de la travée posée dessous la crasse (l'image entière sur la travée)."""
    m = cl.materiau(f'ri_{var}_lames_{baie}' + (f'_{peinture}' if peinture else ''), tole[0], tole[1], tole[2], sale=tole[3], coulures=tole[4], rouille=tole[5])
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    if any(n.type == 'TEX_IMAGE' for n in nt.nodes): return m
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES, peinture or var, f'{baie}.png')); im.extension = 'CLIP'
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*tole[0], 1)
    nt.links.new(im.outputs['Alpha'], mx.inputs['Factor']); nt.links.new(im.outputs['Color'], mx.inputs[7])
    premier = [n for n in nt.nodes if n.type == 'MIX' and n is not mx and n.data_type == 'RGBA' and not n.inputs[6].is_linked]
    if premier: nt.links.new(mx.outputs[2], premier[0].inputs[6])          # la crasse et les coulures passent par-dessus la peinture
    else: nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    return m

def lames(nom, mat, xa, xb, yS, z0, z1, zu0, zu1, coll, parent, rentre=0.03):
    """Les lames d'une travée, de z0 à z1 (le haut entre dans le coffre), de xa − rentre à xb + rentre (dans les coulisses).
    Les UV : u de xa à xb, v de zu0 à zu1 (la peinture couvre la travée visible)."""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap')
    pts = []; z = z0
    while z < z1 - 1e-6:
        for dz, dy in PROFIL:
            if z + dz <= z1: pts.append((z + dz, dy))
        z += PAS
    pts.append((z1, PROFIL[0][1]))
    xs = (xa - rentre, xb + rentre)
    rang = [[bm.verts.new((x, yS + dy, zz)) for x in xs] for zz, dy in pts]
    for i in range(len(rang) - 1):
        f = bm.faces.new((rang[i][0], rang[i][1], rang[i + 1][1], rang[i + 1][0]))
        f.smooth = pts[i][1] < 0 and pts[i + 1][1] < 0                     # la face bombée lisse, le joint net
        for l in f.loops:
            co = l.vert.co; l[uv].uv = ((co.x - xa) / (xb - xa), (co.z - zu0) / (zu1 - zu0))
    bm.normal_update()
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nom, me); coll.objects.link(o); me.materials.append(mat); o.parent = parent
    if o.data.polygons[0].normal.y > 0:                                   # les faces regardent la rue
        me.flip_normals()
    return o

def coulisse(G, m, xe, sens, yS, z0, z1, y_mur):
    """Une coulisse en U, ouverte vers la travée (sens +1 : la travée est à droite de xe)."""
    a, b = (xe - 0.04, xe) if sens > 0 else (xe, xe + 0.04)
    G.boite(m, a, b, yS - 0.025, yS - 0.02, z0, z1); G.boite(m, a, b, yS + 0.02, yS + 0.025, z0, z1)
    w = (xe - 0.045, xe - 0.04) if sens > 0 else (xe + 0.04, xe + 0.045)
    G.boite(m, w[0], w[1], yS - 0.025, yS + 0.025, z0, z1)
    for z in [z0 + 0.25 + k * 0.6 for k in range(int((z1 - z0 - 0.3) / 0.6) + 1)]:     # les pattes de fixation au mur
        G.boite(m, a + 0.008, b - 0.008, yS + 0.025, y_mur, z, z + 0.05)

def barre_basse(G, Mt, var, xa, xb, yS, zs):
    W = xb - xa; zc = zs + 0.04
    G.boite(Mt['caoutchouc'], xa - 0.03, xb + 0.03, yS - 0.006, yS + 0.006, zs, zs + 0.012)
    G.boite(Mt['barre'], xa - 0.03, xb + 0.03, yS - 0.018, yS + 0.016, zs + 0.012, zs + 0.07)
    for z in (zs + 0.022, zs + 0.058):                                                   # les nervures de l'extrusion
        G.boite(Mt['barre'], xa + 0.002, xb - 0.002, yS - 0.021, yS - 0.018, z - 0.004, z + 0.004)
    for x in (xa + 0.25 * W, xa + 0.75 * W):                                             # les poignées
        for dx in (-0.055, 0.055):
            G.cyl(Mt['acier'], (x + dx, yS - 0.018, zc), (x + dx, yS - 0.05, zc), 0.007, 10)
        G.cyl(Mt['acier'], (x - 0.062, yS - 0.05, zc), (x + 0.062, yS - 0.05, zc), 0.008, 10)
    xc = (xa + xb) / 2                                                                   # la serrure
    G.boite(Mt['acier'], xc - 0.025, xc + 0.025, yS - 0.025, yS - 0.021, zs + 0.016, zs + 0.066)          # devant les nervures
    G.cyl(Mt['acier'], (xc, yS - 0.025, zc), (xc, yS - 0.03, zc), 0.011, 16)
    G.boite(Mt['noir'], xc - 0.0015, xc + 0.0015, yS - 0.0306, yS - 0.03, zc - 0.006, zc + 0.006)

def rideau(var, coll, x0=5.25, x1=8.83, poteau=(6.98, 7.10), y_mur=12.0, z_sol=0.15, z_seuil=0.25, z_haut=2.79,
           z_coffre=3.02, z_poutre=3.15, x_poutre=(4.52, 9.20), peinture=None):
    """peinture : le dossier des peintures des lames dans ville/textures/rideau (par défaut, celui de la variante)."""
    Mt = mats(var); G = Geo()
    racine = bpy.data.objects.new(f'rideau_{var}', None); coll.objects.link(racine)
    yS = y_mur - 0.04                                                                    # le plan des lames
    baies = (('b1', x0, poteau[0]), ('b2', poteau[1], x1))
    zl = z_seuil + 0.07                                                                  # le bas des lames, sur la barre basse
    for nom, xa, xb in baies:
        lames(f'rideau_{var}_lames_{nom}', mat_lames(var, Mt['tole'], nom, peinture), xa, xb, yS, zl, z_haut + 0.06, z_seuil, z_haut, coll, racine)
        barre_basse(G, Mt, var, xa, xb, yS, z_seuil)
    coulisse(G, Mt['cadre'], x0, +1, yS, z_seuil, z_haut, y_mur); coulisse(G, Mt['cadre'], x1, -1, yS, z_seuil, z_haut, y_mur)
    p0, p1 = poteau; pm = (p0 + p1) / 2                                                  # le poteau du milieu et ses deux coulisses
    G.boite(Mt['cadre'], p0, p1, yS - 0.025, yS - 0.02, z_seuil, z_haut); G.boite(Mt['cadre'], p0, p1, yS + 0.02, yS + 0.025, z_seuil, z_haut)
    G.boite(Mt['cadre'], pm - 0.02, pm + 0.02, yS - 0.02, yS + 0.02, z_seuil + 0.01, z_haut)
    G.boite(Mt['acier'], pm - 0.025, pm + 0.025, yS - 0.03, yS + 0.03, z_seuil, z_seuil + 0.01)        # sa platine au sol
    # le seuil en béton
    G.boite(Mt['seuil'], x0 - 0.11, x1 + 0.11, y_mur - 0.30, y_mur, z_sol, z_seuil)
    # le coffre : la face, les lèvres, le fond (fendu pour les lames), le dessus, les joues, les vis
    ca, cb, yf = x0 - 0.11, x1 + 0.11, y_mur - 0.33
    G.boite(Mt['coffre'], ca, cb, yf, yf + 0.002, z_haut, z_coffre)
    G.boite(Mt['coffre'], ca, cb, yf + 0.002, yf + 0.03, z_haut, z_haut + 0.002)
    G.boite(Mt['coffre'], ca, cb, yf + 0.03, yS - 0.02, z_haut, z_haut + 0.002); G.boite(Mt['coffre'], ca, cb, yS + 0.02, y_mur, z_haut, z_haut + 0.002)
    G.boite(Mt['coffre'], ca, cb, yf, y_mur, z_coffre - 0.002, z_coffre)
    for xj in (ca, cb - 0.002):
        G.boite(Mt['coffre'], xj, xj + 0.002, yf + 0.002, y_mur, z_haut + 0.002, z_coffre - 0.002)
    for k in range(int((cb - ca) / 0.5) + 1):
        x = ca + 0.06 + k * (cb - ca - 0.12) / int((cb - ca) / 0.5)
        G.cyl(Mt['acier'], (x, yf, (z_haut + z_coffre) / 2), (x, yf - 0.004, (z_haut + z_coffre) / 2), 0.006, 8)
    # la poutre de l'immeuble : un U, l'âme devant
    pa, pb = x_poutre; yp = y_mur - 0.36
    G.boite(Mt['poutre'], pa, pb, yp, yp + 0.008, z_coffre, z_poutre)
    G.boite(Mt['poutre'], pa, pb, yp + 0.008, y_mur, z_coffre, z_coffre + 0.01); G.boite(Mt['poutre'], pa, pb, yp + 0.008, y_mur, z_poutre - 0.01, z_poutre)
    if var == 'B':                                                                       # un cadenas sur la travée de gauche
        xa, xb = baies[0][1], baies[0][2]; xc = xa + 0.62
        zs = z_seuil
        G.boite(Mt['acier'], xc - 0.02, xc + 0.02, yS - 0.025, yS - 0.021, zs + 0.03, zs + 0.066)            # l'auberon, devant les nervures
        G.cyl(Mt['acier'], (xc, yS - 0.025, zs + 0.056), (xc, yS - 0.04, zs + 0.056), 0.004, 8)             # son crampon
        G.cyl(Mt['acier'], (xc, yS - 0.04, zs + 0.052), (xc, yS - 0.04, zs + 0.036), 0.004, 8)              # l'anse du cadenas
        G.boite(Mt['laiton'], xc - 0.02, xc + 0.02, yS - 0.05, yS - 0.03, zs + 0.004, zs + 0.036)           # le corps du cadenas
    if var == 'C':                                                                       # la boîte aux lettres, posée sur les lames
        xa = baies[0][1]; xm, zm = xa + 0.45, 1.0 + (z_seuil - 0.25)
        G.boite(Mt['acier'], xm - 0.16, xm + 0.16, yS - 0.0115, yS - 0.0085, zm - 0.045, zm + 0.045)
        G.boite(Mt['noir'], xm - 0.13, xm + 0.13, yS - 0.0118, yS - 0.0114, zm - 0.012, zm + 0.012)
        G.boite(Mt['acier'], xm - 0.135, xm + 0.135, yS - 0.02, yS - 0.0115, zm + 0.014, zm + 0.03)               # le volet
    G.objets(coll, f'rideau_{var}', racine)
    return racine
