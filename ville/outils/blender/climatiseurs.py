# La ville, le kit : les unités extérieures de climatiseur (les « clims » des façades), en trois variantes.
#   A  Japon : un caisson ivoire compact, le ventilateur derrière une grille en spirale, un capot de vannes à droite,
#      les tuyaux dans une goulotte crème qui monte le long du mur (comme dans la référence 02).
#   B  Taïwan, Hong Kong : un caisson plus blanc, une grille à mailles carrées, une étiquette rouge,
#      les tuyaux scotchés qui pendent ; des consoles rouillées, des coulures.
#   C  L'ancienne : un caisson beige-gris, des lames horizontales devant le ventilateur, des rainures sur le côté droit.
# Retenu le 07/12 : A pour les quatre unités au-dessus de l'auvent, B pour les deux de l'immeuble de droite ; C reste dans le kit.
# Repère d'une unité : x vers la droite (vue de face), y vers le mur (la face avant est en y = 0), z vers le haut
# (le bas du caisson est en z = 0). Les marques sont inventées.
# Mesures (une petite unité de 2,2 à 2,8 kW) : 0,70 × 0,55 m, 0,27 m de profondeur ; à 10 cm du mur, sur deux consoles.
# usage : import climatiseurs ; climatiseurs.unite('A', (x, y_mur, z), coll, console=True, goulotte=1.2)
import bpy, bmesh, math
from mathutils import Vector, Matrix

