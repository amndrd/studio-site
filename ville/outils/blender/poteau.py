# La ville, le kit : le poteau du trottoir, à droite de l'entrée du métro (scène 1), en trois variantes.
# Dans la référence : un mât d'acier mince et sombre (brun-noir, satiné), à 33 cm de la bordure, devant le rideau de fer de droite.
# Il est étagé : Ø 114,3 mm jusqu'à 1,33 m au-dessus du trottoir, un cône de raccord, puis Ø 76,3 mm ; son haut sort de l'image
# (au-dessus de 3 m). C'est un mât de lampadaire ou de petit poteau d'acier, pas un poteau électrique en béton (30 à 40 cm).
# Les trois variantes gardent ce mât tel quel ; elles changent ce qu'il porte, au-dessus de l'image.
#   A  le lampadaire du trottoir : le mât se courbe vers la rue à 4 m et porte une tête LED plate, sa cellule sur le dessus ;
#      la plaque du numéro de l'arrondissement, la trappe de visite en bas.
#   B  le lampadaire de la rue commerçante (Ekimae Ginza) : un col de cygne et sa lanterne carrée pendue, l'enseigne verticale
#      de la rue (lisible des deux côtés), un haut-parleur à pavillon pour la musique de la rue.
#   C  le petit poteau d'arrivée électrique (un « hikikomi-chū ») : le fil de branchement arrive de l'autre côté de la rue,
#      s'amarre sur un isolateur, fait une boucle d'égouttage et entre dans le mât par une crosse ; le câble descend dedans
#      jusqu'à la trappe. Un éclairage de sécurité (un « bōhan-tō ») sur une console, la plaque jaune de danger.
# Le mât est construit autour de son axe, la rue vers −y ; le dos (la trappe, les plaques) est tourné de `dos` degrés
# (90 = +y), pour le cacher de la caméra de la référence.
# usage : import poteau ; poteau.poteau('A', coll, x=3.98, y=7.30, z_sol=0.15, dos=61.4)
# Retenu le 08/12 : A, le lampadaire du trottoir (le défaut de la scène) ; B et C restent dans le kit.
import bpy, bmesh, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl          # le matériau sali, les tubes
from armoire import G4, Imp        # les boîtes, les cylindres, les anneaux, les tours ; les faces imprimées

TEXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'poteau')
R1, R2 = 0.05715, 0.03815          # Ø 114,3 et 76,3 mm
H1, H2 = 1.33, 1.50                # le cône de raccord, au-dessus du trottoir

class G5(G4):
    def tronc(s, m, cx, cy, z0, a0, z1, a1):
        """Un tronc de pyramide carrée (axes x, y) : demi-côté a0 en z0, a1 en z1 (0 : une pointe)."""
        bm = s._b(m)
        def carre(a, z): return [bm.verts.new((cx + sx * a, cy + sy * a, z)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        A = carre(a0, z0); B = [bm.verts.new((cx, cy, z1))] if a1 < 1e-6 else carre(a1, z1)
        fs = [bm.faces.new(A[::-1])]
        for k in range(4):
            j = (k + 1) % 4
            fs.append(bm.faces.new((A[k], A[j], B[0]) if len(B) == 1 else (A[k], A[j], B[j], B[k])))
        if len(B) == 4: fs.append(bm.faces.new(B))
        bmesh.ops.recalc_face_normals(bm, faces=fs)

def imprime(nom, var, face, couleur, rough=0.4, metal=0.0, sale=None):
    """La plaque peinte, l'image posée dessous la crasse (comme armoire.imprime, avec les textures du poteau)."""
    m = cl.materiau(nom, couleur, rough, metal, sale=sale)
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    if any(n.type == 'TEX_IMAGE' for n in nt.nodes): return m
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES, var, f'{face}.png'), check_existing=True)
    im.extension = 'CLIP'; im.interpolation = 'Cubic'
    hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 1.15
    nt.links.new(im.outputs['Color'], hs.inputs['Color'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*couleur, 1)
    nt.links.new(im.outputs['Alpha'], mx.inputs['Factor']); nt.links.new(hs.outputs['Color'], mx.inputs[7])
    premier = [n for n in nt.nodes if n.type == 'MIX' and n.name != mx.name and n.data_type == 'RGBA' and not n.inputs[6].is_linked]
    nt.links.new(mx.outputs[2], premier[0].inputs[6] if premier else b.inputs['Base Color'])
    return m

def plaque(nom, m, x0, x1, y0, y1, z0, z1, faces, coll, parent, biseau=0.0006):
    """Une plaque imprimée sur une ou deux faces (−y, +y, −x, +x), l'image entière, à l'endroit vue de devant."""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap')
    V = {(i, j, k): bm.verts.new((x, y, z)) for i, x in enumerate((x0, x1)) for j, y in enumerate((y0, y1)) for k, z in enumerate((z0, z1))}
    for nf, q in Imp.QUADS.items():
        f = bm.faces.new([V[t] for t in q])
        for l in f.loops:
            co = l.vert.co
            if nf in faces:
                u = {'-y': (co.x - x0) / (x1 - x0), '+y': (x1 - co.x) / (x1 - x0), '-x': (y1 - co.y) / (y1 - y0), '+x': (co.y - y0) / (y1 - y0)}[nf]
                l[uv].uv = (u, (co.z - z0) / (z1 - z0))
            else: l[uv].uv = (-2.0, -2.0)
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nom, me); coll.objects.link(o); me.materials.append(m); o.parent = parent
    b = o.modifiers.new('biseau', 'BEVEL'); b.width = biseau; b.segments = 2; b.limit_method = 'ANGLE'
    return o

