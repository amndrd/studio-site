# La ville, le kit : l'enseigne verticale rouge de l'immeuble de droite, une enseigne en drapeau (perpendiculaire à la façade),
# en trois variantes. Les marques sont inventées.
# Retenu le 07/12 : A, le caisson lumineux Kissa Akane (le défaut de la scène) ; B et C restent dans le kit.
#   A  comme la référence : un caisson lumineux de 3,0 × 0,85 × 0,28 m, le corps en tôle peinte rouge, deux faces brun-noir
#      (Kissa Akane, un café à l'ancienne) dessinées par ville/outils/enseigne_faces.py ;
#   B  le néon de Hong Kong : une tôle peinte en noir dans un cadre en tubes carrés, les lettres peintes, et leur contour
#      en tubes de néon rouges (Ramen) et ambre (Nami), sur des supports en verre ; deux bras, deux tirants, un transformateur ;
#   C  l'enseigne d'un immeuble à étages : un caisson rouge de 4,1 m, un bandeau lumineux par locataire, du 2e au 7e.
# Les fixations : des consoles en U, soudées au dos du caisson et boulonnées sur des platines à la façade ; une gaine électrique
# sort du dos, rejoint un boîtier sur la façade et monte le long du mur.
# Toutes les pièces d'un même matériau sont réunies en un objet (comme pour l'auvent).
# Dans la scène (metro-entree.py enseigne=A|B|C) : la face tournée vers l'entrée en x = 6,62, de y = 11,0 à 11,85,
# le bas à 3,20 m (projeté depuis la référence : le bas de l'enseigne est horizontal, elle avance d'environ 0,9 m).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl          # le matériau sali (crasse, coulures, rouille)
from auvent import Geo

TEXTURES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'enseigne'))
POLICE = '/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf'
M = {}

def mats(var):
    m = dict(
        corps=cl.materiau('en_corps', (0.47, 0.07, 0.035), 0.42, 0.05, sale=((0.16, 0.05, 0.03), 0.45), coulures=0.55),
        fer=cl.materiau('en_fer', (0.10, 0.098, 0.095), 0.55, 0.25, sale=((0.05, 0.045, 0.04), 0.4), rouille=((0.11, 0.055, 0.03), 0.08)),
        boulon=cl.materiau('en_boulon', (0.45, 0.45, 0.44), 0.35, 0.85),
        gaine=cl.materiau('en_gaine', (0.50, 0.50, 0.48), 0.55, 0.0, sale=((0.3, 0.29, 0.27), 0.3)),
        boitier=cl.materiau('en_boitier', (0.58, 0.58, 0.56), 0.5, 0.0, sale=((0.3, 0.29, 0.27), 0.45), coulures=0.4),
    )
    if var == 'B':
        m.update(
            tole=cl.materiau('en_B_tole', (0.018, 0.017, 0.016), 0.55, 0.05, sale=((0.05, 0.045, 0.04), 0.35), coulures=0.4),
            peinture=cl.materiau('en_B_lettres', (0.78, 0.70, 0.52), 0.5, 0.0, sale=((0.4, 0.35, 0.28), 0.3)),
            neon_r=cl.materiau('en_B_neon_rouge', (1.0, 0.07, 0.03), 0.2, 0.0, emit=18.0),
            neon_a=cl.materiau('en_B_neon_ambre', (1.0, 0.45, 0.08), 0.2, 0.0, emit=14.0),
            verre=cl.materiau('en_B_verre', (0.75, 0.75, 0.72), 0.15, 0.0),
            electrode=cl.materiau('en_B_electrode', (0.03, 0.03, 0.03), 0.4, 0.0),
            transfo=cl.materiau('en_B_transfo', (0.32, 0.33, 0.33), 0.45, 0.6, sale=((0.15, 0.14, 0.13), 0.5), coulures=0.5),
        )
    return m