M = {}
def _bsdf(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')

def materiau(nom, couleur, rough=0.5, metal=0.0, emit=0.0, sale=None, coulures=0.0, rouille=None):
    """sale : (couleur, quantité) d'une crasse en taches ; coulures : des traînées verticales sous les arêtes ;
    rouille : (couleur, quantité), des plaques de rouille (moins métalliques, plus rugueuses)."""
    if nom in M: return M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree; b = _bsdf(m)
    b.inputs['Base Color'].default_value = (*couleur, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if emit:
        b.inputs['Emission Color'].default_value = (*couleur, 1); b.inputs['Emission Strength'].default_value = emit
    if sale or coulures or rouille:
        tc = nt.nodes.new('ShaderNodeTexCoord'); sortie = None
        def bruit(echelle, etire, detail=5):
            mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = etire
            nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = echelle; nz.inputs['Detail'].default_value = detail
            nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
            return nz
        def rampe(src, a, b_):
            mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = a; mr.inputs['From Max'].default_value = b_
            nt.links.new(src, mr.inputs['Value']); return mr.outputs['Result']
        def melange(fac, c1, c2):
            mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
            nt.links.new(fac, mx.inputs['Factor'])
            for i, c in ((6, c1), (7, c2)):
                if isinstance(c, tuple): mx.inputs[i].default_value = (*c, 1)
                else: nt.links.new(c, mx.inputs[i])
            return mx.outputs[2]
        def fois(a, k):
            mt = nt.nodes.new('ShaderNodeMath'); mt.operation = 'MULTIPLY'; nt.links.new(a, mt.inputs[0]); mt.inputs[1].default_value = k
            return mt.outputs[0]
        coul = couleur
        if sale:
            f = fois(rampe(bruit(6, (1, 1, 1)).outputs['Fac'], 0.45, 0.75), sale[1])
            coul = melange(f, coul, sale[0])
        if coulures:                                   # des traînées : un bruit très étiré en z
            f = fois(rampe(bruit(3.5, (1, 1, 0.08), 2).outputs['Fac'], 0.56, 0.7), coulures * 0.45)
            coul = melange(f, coul, (0.22, 0.2, 0.16))
        if rouille:
            f = rampe(bruit(9, (1, 1, 1), 8).outputs['Fac'], 0.62 - rouille[1] * 0.2, 0.7 - rouille[1] * 0.2)
            coul = melange(f, coul, rouille[0])
            mr = nt.nodes.new('ShaderNodeMapRange'); nt.links.new(f, mr.inputs['Value'])
            mr.inputs['To Min'].default_value = metal; mr.inputs['To Max'].default_value = 0.0; nt.links.new(mr.outputs['Result'], b.inputs['Metallic'])
            mr2 = nt.nodes.new('ShaderNodeMapRange'); nt.links.new(f, mr2.inputs['Value'])
            mr2.inputs['To Min'].default_value = rough; mr2.inputs['To Max'].default_value = 0.85; nt.links.new(mr2.outputs['Result'], b.inputs['Roughness'])
        if not isinstance(coul, tuple): nt.links.new(coul, b.inputs['Base Color'])
    M[nom] = m; return m

def ailettes(nom, couleur):
    """La batterie (le radiateur) : des ailettes d'aluminium serrées, par des bandes de rugosité et de teinte."""
    if nom in M: return M[nom]
    m = materiau(nom + '_base', couleur, rough=0.4, metal=0.85); m.name = nom; M[nom] = m
    nt = m.node_tree; b = _bsdf(m)
    tc = nt.nodes.new('ShaderNodeTexCoord'); w = nt.nodes.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = 'X'
    w.inputs['Scale'].default_value = 180; w.inputs['Distortion'].default_value = 0.0
    nt.links.new(tc.outputs['Object'], w.inputs['Vector'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = 0.25; mr.inputs['To Max'].default_value = 0.7
    nt.links.new(w.outputs['Fac'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], b.inputs['Roughness'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(w.outputs['Fac'], mx.inputs['Factor'])
    mx.inputs[6].default_value = (*[c * 0.35 for c in couleur], 1); mx.inputs[7].default_value = (*couleur, 1)
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    return m

def mats(var):
    commun = dict(
        noir=materiau('cl_plastique_noir', (0.025, 0.025, 0.027), rough=0.55),
        pale=materiau('cl_pale', (0.05, 0.052, 0.055), rough=0.45),
        caoutchouc=materiau('cl_caoutchouc', (0.02, 0.02, 0.02), rough=0.8),
        cuivre=materiau('cl_cuivre', (0.75, 0.42, 0.28), rough=0.35, metal=1.0),
        cable=materiau('cl_cable', (0.06, 0.06, 0.065), rough=0.6),
        boulon=materiau('cl_boulon', (0.6, 0.6, 0.6), rough=0.35, metal=1.0),
    )
    if var == 'A':
        return dict(commun,
            caisson=materiau('cl_A_caisson', (0.74, 0.71, 0.63), rough=0.42, sale=((0.42, 0.38, 0.31), 0.35), coulures=0.35),
            grille=materiau('cl_A_grille', (0.70, 0.68, 0.61), rough=0.4),
            batterie=ailettes('cl_A_batterie', (0.55, 0.56, 0.56)),
            isolant=materiau('cl_A_isolant', (0.78, 0.77, 0.72), rough=0.6, sale=((0.5, 0.47, 0.4), 0.3)),
            goulotte=materiau('cl_A_goulotte', (0.80, 0.77, 0.68), rough=0.5, sale=((0.45, 0.41, 0.33), 0.35), coulures=0.3),
            console=materiau('cl_A_console', (0.55, 0.56, 0.57), rough=0.45, metal=1.0, sale=((0.3, 0.3, 0.3), 0.4)),
            marque=materiau('cl_A_marque', (0.03, 0.12, 0.35), rough=0.4),
            plaque=materiau('cl_A_plaque', (0.82, 0.82, 0.8), rough=0.35, metal=0.6))
    if var == 'B':
        return dict(commun,
            caisson=materiau('cl_B_caisson', (0.80, 0.80, 0.77), rough=0.45, sale=((0.36, 0.34, 0.3), 0.55), coulures=0.7),
            grille=materiau('cl_B_grille', (0.78, 0.78, 0.75), rough=0.45, sale=((0.35, 0.33, 0.3), 0.4)),
            batterie=ailettes('cl_B_batterie', (0.5, 0.5, 0.48)),
            isolant=materiau('cl_B_isolant', (0.55, 0.56, 0.57), rough=0.55, sale=((0.25, 0.24, 0.22), 0.5)),
            goulotte=materiau('cl_B_scotch', (0.7, 0.7, 0.68), rough=0.35, sale=((0.3, 0.28, 0.25), 0.5)),
            console=materiau('cl_B_console', (0.45, 0.45, 0.46), rough=0.5, metal=1.0, rouille=((0.33, 0.13, 0.05), 0.9)),
            marque=materiau('cl_B_etiquette', (0.75, 0.04, 0.03), rough=0.35),
            plaque=materiau('cl_B_blanc', (0.9, 0.9, 0.88), rough=0.35))
    return dict(commun,
        caisson=materiau('cl_C_caisson', (0.62, 0.60, 0.54), rough=0.5, sale=((0.33, 0.3, 0.25), 0.5), coulures=0.5),
        grille=materiau('cl_C_lames', (0.57, 0.55, 0.5), rough=0.5, sale=((0.3, 0.28, 0.24), 0.4)),
        batterie=ailettes('cl_C_batterie', (0.45, 0.45, 0.43)),
        isolant=materiau('cl_C_isolant', (0.2, 0.2, 0.21), rough=0.7),
        goulotte=materiau('cl_C_goulotte', (0.62, 0.6, 0.54), rough=0.5),
        console=materiau('cl_C_console', (0.12, 0.13, 0.14), rough=0.5, metal=0.3, rouille=((0.3, 0.12, 0.05), 0.5)),
        marque=materiau('cl_C_marque', (0.25, 0.24, 0.22), rough=0.4),
        plaque=materiau('cl_C_plaque', (0.7, 0.7, 0.68), rough=0.35, metal=0.6))

# ── la géométrie (tout est posé dans le repère de l'unité, puis parenté à sa racine) ──
RACINE = [None]
def _objet(nom, bm, mat, coll, biseau=0.0, seg=2):
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nom, me); coll.objects.link(o)
    for m in (mat if isinstance(mat, (list, tuple)) else [mat]): me.materials.append(m)
    if RACINE[0]: o.parent = RACINE[0]
    if biseau:
        for p in me.polygons: p.use_smooth = True
        b = o.modifiers.new('biseau', 'BEVEL'); b.width = biseau; b.segments = seg
        b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35); b.harden_normals = True
    return o

def boite(nom, x0, x1, y0, y1, z0, z1, mat, coll, biseau=0.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.transform(bm, matrix=Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1)), verts=bm.verts)
    return _objet(nom, bm, mat, coll, biseau)

def plaque(nom, pts, origine, u, v, ep, mat, coll, biseau=0.0):
    o_, u, v = Vector(origine), Vector(u).normalized(), Vector(v).normalized(); n = u.cross(v).normalized()
    bm = bmesh.new()
    v0 = [bm.verts.new(o_ + a * u + b * v - n * ep / 2) for a, b in pts]
    v1 = [bm.verts.new(o_ + a * u + b * v + n * ep / 2) for a, b in pts]
    k = len(pts); bm.faces.new(v0); bm.faces.new(v1[::-1])
    for i in range(k): bm.faces.new((v0[i], v0[(i + 1) % k], v1[(i + 1) % k], v1[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _objet(nom, bm, mat, coll, biseau)

def cylindre(nom, centre, axe, r, long, mat, coll, n=32, biseau=0.0):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r, depth=long)
    rot = Vector((0, 0, 1)).rotation_difference(Vector(axe).normalized()).to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(centre)) @ rot, verts=bm.verts)
    o = _objet(nom, bm, mat, coll, biseau)
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o

def tube(nom, pts, r, mat, coll, lisse=True, res=3):
    """Un fil ou un tuyau rond le long de points (une courbe NURBS lissée, ou une polyligne)."""
    cu = bpy.data.curves.new(nom, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = res
    cu.use_fill_caps = True
    sp = cu.splines.new('NURBS' if lisse else 'POLY'); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    if lisse: sp.use_endpoint_u = True; sp.order_u = min(3, len(pts))
    o = bpy.data.objects.new(nom, cu); coll.objects.link(o); cu.materials.append(mat)
    if RACINE[0]: o.parent = RACINE[0]
    return o

def anneau(nom, centre, r, rfil, mat, coll, n=64):
    """Un fil circulaire dans le plan de la face avant (x, z)."""
    cx, cy, cz = centre
    cu = bpy.data.curves.new(nom, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = rfil; cu.bevel_resolution = 2
    sp = cu.splines.new('POLY'); sp.points.add(n - 1); sp.use_cyclic_u = True
    for k, p in enumerate(sp.points):
        a = 2 * math.pi * k / n; p.co = (cx + r * math.cos(a), cy, cz + r * math.sin(a), 1)
    o = bpy.data.objects.new(nom, cu); coll.objects.link(o); cu.materials.append(mat)
    if RACINE[0]: o.parent = RACINE[0]
    return o

def trou(o, coupe):
    """Creuse o par l'objet coupe (booléen exact) ; les faces du creux prennent la matière de la coupe."""
    b = o.modifiers.new('trou', 'BOOLEAN'); b.object = coupe; b.solver = 'EXACT'
    try: b.material_mode = 'TRANSFER'
    except AttributeError: pass
    coupe.hide_render = True; coupe.hide_viewport = True; coupe.display_type = 'WIRE'
    # le biseau doit passer après le booléen
    for mod in list(o.modifiers):
        if mod.type == 'BEVEL':
            o.modifiers.move(o.modifiers.find(mod.name), len(o.modifiers) - 1)

def texte(nom, corps, pos, taille, mat, coll, rot=(math.pi / 2, 0, 0), align='CENTER'):
    cu = bpy.data.curves.new(nom, 'FONT'); cu.body = corps; cu.size = taille; cu.align_x = align; cu.align_y = 'CENTER'
    cu.extrude = 0.0004
    o = bpy.data.objects.new(nom, cu); coll.objects.link(o); cu.materials.append(mat)
    o.location = pos; o.rotation_euler = rot
    if RACINE[0]: o.parent = RACINE[0]
    return o

# ── les morceaux ──
def ventilateur(nom, cx, cy, cz, r, pales, m, coll, angle=0.0):
    """Le moyeu et ses pales : chaque pale est une surface hélicoïdale (un pas), épaissie de 3 mm."""
    cylindre(f'{nom}_moyeu', (cx, cy - 0.002, cz), (0, 1, 0), 0.042, 0.045, m['pale'], coll, biseau=0.006)
    for i in range(pales):
        bm = bmesh.new(); nr, na = 6, 8; grille = []
        for a in range(nr + 1):
            rr = 0.036 + (r - 0.036) * a / nr
            largeur = math.radians(34 + 30 * a / nr)          # la pale s'élargit vers le bout
            decal = math.radians(14 * (a / nr) ** 1.5)         # et se recourbe
            ligne = []
            for b_ in range(na + 1):
                t = b_ / na - 0.5; phi = angle + 2 * math.pi * i / pales + decal + t * largeur
                pas = math.radians(30 - 16 * a / nr)            # le pas diminue vers le bout
                ligne.append(bm.verts.new((cx + rr * math.cos(phi), cy + t * largeur * rr * math.tan(pas), cz + rr * math.sin(phi))))
            grille.append(ligne)
        for a in range(nr):
            for b_ in range(na): bm.faces.new((grille[a][b_], grille[a][b_ + 1], grille[a + 1][b_ + 1], grille[a + 1][b_]))
        o = _objet(f'{nom}_pale_{i}', bm, m['pale'], coll)
        for p in o.data.polygons: p.use_smooth = True
        s = o.modifiers.new('epaisseur', 'SOLIDIFY'); s.thickness = 0.003; s.offset = 0

def console(nom, x, y_mur, prof, z, m, coll, haut=0.42, appui=None):
    """Une console murale en cornière : un bras horizontal (sous le pied de l'unité), une jambe de force, une platine au mur.
    appui : la hauteur d'un appui sous la console (le dessus d'une poutre) ; la jambe s'y pose sur une semelle, la platine raccourcit."""
    e, c = 0.004, 0.038
    if appui is not None: haut = 0.08
    prof_l = [(0, 0), (c, 0), (c, e), (e, e), (e, c), (0, c)]
    # le bras : une cornière le long de y, du mur jusqu'à 6 cm devant l'unité
    bm = bmesh.new(); y0, y1 = -0.06, y_mur
    v0 = [bm.verts.new((x - c / 2 + a, y0, z - c + b)) for a, b in prof_l]; v1 = [bm.verts.new((x - c / 2 + a, y1, z - c + b)) for a, b in prof_l]
    bm.faces.new(v0[::-1]); bm.faces.new(v1)
    for i in range(6): bm.faces.new((v0[i], v0[(i + 1) % 6], v1[(i + 1) % 6], v1[i]))
    _objet(f'{nom}_bras', bm, m['console'], coll, 0.0015)
    # la platine au mur, et ses deux chevilles
    boite(f'{nom}_platine', x - c / 2, x + c / 2, y_mur - e, y_mur, z - haut - 0.05, z, m['console'], coll, 0.0015)
    for k, zz in enumerate((z - 0.03 - c, z - haut - 0.02)):
        cylindre(f'{nom}_cheville_{k}', (x, y_mur - e - 0.004, zz), (0, 1, 0), 0.008, 0.008, m['boulon'], coll, n=6)
    # la jambe de force : un plat de 4 mm, du bout du bras jusqu'au bas de la platine
    a = Vector((x, y0 + 0.06 + prof * 0.15, z - c + 0.002)); b = Vector((x, y_mur - e - 0.002, z - haut))
    if appui is not None:                                      # la jambe se pose sur l'appui, sur une semelle boulonnée
        boite(f'{nom}_semelle', x - 0.025, x + 0.025, y_mur - 0.09, y_mur - 0.03, appui, appui + 0.006, m['console'], coll, 0.0015)
        b = Vector((x, y_mur - 0.06, appui + 0.006))
    d = (b - a); L = d.length
    plaque(f'{nom}_jambe', [(0, -0.016), (L, -0.016), (L, 0.016), (0, 0.016)], a, d, (1, 0, 0), e, m['console'], coll, 0.001)

def unite(var, pos, coll, console_murale=True, goulotte=1.2, nom=None, angle_pales=0.0, console_appui=None):
    """Une unité extérieure. pos = (x du centre, y du mur, z du bas du caisson). Elle regarde vers −y.
    console_murale : sur deux consoles (sinon posée sur ses pieds) ; console_appui : la hauteur d'une poutre sous les consoles ;
    goulotte : la hauteur que monte la goulotte (A)
    ou le tuyau (B, C) au-dessus de l'unité, 0 = les tuyaux entrent dans le mur."""
    m = mats(var); nom = nom or f'clim_{var}'
    W, H, D = {'A': (0.70, 0.55, 0.27), 'B': (0.72, 0.54, 0.26), 'C': (0.70, 0.56, 0.28)}[var]
    x, y_mur, z = pos
    racine = bpy.data.objects.new(nom, None); coll.objects.link(racine)
    racine.location = (x - W / 2, y_mur - 0.10 - D, z); RACINE[0] = racine
    ym = D + 0.10                                              # le mur, dans le repère de l'unité
    fx, fz, rf = W * 0.39, H * 0.5, 0.205                       # le ventilateur, à gauche
    if var == 'C': rf = 0.2
    # le caisson, creusé à l'avant (la chambre du ventilateur) et sur le flanc gauche (la batterie)
    cais = boite(f'{nom}_caisson', 0, W, 0, D, 0, H, m['caisson'], coll, 0.007)
    c1 = cylindre(f'{nom}_coupe_ventilateur', (fx, 0.035, fz), (0, 1, 0), rf, 0.09, m['noir'], coll, n=72)
    trou(cais, c1)
    c2 = boite(f'{nom}_coupe_flanc', -0.02, 0.012, 0.035, D - 0.035, 0.045, H - 0.045, m['batterie'], coll)
    trou(cais, c2)
    # le dessus déborde un peu (le couvercle), comme sur les vraies unités
    boite(f'{nom}_couvercle', -0.006, W + 0.006, -0.006, D + 0.004, H - 0.004, H + 0.008, m['caisson'], coll, 0.004)
    # le fond de la chambre : la batterie vue de l'avant ; le support du moteur, le moteur, les pales
    cylindre(f'{nom}_batterie_fond', (fx, 0.0795, fz), (0, 1, 0), rf - 0.004, 0.002, m['batterie'], coll, n=64)
    for s in (-1, 1):
        boite(f'{nom}_support_{s}', fx + s * 0.03 - 0.008, fx + s * 0.03 + 0.008, 0.072, 0.0785, fz - rf + 0.01, fz + rf - 0.01, m['noir'], coll, 0.002)
    cylindre(f'{nom}_moteur', (fx, 0.064, fz), (0, 1, 0), 0.055, 0.016, m['noir'], coll, biseau=0.004)
    ventilateur(f'{nom}_ventilateur', fx, 0.035, fz, rf - 0.014, 4 if var == 'A' else 3, m, coll, angle_pales)
    # le flanc gauche : derrière la grille, la batterie ; des barreaux
    for k in range(5):
        boite(f'{nom}_flanc_barreau_{k}', -0.004, 0.003, 0.035 + (D - 0.07) * (k + 0.5) / 5 - 0.003, 0.035 + (D - 0.07) * (k + 0.5) / 5 + 0.003,
              0.045, H - 0.045, m['caisson'], coll)
    for k in range(3):
        boite(f'{nom}_flanc_traverse_{k}', -0.004, 0.003, 0.035, D - 0.035, 0.045 + (H - 0.09) * (k + 1) / 4 - 0.003, 0.045 + (H - 0.09) * (k + 1) / 4 + 0.003,
              m['caisson'], coll)

    # la grille de la face avant
    yg = -0.0035
    if var == 'A':                                              # une spirale : 22 rayons courbes, 3 anneaux, un cadre
        for i in range(22):
            pts = []
            for k in range(13):
                rr = 0.035 + (rf + 0.004 - 0.035) * k / 12; phi = 2 * math.pi * i / 22 + 1.15 * math.log(rr / 0.035) / math.log((rf + 0.004) / 0.035)
                pts.append((fx + rr * math.cos(phi), yg, fz + rr * math.sin(phi)))
            tube(f'{nom}_grille_rayon_{i:02d}', pts, 0.0014, m['grille'], coll, res=1)
        for k, rr in enumerate((0.035, 0.085, 0.145, rf + 0.006)):
            anneau(f'{nom}_grille_anneau_{k}', (fx, yg - 0.001, fz), rr, 0.0022 if k == 3 else 0.0016, m['grille'], coll)
        plaque(f'{nom}_grille_centre', [(0.03 * math.cos(2 * math.pi * k / 32), 0.03 * math.sin(2 * math.pi * k / 32)) for k in range(32)],
               (fx, yg - 0.004, fz), (1, 0, 0), (0, 0, 1), 0.004, m['grille'], coll)
        for k in range(4):                                     # les quatre pattes vissées
            a = math.radians(45 + 90 * k); px_, pz_ = fx + (rf + 0.02) * math.cos(a), fz + (rf + 0.02) * math.sin(a)
            plaque(f'{nom}_grille_patte_{k}', [(-0.014, -0.01), (0.014, -0.01), (0.014, 0.01), (-0.014, 0.01)], (px_, -0.002, pz_), (math.cos(a), 0, math.sin(a)), (-math.sin(a), 0, math.cos(a)), 0.003, m['grille'], coll)
            cylindre(f'{nom}_grille_vis_{k}', (px_, -0.004, pz_), (0, 1, 0), 0.004, 0.003, m['boulon'], coll, n=8)
    elif var == 'B':                                            # des mailles carrées sur presque toute la hauteur
        a = 0.245; x0, x1, z0, z1 = fx - a, fx + a, fz - a, fz + a
        n_ = 25
        for k in range(n_ + 1):
            t = k / n_
            tube(f'{nom}_grille_h_{k:02d}', [(x0, yg - 0.0028, z0 + t * (z1 - z0)), (x1, yg - 0.0028, z0 + t * (z1 - z0))], 0.0012, m['grille'], coll, lisse=False, res=1)
            tube(f'{nom}_grille_v_{k:02d}', [(x0 + t * (x1 - x0), yg, z0), (x0 + t * (x1 - x0), yg, z1)], 0.0012, m['grille'], coll, lisse=False, res=1)
        tube(f'{nom}_grille_cadre', [(x0, yg - 0.0014, z0), (x1, yg - 0.0014, z0), (x1, yg - 0.0014, z1), (x0, yg - 0.0014, z1), (x0, yg - 0.0014, z0)],
             0.0028, m['grille'], coll, lisse=False, res=1)
    else:                                                       # des lames horizontales inclinées, dans un cadre
        x0, x1, z0, z1 = fx - rf - 0.03, fx + rf + 0.03, 0.035, H - 0.035
        for s, (a0, a1, b0, b1) in enumerate(((x0, x1, z0, z0 + 0.012), (x0, x1, z1 - 0.012, z1), (x0, x0 + 0.012, z0, z1), (x1 - 0.012, x1, z0, z1))):
            boite(f'{nom}_cadre_{s}', a0, a1, -0.022, 0.0, b0, b1, m['grille'], coll, 0.002)
        nl = 17; incl = math.radians(38)
        for k in range(nl):
            zz = z0 + 0.012 + (z1 - z0 - 0.024) * (k + 0.5) / nl
            plaque(f'{nom}_lame_{k:02d}', [(-(x1 - x0) / 2 + 0.012, -0.012), ((x1 - x0) / 2 - 0.012, -0.012), ((x1 - x0) / 2 - 0.012, 0.012), (-(x1 - x0) / 2 + 0.012, 0.012)],
                   ((x0 + x1) / 2, -0.011, zz), (1, 0, 0), (0, -math.sin(incl), math.cos(incl)), 0.003, m['grille'], coll)

    # le côté droit de la face avant : la marque (inventée)
    xd = (fx + rf + 0.03 + W) / 2 if var != 'C' else (fx + rf + 0.06 + W) / 2
    if var == 'A':
        plaque(f'{nom}_plaque', [(-0.055, -0.016), (0.055, -0.016), (0.055, 0.016), (-0.055, 0.016)], (xd, -0.0008, H - 0.11), (1, 0, 0), (0, 0, 1), 0.0016, m['plaque'], coll)
        texte(f'{nom}_marque', 'soyogi', (xd, -0.0018, H - 0.11), 0.026, m['marque'], coll)
    elif var == 'B':                                            # l'étiquette rouge verticale, et un autocollant
        plaque(f'{nom}_etiquette', [(-0.04, -0.11), (0.04, -0.11), (0.04, 0.11), (-0.04, 0.11)], (xd, -0.0006, H - 0.17), (1, 0, 0), (0, 0, 1), 0.0012, m['marque'], coll)
        texte(f'{nom}_marque', 'REIKA', (xd, -0.0014, H - 0.17), 0.024, m['plaque'], coll, rot=(math.pi / 2, math.pi / 2, 0))
        plaque(f'{nom}_autocollant', [(-0.025, -0.03), (0.025, -0.03), (0.025, 0.03), (-0.025, 0.03)], (xd, -0.0006, 0.12), (1, 0, 0), (0, 0, 1), 0.001, m['plaque'], coll)
    else:                                                       # trois rainures en relief, et une petite plaque
        for k in range(3):
            boite(f'{nom}_rainure_{k}', xd - 0.045, xd + 0.045, -0.003, 0.0, 0.12 + k * 0.035, 0.132 + k * 0.035, m['caisson'], coll, 0.001)
        plaque(f'{nom}_plaque', [(-0.04, -0.012), (0.04, -0.012), (0.04, 0.012), (-0.04, 0.012)], (xd, -0.0008, H - 0.09), (1, 0, 0), (0, 0, 1), 0.0016, m['plaque'], coll)
        texte(f'{nom}_marque', 'TOHMA', (xd, -0.0018, H - 0.09), 0.016, m['marque'], coll)

    # le côté droit : le capot des vannes, les vannes, les tuyaux isolés et le câble
    boite(f'{nom}_capot', W - 0.004, W + 0.055, 0.05, D - 0.035, 0.035, 0.3, m['caisson'], coll, 0.012)
    cylindre(f'{nom}_capot_vis', (W + 0.056, 0.12, 0.27), (1, 0, 0), 0.005, 0.004, m['boulon'], coll, n=8)
    yt = D - 0.02
    for k, (zt, rt) in enumerate(((0.1, 0.017), (0.175, 0.013))):
        if var == 'A' and goulotte:                             # dans la goulotte crème : les tuyaux en sortent derrière le capot
            tube(f'{nom}_tuyau_{k}', [(W + 0.03, D - 0.04, zt), (W + 0.03, yt + 0.03, zt), (W + 0.09, ym - 0.05, zt + 0.02)], rt, m['isolant'], coll)
        elif var == 'B':                                        # scotchés, ils remontent en boucle le long du mur
            hh = goulotte or 0.0
            pts = [(W + 0.03, D - 0.04, zt), (W + 0.04, D + 0.02, zt - 0.08), (W + 0.10 + k * 0.03, ym - 0.03, 0.05), (W + 0.12 + k * 0.03, ym - 0.03, 0.4)]
            if hh: pts.append((W + 0.12 + k * 0.03, ym - 0.03, H + hh))
            tube(f'{nom}_tuyau_{k}', pts, rt + 0.003, m['goulotte'], coll)
        else:                                                   # dans le mur, directement
            tube(f'{nom}_tuyau_{k}', [(W + 0.03, D - 0.04, zt), (W + 0.035, D + 0.03, zt + 0.01), (W + 0.04, ym + 0.02, zt + 0.02)], rt, m['isolant'], coll)
    if var == 'A' and goulotte:                                 # le câble entre aussi dans la goulotte
        tube(f'{nom}_cable', [(W + 0.025, D - 0.05, 0.26), (W + 0.04, D + 0.01, 0.25), (W + 0.08, ym - 0.04, 0.22)], 0.005, m['cable'], coll)
    else:
        tube(f'{nom}_cable', [(W + 0.025, D - 0.05, 0.26), (W + 0.03, D + 0.01, 0.3), (W + 0.05, ym - 0.012, 0.36), (W + 0.05, ym - 0.012, H + (goulotte or 0.2))],
             0.005, m['cable'], coll)
    tube(f'{nom}_evacuation', [(W * 0.55, D * 0.6, -0.005), (W * 0.58, D * 0.6, -0.08), (W * 0.62, ym - 0.04, -0.25), (W * 0.64, ym - 0.03, -0.6)],
         0.007, m['noir'], coll)

    if var == 'A' and goulotte:                                 # la goulotte : un coude au mur, puis le conduit qui monte
        gx = W + 0.06
        boite(f'{nom}_goulotte_coude', gx, gx + 0.075, ym - 0.065, ym, 0.04, 0.26, m['goulotte'], coll, 0.006)
        boite(f'{nom}_goulotte', gx + 0.004, gx + 0.071, ym - 0.06, ym, 0.26, H + goulotte, m['goulotte'], coll, 0.005)
        for k in range(int((H + goulotte - 0.3) / 0.5)):
            boite(f'{nom}_goulotte_joint_{k}', gx + 0.002, gx + 0.073, ym - 0.062, ym, 0.5 + 0.5 * k, 0.512 + 0.5 * k, m['goulotte'], coll, 0.002)

    # les pieds (deux rails), les patins, puis les consoles ou rien
    for k, xr in enumerate((0.07, W - 0.07)):
        boite(f'{nom}_pied_{k}', xr - 0.02, xr + 0.02, 0.01, D - 0.01, -0.028, 0.0, m['console'], coll, 0.002)
        if console_murale:
            for yy in (0.04, D - 0.04):
                boite(f'{nom}_patin_{k}_{yy:.2f}', xr - 0.018, xr + 0.018, yy - 0.025, yy + 0.025, -0.045, -0.028, m['caoutchouc'], coll, 0.003)
                cylindre(f'{nom}_boulon_{k}_{yy:.2f}', (xr, yy, -0.002), (0, 0, 1), 0.006, 0.008, m['boulon'], coll, n=6)
            console(f'{nom}_console_{k}', xr, ym, D, -0.045, m, coll, appui=None if console_appui is None else console_appui - z)
    RACINE[0] = None
    return racine
