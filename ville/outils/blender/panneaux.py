# La ville, le kit : les panneaux de la station (des caissons lumineux), en trois styles (A sombre, B clair, C Hong Kong).
# Retenu le 07/12 : A, en anglais (le défaut de la scène) ; B et C restent dans le kit.
# Les faces sont des images dessinées par ville/outils/panneaux_faces.py (ville/textures/panneaux/<style>/<face>.png).
# Un caisson : un boîtier en tôle, un cadre en aluminium autour de la face, la face éclairée par l'arrière.
# Dans la scène (metro-entree.py panneaux=A|B|C), chaque panneau prend la place et la taille que montre la référence :
#   nom       le nom de la station, 1,92 × 0,71 m, devant le garde-corps de l'auvent, entre deux échelles en acier ;
#   sortie    le bandeau de sortie, 3,99 × 0,54 m, suspendu au plafond de l'entrée ;
#   dir_*     les petits panneaux de direction, 0,20 m de haut, suspendus sous le bord de l'auvent ;
#   numero    le numéro de sortie et ses destinations, 1,96 × 0,78 m, suspendu au-dessus de l'escalier ;
#   tableau   le plan de la station, 1,30 × 0,95 m, sur le mur de droite de l'entrée ;
#   secours   la sortie de secours, 0,56 × 0,22 m, sur la façade (la même dans les trois styles).
import bpy, bmesh, math, os
from mathutils import Vector, Matrix

TEXTURES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'panneaux'))
M = {}
def _bsdf(m): return next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')

def materiau(nom, couleur, rough=0.5, metal=0.0):
    if nom in M: return M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; b = _bsdf(m)
    b.inputs['Base Color'].default_value = (*couleur, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    M[nom] = m; return m

def mat_face(var, face, eclat):
    """La face : l'image en couleur de base, et la même image en émission (le caisson est éclairé de l'intérieur)."""
    nom = f'pn_{var}_{face}'
    if nom in M: return M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree; b = _bsdf(m)
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES, var, f'{face}.png'))
    im.interpolation = 'Cubic'
    hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 1.3   # AgX désature les couleurs vives
    nt.links.new(im.outputs['Color'], hs.inputs['Color'])
    nt.links.new(hs.outputs['Color'], b.inputs['Base Color']); nt.links.new(hs.outputs['Color'], b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value = eclat; b.inputs['Roughness'].default_value = 0.22
    try: b.inputs['Coat Weight'].default_value = 0.3       # la plaque d'acrylique devant l'image
    except KeyError: pass
    M[nom] = m; return m

STYLES = {   # le cadre, le boîtier, les fixations
    'A': dict(eclat=1.0, cadre=((0.70, 0.67, 0.60), 0.4, 0.6), boitier=((0.09, 0.08, 0.07), 0.5, 0.2), fer=((0.20, 0.19, 0.18), 0.55, 0.6)),
    'B': dict(eclat=0.4, cadre=((0.80, 0.81, 0.82), 0.28, 1.0), boitier=((0.55, 0.56, 0.57), 0.4, 0.8), fer=((0.55, 0.56, 0.57), 0.4, 0.9)),
    'C': dict(eclat=0.9, cadre=((0.16, 0.17, 0.18), 0.35, 0.5), boitier=((0.12, 0.13, 0.14), 0.5, 0.3), fer=((0.16, 0.17, 0.18), 0.45, 0.6)),
}
def mats(var):
    s = STYLES[var]
    return {k: materiau(f'pn_{var}_{k}', *s[k]) for k in s if k != 'eclat'}

RACINE = [None]
def _objet(nom, bm, mat, coll, biseau=0.0):
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nom, me); coll.objects.link(o); me.materials.append(mat)
    if RACINE[0]: o.parent = RACINE[0]
    if biseau:
        for p in me.polygons: p.use_smooth = True
        b = o.modifiers.new('biseau', 'BEVEL'); b.width = biseau; b.segments = 2
        b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35); b.harden_normals = True
    return o