def mats(var):
    mt = cl.materiau
    M = dict(peinture=mt('po_peinture', (0.030, 0.024, 0.019), 0.36, sale=((0.055, 0.05, 0.045), 0.35), coulures=0.35,
                         rouille=((0.09, 0.045, 0.02), -0.45)),
             scellement=mt('po_scellement', (0.17, 0.165, 0.155), 0.9, sale=((0.07, 0.065, 0.06), 0.5)),
             inox=mt('po_inox', (0.56, 0.56, 0.55), 0.32, 1.0, sale=((0.25, 0.24, 0.22), 0.3)),
             galva=mt('po_galva', (0.42, 0.42, 0.41), 0.42, 0.85, sale=((0.2, 0.19, 0.17), 0.4)),
             vis=mt('po_vis', (0.5, 0.5, 0.49), 0.35, 1.0),
             cable=mt('po_cable', (0.014, 0.014, 0.015), 0.55),
             caoutchouc=mt('po_caoutchouc', (0.02, 0.02, 0.02), 0.7))
    if var == 'A':
        M.update(vasque=mt('po_A_vasque', (0.82, 0.83, 0.8), 0.28), cellule=mt('po_A_cellule', (0.32, 0.24, 0.12), 0.12))
    elif var == 'B':
        M.update(verre=mt('po_B_verre', (0.8, 0.77, 0.7), 0.3), hp=mt('po_B_hp', (0.68, 0.68, 0.66), 0.45, sale=((0.35, 0.34, 0.31), 0.45), coulures=0.4),
                 laiton=mt('po_B_laiton', (0.5, 0.36, 0.16), 0.35, 1.0, sale=((0.2, 0.16, 0.08), 0.4)))
    else:
        M.update(isolateur=mt('po_C_isolateur', (0.55, 0.56, 0.55), 0.5, sale=((0.3, 0.3, 0.28), 0.35)),
                 crosse=mt('po_C_crosse', (0.16, 0.16, 0.16), 0.5, sale=((0.08, 0.08, 0.075), 0.4)),
                 lampe=mt('po_C_lampe', (0.74, 0.75, 0.73), 0.4, sale=((0.4, 0.4, 0.37), 0.45), coulures=0.4),
                 vasque=mt('po_C_vasque', (0.86, 0.87, 0.85), 0.25))
    return M

def mat_imprime(var, face):
    return imprime(f'po_{var}_{face}', var, face, (0.86, 0.87, 0.85), 0.38, sale=((0.45, 0.44, 0.4), 0.35))