def mat_face(var, eclat):
    """La face : l'image en couleur de base et en émission (le caisson est éclairé de l'intérieur), sous une plaque d'acrylique."""
    nom = f'en_{var}_face'
    if nom in M: return M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES, var, 'face.png')); im.interpolation = 'Cubic'
    hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 1.3   # AgX désature les couleurs vives
    nt.links.new(im.outputs['Color'], hs.inputs['Color'])
    nt.links.new(hs.outputs['Color'], b.inputs['Base Color']); nt.links.new(hs.outputs['Color'], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = eclat; b.inputs['Roughness'].default_value = 0.22
    try: b.inputs['Coat Weight'].default_value = 0.3
    except KeyError: pass
    M[nom] = m; return m

class G2(Geo):
    def boule(s, m, c, r, n=12):
        bm = s._b(m); res = bmesh.ops.create_uvsphere(bm, u_segments=n, v_segments=n // 2, radius=r)
        bmesh.ops.translate(bm, vec=Vector(c), verts=res['verts'])
        for f in {f for v in res['verts'] for f in v.link_faces}: f.smooth = True
    def tube(s, m, pts, r, n=12):
        """Une gaine ou un câble par des points : des tronçons droits, une boule à chaque coude."""
        for a, b in zip(pts, pts[1:]): s.cyl(m, a, b, r, n)
        for p in pts[1:-1]: s.boule(m, p, r, n)

def face_x(nom, mat, x, y0, y1, z0, z1, cote, coll, parent):
    """Une face tournée vers −x (cote −1) ou +x (cote +1), l'image entière, lisible de son côté."""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap')
    pts = ((x, y1, z0), (x, y0, z0), (x, y0, z1), (x, y1, z1)) if cote < 0 else ((x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1))
    f = bm.faces.new([bm.verts.new(p) for p in pts])
    for l, t in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = t
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nom, me); coll.objects.link(o); me.materials.append(mat); o.parent = parent
    return o

# ── A et C : le caisson lumineux ──
def caisson(G, Mt, var, X, T, y0, y1, z0, z1, coll, parent, c=0.04, eclat=1.0):
    co = Mt['corps']
    G.boite(co, X + 0.02, X + T - 0.02, y0, y1, z0, z1)                       # le corps en tôle
    mf = mat_face(var, eclat)
    for cote, xf, (a, b) in ((-1, X, (X - 0.008, X + 0.02)), (1, X + T, (X + T - 0.02, X + T + 0.008))):
        face_x(f'enseigne_{var}_face_{"g" if cote < 0 else "d"}', mf, xf, y0 + c, y1 - c, z0 + c, z1 - c, cote, coll, parent)
        G.boite(co, a, b, y0, y1, z0, z0 + c); G.boite(co, a, b, y0, y1, z1 - c, z1)            # le cadre de la face
        G.boite(co, a, b, y0, y0 + c, z0 + c, z1 - c); G.boite(co, a, b, y1 - c, y1, z0 + c, z1 - c)
    G.boite(co, X - 0.02, X + T + 0.02, y0 - 0.02, y1, z1, z1 + 0.025)          # le chapeau, qui déborde pour la pluie
    G.boite(co, X - 0.008, X + T + 0.008, y0, y1, z0 - 0.012, z0)              # le fond
    G.boite(co, X + 0.05, X + T - 0.05, y0 - 0.004, y0, z0 + 0.25, z0 + 0.75)  # la trappe de visite, au bout
    for x in (X + 0.075, X + T - 0.075):
        for z in (z0 + 0.275, z0 + 0.725):
            G.cyl(Mt['boulon'], (x, y0 - 0.004, z), (x, y0 - 0.008, z), 0.006, 8)
    for y in (y0 + 0.15, y1 - 0.15):                                            # les anneaux de levage
        G.boite(Mt['fer'], X + T / 2 - 0.004, X + T / 2 + 0.004, y - 0.04, y + 0.04, z1 + 0.025, z1 + 0.085)

def fixations(G, Mt, xc, y1, y_mur, zs):
    """Une console en U par hauteur : soudée au dos sur une platine, boulonnée à la façade sur une autre (4 chevilles)."""
    fer, bo = Mt['fer'], Mt['boulon']
    for z in zs:
        G.boite(fer, xc - 0.07, xc + 0.07, y1, y1 + 0.01, z - 0.11, z + 0.11)
        G.boite(fer, xc - 0.003, xc + 0.003, y1 + 0.01, y_mur - 0.012, z - 0.044, z + 0.044)
        G.boite(fer, xc - 0.003, xc + 0.047, y1 + 0.01, y_mur - 0.012, z + 0.044, z + 0.05)
        G.boite(fer, xc - 0.003, xc + 0.047, y1 + 0.01, y_mur - 0.012, z - 0.05, z - 0.044)
        G.boite(fer, xc - 0.1, xc + 0.1, y_mur - 0.012, y_mur, z - 0.09, z + 0.09)
        for dx in (-0.07, 0.07):
            for dz in (-0.065, 0.065):
                G.cyl(bo, (xc + dx, y_mur - 0.012, z + dz), (xc + dx, y_mur - 0.015, z + dz), 0.016, 12)   # la rondelle
                G.cyl(bo, (xc + dx, y_mur - 0.015, z + dz), (xc + dx, y_mur - 0.026, z + dz), 0.011, 6)    # l'écrou

def gaine(G, Mt, xa, y1, y_mur, x_boite, z, z_haut):
    """La gaine électrique : du dos du caisson à un boîtier sur la façade, puis le long du mur vers le haut."""
    g = Mt['gaine']; ym = y1 + 0.07
    G.tube(g, [(xa, y1, z), (xa, ym, z), (x_boite, ym, z)], 0.011)
    G.boite(Mt['boitier'], x_boite, x_boite + 0.16, y_mur - 0.09, y_mur, z - 0.08, z + 0.08)
    xm = x_boite + 0.08
    G.cyl(g, (xm, y_mur - 0.035, z + 0.08), (xm, y_mur - 0.035, z_haut), 0.011)
    k = z + 0.4
    while k < z_haut - 0.1:                                                    # les colliers
        G.boite(Mt['fer'], xm - 0.02, xm + 0.02, y_mur - 0.05, y_mur, k - 0.008, k + 0.008); k += 0.6

# ── B : le néon ──
def _repere(cote, O):
    a = Vector((0, -1, 0)) if cote < 0 else Vector((0, 1, 0)); b = Vector((0, 0, 1)); c = a.cross(b)
    return lambda u, v, w: Vector(O) + a * u + b * v + c * w

def _contours(texte, taille):
    """Les contours d'un texte (police arrondie), centrés, en polylignes fermées dans son plan."""
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = texte; cu.font = bpy.data.fonts.load(POLICE, check_existing=True)
    cu.size = taille; cu.align_x = 'CENTER'
    o = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(o)
    dg = bpy.context.evaluated_depsgraph_get(); oe = o.evaluated_get(dg)
    tc = oe.to_curve(dg); polys = []
    for sp in tc.splines:
        pts = []; bp = sp.bezier_points
        for i in range(len(bp)):
            p0, p1 = bp[i], bp[(i + 1) % len(bp)]
            for k in range(8):
                t = k / 8; mt = 1 - t
                q = p0.co * mt ** 3 + p0.handle_right * 3 * mt * mt * t + p1.handle_left * 3 * mt * t * t + p1.co * t ** 3
                if not pts or (q.xy - pts[-1]).length > 0.003: pts.append(q.xy.copy())
        if len(pts) > 2: polys.append(pts)
    me = bpy.data.meshes.new_from_object(oe)                                  # le remplissage, pour les lettres peintes
    oe.to_curve_clear(); bpy.data.objects.remove(o); bpy.data.curves.remove(cu)
    xs = [p.x for q in polys for p in q]; ys = [p.y for q in polys for p in q]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    polys = [[p - Vector((cx, cy)) for p in q] for q in polys]
    for v in me.vertices: v.co.x -= cx; v.co.y -= cy
    return polys, me

def _dedans(p, polys):
    n = 0
    for q in polys:
        for a, b in zip(q, q[1:] + q[:1]):
            if (a.y > p.y) != (b.y > p.y) and p.x < a.x + (p.y - a.y) * (b.x - a.x) / (b.y - a.y): n += 1
    return n % 2 == 1

def _decale(q, polys, d):
    """Rentre le contour de d vers l'intérieur de la lettre (le néon suit le bord, un peu en dedans)."""
    out = []; n = len(q)
    nrm = []
    for i in range(n):
        t = (q[(i + 1) % n] - q[i - 1]); t.normalize(); nrm.append(Vector((-t.y, t.x)))
    i0 = max(range(n), key=lambda i: (q[(i + 1) % n] - q[i - 1]).length)
    s = 1 if _dedans(q[i0] + nrm[i0] * 0.004, polys) else -1
    return [q[i] + nrm[i] * d * s for i in range(n)]

def _boucle(q):
    return min(range(len(q)), key=lambda i: q[i].y)

def lettrage(G, Mt, coll, parent, nom, texte, taille, cote, O, couleur, w_tube=0.045, r=0.006, peint=True):
    """Un mot : lettres peintes sur la tôle, contour en néon devant, supports en verre, électrodes au point bas de chaque boucle."""
    P = _repere(cote, O); polys, me = _contours(texte, taille)
    if peint:
        bm = bmesh.new(); bm.from_mesh(me)
        for v in bm.verts: v.co = P(v.co.x, v.co.y, 0.001)
        bm.normal_update()
        for f in bm.faces:
            if f.normal.dot(P(0, 0, 1) - P(0, 0, 0)) < 0: f.normal_flip()
        t = bpy.data.meshes.new('tmp'); bm.to_mesh(t); bm.free(); G._b(Mt['peinture']).from_mesh(t); bpy.data.meshes.remove(t)
    bpy.data.meshes.remove(me)
    cu = bpy.data.curves.new(nom, 'CURVE'); cu.dimensions = '3D'; cu.fill_mode = 'FULL'
    cu.bevel_depth = r; cu.bevel_resolution = 3
    re = min(0.011, taille * 0.04)                                              # le rayon des électrodes
    for q in polys:
        q2 = _decale(q, polys, taille * 0.026)
        sp = cu.splines.new('POLY'); sp.points.add(len(q2) - 1); sp.use_cyclic_u = True
        for p, v in zip(sp.points, q2): p.co = (*P(v.x, v.y, w_tube), 1)
        i = _boucle(q2); j = i                                                   # les deux électrodes, au point bas
        while (q2[j % len(q2)] - q2[i]).length < 2.5 * re and j < i + len(q2) - 1: j += 1
        for k in (i, j % len(q2)):
            G.cyl(Mt['electrode'], P(q2[k].x, q2[k].y, 0.0), P(q2[k].x, q2[k].y, w_tube - 0.004), re, 12)
        reste = 0.09                                                             # les supports en verre, tous les 18 cm
        for a, b in zip(q2, q2[1:] + q2[:1]):
            reste -= (b - a).length
            if reste <= 0:
                G.cyl(Mt['verre'], P(b.x, b.y, 0.0), P(b.x, b.y, w_tube - r), 0.0045, 8); reste = 0.18
    cu.materials.append(couleur)
    o = bpy.data.objects.new(nom, cu); coll.objects.link(o); o.parent = parent
    return o

def neon(G, Mt, X, y0, y1, z0, z1, y_mur, coll, parent):
    fer = Mt['fer']; xc = X + 0.051                                              # la tôle au milieu, les néons de part et d'autre
    G.boite(Mt['tole'], xc - 0.0015, xc + 0.0015, y0 + 0.04, y1 - 0.04, z0 + 0.04, z1 - 0.04)
    G.boite(fer, xc - 0.02, xc + 0.02, y0, y0 + 0.04, z0, z1); G.boite(fer, xc - 0.02, xc + 0.02, y1 - 0.04, y1, z0, z1)
    G.boite(fer, xc - 0.02, xc + 0.02, y0 + 0.04, y1 - 0.04, z0, z0 + 0.04); G.boite(fer, xc - 0.02, xc + 0.02, y0 + 0.04, y1 - 0.04, z1 - 0.04, z1)
    yc = (y0 + y1) / 2
    for cote in (-1, 1):
        s = 'g' if cote < 0 else 'd'; xs = xc + cote * 0.0015
        zl = z1 - 0.38                                                           # en haut, le rond ambre et « Nami »
        P = _repere(cote, (xs, yc, zl))
        cu = bpy.data.curves.new(f'enseigne_B_rond_{s}', 'CURVE'); cu.dimensions = '3D'; cu.fill_mode = 'FULL'; cu.bevel_depth = 0.006; cu.bevel_resolution = 3
        sp = cu.splines.new('POLY'); sp.points.add(63); sp.use_cyclic_u = True
        for k, p in enumerate(sp.points):
            a = 2 * math.pi * k / 64; p.co = (*P(0.27 * math.cos(a), 0.27 * math.sin(a), 0.045), 1)
            if k % 8 == 4: G.cyl(Mt['verre'], P(0.27 * math.cos(a), 0.27 * math.sin(a), 0.0), P(0.27 * math.cos(a), 0.27 * math.sin(a), 0.039), 0.0045, 8)
        for a in (-math.pi / 2 - 0.05, -math.pi / 2 + 0.05):
            G.cyl(Mt['electrode'], P(0.27 * math.cos(a), 0.27 * math.sin(a), 0.0), P(0.27 * math.cos(a), 0.27 * math.sin(a), 0.041), 0.011, 12)
        cu.materials.append(Mt['neon_a']); o = bpy.data.objects.new(cu.name, cu); coll.objects.link(o); o.parent = parent
        lettrage(G, Mt, coll, parent, f'enseigne_B_nami_{s}', 'Nami', 0.19, cote, (xs, yc, zl), Mt['neon_a'], r=0.005)
        for k, l in enumerate('RAMEN'):                                          # les grandes lettres, empilées
            lettrage(G, Mt, coll, parent, f'enseigne_B_{l}{k}_{s}', l, 0.62, cote, (xs, yc, zl - 0.57 - k * 0.56), Mt['neon_r'])
    # les bras (tubes carrés) du cadre à la façade, et deux tirants du haut du cadre vers le mur
    for z in (z0 + 0.25, z1 - 0.25):
        G.boite(fer, xc - 0.025, xc + 0.025, y1, y_mur - 0.012, z - 0.025, z + 0.025)
        G.boite(fer, xc - 0.1, xc + 0.1, y_mur - 0.012, y_mur, z - 0.09, z + 0.09)
        for dx in (-0.07, 0.07):
            for dz in (-0.065, 0.065):
                G.cyl(Mt['boulon'], (xc + dx, y_mur - 0.012, z + dz), (xc + dx, y_mur - 0.023, z + dz), 0.011, 6)
    for k, y in enumerate((y0 + 0.08, yc)):
        a = Vector((xc, y, z1 + 0.012)); b = Vector((xc, y_mur - 0.012, z1 + 1.0))
        G.boite(fer, xc - 0.0135, xc - 0.0075, y - 0.03, y + 0.03, z1, z1 + 0.05)          # la chape, sur le cadre
        G.boite(fer, xc + 0.0075, xc + 0.0135, y - 0.03, y + 0.03, z1, z1 + 0.05)
        d = (b - a).normalized(); a2 = a + d * 0.03
        G.cyl(fer, a2, a + (b - a) * 0.42, 0.007, 10); G.cyl(fer, a + (b - a) * 0.58, b, 0.007, 10)
        G.cyl(fer, a + (b - a) * 0.42, a + (b - a) * 0.58, 0.014, 10)                       # le ridoir
        G.cyl(Mt['boulon'], (xc - 0.016, y, z1 + 0.03), (xc + 0.016, y, z1 + 0.03), 0.006, 8)  # l'axe de la chape
        G.boite(fer, xc - 0.06, xc + 0.06, y_mur - 0.012, y_mur, z1 + 0.92, z1 + 1.08)       # la platine murale
    # le transformateur du néon, sur la façade, et son câble jusqu'au cadre
    xt = X + 0.25
    G.boite(Mt['transfo'], xt, xt + 0.3, y_mur - 0.11, y_mur, z1 - 0.62, z1 - 0.3)
    G.tube(Mt['electrode'], [(xt, y_mur - 0.055, z1 - 0.4), (xc + 0.02, y1 - 0.02, z1 - 0.4)], 0.006)

def enseigne(var, coll, X=6.62, y0=11.0, y1=11.85, y_mur=12.0, z0=3.20, eclat=1.0):
    Mt = mats(var); G = G2()
    racine = bpy.data.objects.new(f'enseigne_{var}', None); coll.objects.link(racine)
    if var in ('A', 'C'):
        T = 0.28; z1 = z0 + (3.0 if var == 'A' else 4.1); xc = X + T / 2
        caisson(G, Mt, var, X, T, y0, y1, z0, z1, coll, racine, eclat=eclat)
        n = 3 if var == 'A' else 4
        fixations(G, Mt, xc, y1, y_mur, [z0 + 0.25 + i * (z1 - z0 - 0.5) / (n - 1) for i in range(n)])
        gaine(G, Mt, X + T - 0.06, y1, y_mur, X + T + 0.22, z0 + 0.55, z1 + 0.6)
    else:
        z1 = z0 + 3.5
        neon(G, Mt, X, y0, y1, z0, z1, y_mur, coll, racine)
    G.objets(coll, f'enseigne_{var}', racine)
    return racine