def boite(nom, x0, x1, y0, y1, z0, z1, mat, coll, biseau=0.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.transform(bm, matrix=Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1)), verts=bm.verts)
    return _objet(nom, bm, mat, coll, biseau)

def cylindre(nom, a, b, r, mat, coll, n=16):
    a, b = Vector(a), Vector(b); d = b - a
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r, depth=d.length)
    rot = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation((a + b) / 2) @ rot, verts=bm.verts)
    o = _objet(nom, bm, mat, coll)
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o

def face_plane(nom, x0, x1, y, z0, z1, mat, coll):
    """Un plan tourné vers −y, avec ses UV (l'image entière)."""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap')
    v = [bm.verts.new(p) for p in ((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1))]
    f = bm.faces.new(v)
    for l, t in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = t
    bm.normal_update()
    if f.normal.y > 0: f.normal_flip()
    return _objet(nom, bm, mat, coll)

def caisson(var, face, x0, x1, y, z0, z1, coll, m, ep=0.10, c=0.03, eclat=2.5):
    """Un caisson lumineux dont la face va de x0 à x1, de z0 à z1, en y (tournée vers −y)."""
    n = f'panneau_{var}_{face}'
    face_plane(f'{n}_face', x0, x1, y, z0, z1, mat_face(var, face, eclat * STYLES[var]['eclat']), coll)
    boite(f'{n}_boitier', x0 - c + 0.004, x1 + c - 0.004, y + 0.004, y + ep, z0 - c + 0.004, z1 + c - 0.004, m['boitier'], coll, 0.004)
    # le cadre : quatre profilés, un peu en avant de la face
    for k, (a0, a1, b0, b1) in enumerate(((x0 - c, x1 + c, z0 - c, z0), (x0 - c, x1 + c, z1, z1 + c), (x0 - c, x0, z0, z1), (x1, x1 + c, z0, z1))):
        boite(f'{n}_cadre_{k}', a0, a1, y - 0.012, y + 0.02, b0, b1, m['cadre'], coll, 0.004)
    return n

def tiges(n, xs, y, z_bas, z_haut, m, coll, r=0.008):
    for k, x in enumerate(xs):
        cylindre(f'{n}_tige_{k}', (x, y, z_bas), (x, y, z_haut), r, m['fer'], coll, 10)
        boite(f'{n}_platine_{k}', x - 0.04, x + 0.04, y - 0.04, y + 0.04, z_haut - 0.008, z_haut, m['fer'], coll, 0.002)

def echelle(n, x0, x1, y, z0, z1, m, coll, pas=0.28):
    """Une échelle en acier (deux montants, des barreaux), comme celles qui portent le panneau dans la référence."""
    for k, x in enumerate((x0, x1)):
        boite(f'{n}_montant_{k}', x - 0.02, x + 0.02, y - 0.02, y + 0.02, z0, z1, m['fer'], coll, 0.003)
    z = z0 + pas * 0.6; k = 0
    while z < z1 - 0.05:
        cylindre(f'{n}_barreau_{k}', (x0, y, z), (x1, y, z), 0.011, m['fer'], coll, 10); z += pas; k += 1