def arc_yz(yc, zc, R, a0, a1, n=12):
    """Un arc dans le plan x = 0 : y = yc + R cos a, z = zc + R sin a."""
    return [(0.0, yc + R * math.cos(a0 + (a1 - a0) * k / n), zc + R * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]

def mat_mat(G, M, zs, z_haut, fin):
    """Le mât étagé, de 25 cm sous le trottoir jusqu'à z_haut ; fin = la fin du profil (une liste de (rayon, z))."""
    p = [(0.0, zs - 0.25), (R1, zs - 0.25), (R1, zs + H1 - 0.01), (R1, zs + H1), (R2, zs + H2), (R2, zs + H2 + 0.01), (R2, z_haut)] + fin
    G.tour(M['peinture'], (0, 0, 0), (0, 0, 1), [(r, z) for r, z in p], n=40)
    G.anneau(M['scellement'], (0, 0, zs), (0, 0, 1), R1, R1 + 0.035, 0.0, 0.012, n=40, r_out2=R1 + 0.02)     # le scellement

def dos(G, M, var, zs, coll, racine, angle):
    """Au dos : la trappe de visite, la plaque du numéro sur ses deux colliers (et la plaque de danger de C). Construit vers +y,
    puis tourné de `angle`."""
    objs = []
    # la trappe, une tôle cintrée de 9 cm, deux vis
    t = 0.045 / R1; n = 10; ep = 0.0025
    ext = [((R1 + ep) * math.cos(math.pi / 2 - t + 2 * t * k / n), (R1 + ep) * math.sin(math.pi / 2 - t + 2 * t * k / n)) for k in range(n + 1)]
    inn = [((R1 + 0.0002) * math.cos(math.pi / 2 + t - 2 * t * k / n), (R1 + 0.0002) * math.sin(math.pi / 2 + t - 2 * t * k / n)) for k in range(n + 1)]
    G.prisme(M['peinture'], ext + inn, zs + 0.30, zs + 0.62, 'z', lisses=set(range(n)))
    for z in (zs + 0.325, zs + 0.595):
        G.cyl(M['vis'], (0, R1 + ep, z), (0, R1 + ep + 0.002, z), 0.0045, 8)
    # la plaque du numéro, sur le bas du mât
    pl = [('plaque', zs + 0.95, zs + 1.17, 0.08, R1)]
    if var == 'C': pl.append(('danger', zs + 1.70, zs + 1.84, 0.10, R2))
    for face, z0, z1, l, r in pl:
        y0 = r + 0.004
        objs.append(plaque(f'poteau_{var}_{face}', mat_imprime(var, face), -l / 2, l / 2, y0, y0 + 0.0015, z0, z1, ('+y',), coll, racine))
        for zb in (z0 + 0.03, z1 - 0.03):                                                   # les colliers et leurs pattes, peints comme le mât
            G.anneau(M['peinture'], (0, 0, zb - 0.006), (0, 0, 1), r, r + 0.0008, 0.0, 0.012, n=40)
            for sx in (-1, 1):
                G.boite(M['peinture'], sx * l * 0.32 - 0.006, sx * l * 0.32 + 0.006, r + 0.0006, y0, zb - 0.006, zb + 0.006)
    objs += G.objets(coll, f'poteau_{var}_dos', parent=racine, biseau=0.0005)
    for o in objs: o.rotation_euler.z = math.radians(angle - 90)

def poteau(var, coll, x=3.98, y=7.30, z_sol=0.15, dos_angle=61.4):
    M = mats(var); G = G5(); Gp = G5(); Gd = G5()
    racine = bpy.data.objects.new(f'poteau_{var}', None); coll.objects.link(racine); racine.location = (x, y, 0.0)
    cl.RACINE[0] = racine
    zs = z_sol
    if var == 'A':
        zc, Rb, L = zs + 4.0, 0.35, 0.25
        mat_mat(G, M, zs, zc, [(0.0, zc)])
        pts = [(0, 0, zc - 0.02)] + arc_yz(-Rb, zc, Rb, 0.0, math.pi / 2, 16) + [(0, -Rb - L, zc + Rb)]
        cl.tube('poteau_A_bras', pts, R2, M['peinture'], coll, lisse=False, res=7)
        yb, zm = -Rb - L, zc + Rb                                                            # la tête, accrochée au bout du bras
        Gp.anneau(M['peinture'], (0, yb, zm), (0, 1, 0), R2, R2 + 0.007, 0.0, 0.05, n=40)    # la douille
        def contour(l, w, r, n=6):
            c = []
            # un rectangle aux coins arrondis, de y = 0 (le bras) à y = −l, de x = −w/2 à w/2
            coins = ((w / 2 - r, -l + r, -math.pi / 2, 0.0), (w / 2 - r, -r, 0.0, math.pi / 2), (-w / 2 + r, -r, math.pi / 2, math.pi), (-w / 2 + r, -l + r, math.pi, 1.5 * math.pi))
            for cx, cy, a0, a1 in coins:
                c += [(cx + r * math.cos(a0 + (a1 - a0) * k / n), cy + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
            return c
        z0 = zm - 0.05
        tete = [(px, py + yb) for px, py in contour(0.52, 0.22, 0.05)]
        G.prisme(M['peinture'], tete, z0, z0 + 0.065, 'z')
        G.prisme(M['peinture'], [(px * 0.88, (py + 0.26) * 0.94 - 0.26 + yb) for px, py in contour(0.52, 0.22, 0.05)], z0 + 0.065, z0 + 0.10, 'z')
        Gp.prisme(M['vasque'], [(px * 0.8, py * 0.9 + yb - 0.026) for px, py in contour(0.52, 0.22, 0.05)], z0 - 0.006, z0, 'z')   # la vasque
        Gp.cyl(M['peinture'], (0, yb - 0.08, z0 + 0.10), (0, yb - 0.08, z0 + 0.118), 0.022, 20)                       # la cellule
        Gp.tour(M['cellule'], (0, yb - 0.08, z0 + 0.118), (0, 0, 1), [(0.019, 0.0), (0.019, 0.006), (0.014, 0.018), (0.0, 0.022)], n=20)
    elif var == 'B':
        zc, Rb, ra = zs + 4.3, 0.40, 0.0243
        mat_mat(G, M, zs, zc - 0.06, [(R2 + 0.008, zc - 0.06), (R2 + 0.008, zc), (0.032, zc + 0.02), (ra, zc + 0.035), (0.0, zc + 0.035)])
        pts = [(0, 0, zc + 0.03), (0, 0, zc + 0.08)] + arc_yz(-Rb, zc + 0.08, Rb, 0.0, math.pi, 20) + [(0, -2 * Rb, zc + 0.02)]
        cl.tube('poteau_B_col', pts, ra, M['peinture'], coll, lisse=False, res=5)
        # la lanterne carrée, pendue au bout du col
        yl, zt = -2 * Rb, zc + 0.02
        Gp.tour(M['peinture'], (0, yl, zt), (0, 0, -1), [(ra + 0.004, 0.0), (ra + 0.004, 0.03), (0.018, 0.045), (0.018, 0.05), (0.0, 0.05)], n=24)
        z1 = zt - 0.05
        G.tronc(M['peinture'], 0, yl, z1 - 0.10, 0.17, z1, 0.03)                               # le toit
        G.boite(M['peinture'], -0.155, 0.155, yl - 0.155, yl + 0.155, z1 - 0.12, z1 - 0.10)    # la ceinture du haut
        zb = z1 - 0.42
        for sx in (-1, 1):
            for sy in (-1, 1):
                G.boite(M['peinture'], sx * 0.13 - 0.012, sx * 0.13 + 0.012, yl + sy * 0.13 - 0.012, yl + sy * 0.13 + 0.012, zb, z1 - 0.12)
        for sx, sy in ((1, 0), (-1, 0), (0, 1), (0, -1)):                                      # les quatre vitres
            if sx: Gp.boite(M['verre'], sx * 0.13 - 0.003, sx * 0.13 + 0.003, yl - 0.118, yl + 0.118, zb + 0.02, z1 - 0.12)
            else: Gp.boite(M['verre'], -0.118, 0.118, yl + sy * 0.13 - 0.003, yl + sy * 0.13 + 0.003, zb + 0.02, z1 - 0.12)
        G.boite(M['peinture'], -0.145, 0.145, yl - 0.145, yl + 0.145, zb, zb + 0.02)            # le fond
        G.tronc(M['peinture'], 0, yl, zb - 0.06, 0.03, zb, 0.13)
        Gp.tour(M['laiton'], (0, yl, zb - 0.06), (0, 0, -1), [(0.012, 0.0), (0.012, 0.01), (0.02, 0.025), (0.0, 0.045)], n=16)   # la goutte
        # l'enseigne de la rue, à côté du mât (vers la rue), au-dessus de l'image : lisible des deux côtés
        e0, e1 = zs + 3.05, zs + 3.05 + 0.96; ya, yb_ = -0.07, -0.37
        plaque('poteau_B_enseigne', mat_imprime('B', 'enseigne'), -0.006, 0.006, yb_, ya, e0, e1, ('-x', '+x'), coll, racine, biseau=0.0015)
        for z in (e0 + 0.10, e1 - 0.10):                                                         # ses deux consoles et leurs colliers
            G.anneau(M['peinture'], (0, 0, z - 0.02), (0, 0, 1), R2, R2 + 0.005, 0.0, 0.04, n=40)
            G.boite(M['peinture'], -0.012, 0.012, ya - 0.002, -R2 - 0.004, z - 0.015, z + 0.015)
            G.boite(M['peinture'], -0.012, -0.006, ya - 0.04, ya - 0.002, z - 0.015, z + 0.015)
            G.boite(M['peinture'], 0.006, 0.012, ya - 0.04, ya - 0.002, z - 0.015, z + 0.015)
            for sx in (-1, 1): Gp.cyl(M['vis'], (sx * 0.012, ya - 0.02, z), (sx * 0.0145, ya - 0.02, z), 0.005, 8)
        # le haut-parleur à pavillon, vers +x (le long de la rue)
        zh = zs + 3.62
        G.anneau(M['peinture'], (0, 0, zh - 0.03), (0, 0, 1), R2, R2 + 0.005, 0.0, 0.06, n=40)
        G.boite(M['peinture'], R2 + 0.003, 0.11, -0.012, 0.012, zh - 0.012, zh + 0.012)
        G.boite(M['peinture'], 0.095, 0.11, -0.035, 0.035, zh - 0.05, zh + 0.012)               # l'étrier
        Gp.tour(M['hp'], (0.11, 0, zh - 0.06), (1, 0, 0), [(0.0, 0.0), (0.042, 0.0), (0.045, 0.01), (0.045, 0.09), (0.03, 0.1), (0.04, 0.15),
                                                           (0.07, 0.21), (0.105, 0.25), (0.11, 0.256), (0.1, 0.258), (0.0, 0.2)], n=32)
        cl.tube('poteau_B_hp_cable', [(0.115, 0.0, zh - 0.08), (0.08, 0.0, zh - 0.13), (R2 + 0.01, 0.0, zh - 0.16), (R2 - 0.002, 0.0, zh - 0.17)],
                0.004, M['cable'], coll, lisse=True)
        Gp.anneau(M['caoutchouc'], (R2 - 0.001, 0, zh - 0.17), (1, 0, 0), 0.004, 0.009, 0.0, 0.006, n=16)   # le passe-câble
    else:
        zt = zs + 5.6
        mat_mat(G, M, zs, zt, [(R2 + 0.004, zt), (R2 + 0.004, zt + 0.025), (0.026, zt + 0.045), (0.0, zt + 0.055)])
        # la crosse : le câble entre dans le mât par un coude tourné vers le bas, coiffé d'un capuchon
        zg = zs + 5.47; rg = 0.016
        Gp.anneau(M['crosse'], (0, -R2, zg), (0, -1, 0), rg, rg + 0.008, -0.002, 0.006, n=24)
        pts = [(0, -R2 + 0.004, zg), (0, -R2 - 0.035, zg)] + [(0, -R2 - 0.035 - 0.04 * math.sin(a), zg - 0.04 + 0.04 * math.cos(a))
                                                             for a in (math.pi / 2 * k / 8 for k in range(1, 9))]
        cl.tube('poteau_C_crosse', pts, rg, M['crosse'], coll, lisse=False, res=4)
        yg, zbouche = -R2 - 0.075, zg - 0.04
        Gp.tour(M['crosse'], (0, yg, zbouche), (0, 0, -1), [(rg + 0.002, 0.0), (0.03, 0.03), (0.032, 0.036), (0.026, 0.036), (0.014, 0.012)], n=24)
        # l'amarrage : un collier, une patte, un isolateur en bobine ; le fil vient de l'autre côté de la rue
        zd = zs + 5.30
        G.anneau(M['galva'], (0, 0, zd - 0.03), (0, 0, 1), R2, R2 + 0.006, 0.0, 0.06, n=40)
        G.boite(M['galva'], -0.006, 0.006, -0.15, -R2 - 0.004, zd - 0.02, zd + 0.02)
        Gp.anneau(M['galva'], (0, -0.165, zd), (1, 0, 0), 0.012, 0.018, -0.005, 0.005, n=16)   # l'œil
        y_i0, y_i1 = -0.183, -0.283
        Gp.tour(M['isolateur'], (0, y_i0, zd), (0, -1, 0), [(0.0, 0.0), (0.02, 0.0), (0.03, 0.012), (0.03, 0.02), (0.022, 0.03), (0.022, 0.07),
                                                            (0.03, 0.08), (0.03, 0.088), (0.02, 0.1), (0.0, 0.1)], n=24)
        cl.tube('poteau_C_attache', [(0, -0.177, zd), (0, y_i0, zd)], 0.004, M['galva'], coll, lisse=False)
        # le fil de branchement (un câble à deux conducteurs torsadés, vu comme un seul) : la portée, puis la queue jusqu'à la crosse
        a, b, sag = Vector((0.0, y_i1 + 0.01, zd + 0.024)), Vector((-1.0, -13.5, zd + 0.9)), 0.35
        portee = [tuple(a.lerp(b, t) - Vector((0, 0, 4 * sag * t * (1 - t)))) for t in (k / 24 for k in range(25))]
        cl.tube('poteau_C_fil', portee, 0.0075, M['cable'], coll, lisse=True)
        queue = [(0.0, y_i1 + 0.01, zd - 0.024), (0.012, -0.24, zd - 0.06), (0.03, -0.20, zd - 0.16), (0.034, -0.15, zbouche - 0.19),
                 (0.02, -0.12, zbouche - 0.14), (0.004, yg, zbouche - 0.08), (0.0, yg, zbouche - 0.01)]
        cl.tube('poteau_C_queue', queue, 0.0075, M['cable'], coll, lisse=True)
        # l'éclairage de sécurité : un collier, une console vers la rue, un luminaire long et mince
        zl = zs + 4.25
        G.anneau(M['galva'], (0, 0, zl - 0.04), (0, 0, 1), R2, R2 + 0.005, 0.0, 0.08, n=40)
        bras = [(0, -R2 - 0.003, zl), (0, -0.30, zl + 0.05)]
        cl.tube('poteau_C_console', bras, 0.0136, M['galva'], coll, lisse=False, res=4)
        G.boite(M['galva'], -0.02, 0.02, -R2 - 0.004, -R2 - 0.001, zl - 0.04, zl + 0.04)         # la semelle de la console
        yl0 = -0.30
        Gp.anneau(M['lampe'], (0, yl0, zl + 0.05), (0, -1, 0), 0.0136, 0.022, -0.04, 0.0, n=20)   # la douille
        G.prisme(M['lampe'], [(-0.045, yl0), (0.045, yl0), (0.045, yl0 - 0.56), (-0.045, yl0 - 0.56)], zl + 0.02, zl + 0.08, 'z')
        G.prisme(M['lampe'], [(-0.035, yl0 - 0.01), (0.035, yl0 - 0.01), (0.035, yl0 - 0.55), (-0.035, yl0 - 0.55)], zl + 0.08, zl + 0.095, 'z')
        Gp.boite(M['vasque'], -0.036, 0.036, yl0 - 0.53, yl0 - 0.03, zl + 0.012, zl + 0.02)
        cl.tube('poteau_C_lampe_cable', [(0.02, yl0 + 0.01, zl + 0.03), (0.03, -0.2, zl - 0.04), (0.02, -0.08, zl - 0.1), (0.0, -R2 + 0.002, zl - 0.11)],
                0.0035, M['cable'], coll, lisse=True)
        Gp.anneau(M['caoutchouc'], (0, -R2 + 0.001, zl - 0.11), (0, -1, 0), 0.0035, 0.008, 0.0, 0.006, n=16)
    dos(Gd, M, var, zs, coll, racine, dos_angle)
    G.objets(coll, f'poteau_{var}', parent=racine, biseau=0.0012)
    Gp.objets(coll, f'poteau_{var}_petit', parent=racine, biseau=0.0005)
    cl.RACINE[0] = None
    return racine