# ── l'ensemble, à sa place dans la scène ──
def station(var, coll, FACADE=12.0, AUVENT_HAUT=3.13, AUVENT_BAS=3.03, PLAFOND=3.0, MUR_DROIT=3.29, eclat=1.2, y_bandeau=None):
    m = mats(var)
    racine = bpy.data.objects.new(f'panneaux_{var}', None); coll.objects.link(racine); RACINE[0] = racine
    # le nom de la station, devant le garde-corps (comme dans la référence) : entre deux échelles boulonnées à la rive de l'auvent
    # et tenues en haut par deux bras jusqu'à la façade. Plus près de la caméra que la référence ne le laissait croire :
    # sa taille est réduite d'autant (projection depuis l'œil de la caméra), il garde sa place dans l'image.
    x0, x1, z0, z1, yf = -0.66, 1.26, 3.21, 3.92, FACADE - 1.16
    n = caisson(var, 'nom', x0, x1, yf, z0, z1, coll, m, ep=0.12, c=0.04, eclat=eclat)
    ye = yf + 0.06
    for k, (a, b) in enumerate(((x0 - 0.26, x0 - 0.06), (x1 + 0.06, x1 + 0.26))):
        echelle(f'{n}_echelle_{k}', a, b, ye, AUVENT_BAS, z1 + 0.16, m, coll)
        xi = b if k == 0 else a; xe = x0 - 0.04 if k == 0 else x1 + 0.04
        for z in (z0 + 0.1, z1 - 0.1):                       # les pattes qui tiennent le caisson à l'échelle
            boite(f'{n}_patte_{k}_{z:.2f}', min(xi, xe), max(xi, xe), yf + 0.03, yf + 0.09, z - 0.025, z + 0.025, m['fer'], coll, 0.002)
        for j, x in enumerate((a, b)):                       # les équerres boulonnées à la rive de l'auvent
            boite(f'{n}_equerre_{k}_{j}', x - 0.03, x + 0.03, ye + 0.02, FACADE - 1.0, AUVENT_BAS + 0.015, AUVENT_HAUT - 0.015, m['fer'], coll, 0.002)
        boite(f'{n}_bras_{k}', a, b, ye + 0.02, FACADE, z1 + 0.10, z1 + 0.14, m['fer'], coll, 0.002)
    boite(f'{n}_traverse', x0 - 0.26, x1 + 0.26, yf + 0.04, yf + 0.08, z1 + 0.16, z1 + 0.2, m['fer'], coll, 0.003)
    # le bandeau de sortie, sous le plafond de l'entrée
    x0, x1, z0, z1, yb = -1.64, 2.36, 2.36, 2.86, FACADE + 0.25
    n = caisson(var, 'sortie', x0, x1, yb, z0, z1, coll, m, ep=0.12, c=0.035, eclat=eclat)
    tiges(n, (x0 + 0.3, (x0 + x1) / 2, x1 - 0.3), yb + 0.06, z1 + 0.03, PLAFOND, m, coll)
    # les petits panneaux de direction, sous le bord de l'auvent
    # (sous un auvent mince, ils pendent à des tiges ; sur un auvent à bandeau de rive, ils sont vissés dessus, comme dans la référence)
    yd = FACADE - 1.0 - 0.03 if y_bandeau is None else y_bandeau - 0.08
    for face, a, b in (('dir_g', -2.45, -1.97), ('dir_1', -1.72, -0.73), ('droite_1', 1.36, 1.66), ('droite_2', 1.72, 2.90)):
        n = caisson(var, face, a, b, yd, 2.80, 2.98, coll, m, ep=0.07, c=0.02, eclat=eclat)
        if y_bandeau is None:
            tiges(n, (a + 0.08, b - 0.08), yd + 0.035, 3.0, AUVENT_BAS, m, coll, r=0.006)
        else:
            for k, x in enumerate((a + 0.08, b - 0.08)):
                boite(f'{n}_patte_{k}', x - 0.02, x + 0.02, yd + 0.07, y_bandeau, 2.87, 2.91, m['fer'], coll, 0.002)
    # le numéro de sortie et ses destinations, au-dessus de l'escalier
    x0, x1, z0, z1, yn = 1.07, 3.03, 1.92, 2.70, 16.0
    n = caisson(var, 'numero', x0, x1, yn, z0, z1, coll, m, ep=0.1, c=0.03, eclat=eclat)
    tiges(n, (x0 + 0.25, x1 - 0.25), yn + 0.05, z1 + 0.03, PLAFOND - 0.05, m, coll)      # le plafond en pente est à 2,95 m ici
    # le tableau du mur de droite (le plan de la station et ses sorties), tourné vers l'intérieur de l'entrée, devant les portiques
    mur_d(var, coll, m, MUR_DROIT, 13.0, eclat)
    # la sortie de secours, verte, sur la façade à droite de l'auvent (assez loin pour dépasser du bord de l'auvent, vue de la caméra)
    caisson(var, 'secours', 3.64, 4.20, FACADE - 0.09, 3.14, 3.36, coll, m, ep=0.085, c=0.02, eclat=eclat)
    RACINE[0] = None
    return racine

def mur_d(var, coll, m, x_mur, y_centre, eclat, z0=1.20):
    """Le tableau, posé sur un mur en x = x_mur, tourné vers −x : un pivot tourné de −90°, et le caisson dessiné dans le repère du pivot."""
    parent = RACINE[0]
    pivot = bpy.data.objects.new(f'panneaux_{var}_tableau_pivot', None); coll.objects.link(pivot)
    pivot.parent = parent; pivot.location = (x_mur, y_centre, 0); pivot.rotation_euler = (0, 0, -math.pi / 2)
    RACINE[0] = pivot
    caisson(var, 'tableau', -0.65, 0.65, -0.07, z0, z0 + 0.95, coll, m, ep=0.065, c=0.03, eclat=eclat)
    RACINE[0] = parent

# ── la planche du studio : tous les panneaux d'un style contre un mur (en y = 0,16), le nom sur ses échelles ──
def planche(var, coll, eclat=1.2):
    m = mats(var)
    racine = bpy.data.objects.new(f'panneaux_{var}', None); coll.objects.link(racine); RACINE[0] = racine
    x0, x1, z0, z1 = -2.4, -0.3, 0.42, 1.2
    n = caisson(var, 'nom', x0, x1, 0.0, z0, z1, coll, m, ep=0.12, c=0.04, eclat=eclat)
    for k, (a, b) in enumerate(((x0 - 0.26, x0 - 0.06), (x1 + 0.06, x1 + 0.26))):
        echelle(f'{n}_echelle_{k}', a, b, 0.06, 0.0, z1 + 0.16, m, coll)
        xi = b if k == 0 else a; xe = x0 - 0.04 if k == 0 else x1 + 0.04
        for z in (z0 + 0.1, z1 - 0.1):
            boite(f'{n}_patte_{k}_{z:.2f}', min(xi, xe), max(xi, xe), 0.03, 0.09, z - 0.025, z + 0.025, m['fer'], coll, 0.002)
        boite(f'{n}_attache_{k}', a, b, 0.04, 0.16, z1 + 0.10, z1 + 0.14, m['fer'], coll, 0.002)
    boite(f'{n}_traverse', x0 - 0.26, x1 + 0.26, 0.04, 0.08, z1 + 0.16, z1 + 0.2, m['fer'], coll, 0.003)
    caisson(var, 'numero', 0.45, 2.41, 0.02, 0.42, 1.2, coll, m, ep=0.1, c=0.03, eclat=eclat)
    caisson(var, 'sortie', -2.0, 1.99, 0.02, 1.62, 2.16, coll, m, ep=0.12, c=0.035, eclat=eclat)
    x = -2.0
    for face, w in (('dir_g', 0.48), ('dir_1', 0.98), ('droite_1', 0.30), ('droite_2', 1.18)):
        caisson(var, face, x, x + w, 0.06, 2.42, 2.60, coll, m, ep=0.07, c=0.02, eclat=eclat); x += w + 0.12
    caisson(var, 'tableau', 2.75, 4.05, 0.075, 0.42, 1.37, coll, m, ep=0.065, c=0.03, eclat=eclat)
    caisson(var, 'secours', 2.75, 3.31, 0.075, 1.62, 1.84, coll, m, ep=0.085, c=0.02, eclat=eclat)
    RACINE[0] = None
    return racine
