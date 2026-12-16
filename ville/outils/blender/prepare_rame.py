# La ville, le kit : prépare la voiture de la rame du quai (scène 5, élément 7) à partir de la station de Sketchfab
# « Abandoned Metro Station - Backrooms Subway » (PropShop™, CC BY ; ville/modeles/sketchfab/22-station-metro-abandonnee, hors du
# dépôt). On n'en garde que la voiture de tête (« Metro car 01 », 18,6 m, quatre portes par face, une cabine plate), et on la
# rend à notre quai :
#   le miroir   sa face côté quai a deux portes ouvertes sur quatre, l'autre face les a toutes fermées : on garde la moitié
#               fermée et on la recopie en miroir (la caisse est symétrique ; les vitres des portes suivent) ;
#   la travée   on retire la troisième porte et sa travée (4,57 m, d'un milieu de fenêtre à l'autre) : la voiture fait 14,0 m,
#               trois portes par face, et deux voitures tiennent dans les 33,4 m du quai ;
#   le dessous  ses bogies sont trop petits, à un écartement qui n'est pas le nôtre : tout ce qui pend sous la caisse part ;
#               quai_rame.py le refait (bogies, coffres, chasse-pierres, attelages) à nos rails ;
#   les classes son atlas est un éclairage « horreur » cuit, presque noir : on ne le garde pas. Chaque face reçoit une classe
#               (un emplacement de matériau) d'après sa place et sa normale : caisse, porte, toit, avant, vitre_avant, phare,
#               girouette, arriere, dessous, sol, plafond, siege, mur, noir (les essuie-glaces). quai_rame.py y met les matériaux de chaque livrée.
# Le repère de la voiture : x en travers (0 au milieu), y le long (0 au nez de la cabine, 14,02 à l'about), z au-dessus du quai
# (le plancher à +0,04 m).
# Écrit ville/modeles/sketchfab/22-station-metro-abandonnee/voiture.glb (hors du dépôt) et le bilan des classes.
# usage : Blender -b --factory-startup -P prepare_rame.py
import bpy, bmesh, os, collections
from mathutils import Vector, Matrix

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'modeles', 'sketchfab', '22-station-metro-abandonnee'))
SOURCE = os.path.join(D, 'source', 'Backrooms_Subway_Sketchfab.glb'); SORTIE = os.path.join(D, 'voiture.glb')
CX, Y_NEZ = -1.575, -4.89                     # le milieu de la caisse en x, le nez de la cabine en y (repère de la station)
COUPE = (4.40, 8.97)                          # les milieux des fenêtres de part et d'autre de la troisième porte
PORTES = (-2.40, 2.16, 11.20)                 # les milieux des portes gardées (repère de la station)
CLASSES = ('caisse', 'porte', 'toit', 'avant', 'vitre_avant', 'phare', 'girouette', 'arriere', 'dessous', 'sol', 'plafond',
           'siege', 'mur', 'vitre', 'noir')

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SOURCE); bpy.context.view_layer.update()

def monde(o):
    """Le maillage d'un objet dans le repère du monde (sans parent ni transformation)."""
    me = o.data.copy(); me.transform(o.matrix_world); return me

car = bpy.data.objects['Metro car 01']
vitres = [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith(('Train_Door_Window', 'Train_Tinted_Glazing'))
          and -5.0 < (o.matrix_world @ Vector(o.bound_box[0])).y < 13.7]

# ── le repère de la voiture : x − CX, y − Y_NEZ ──
REPERE = Matrix.Translation((-CX, -Y_NEZ, 0.0))
def charger(objs):
    bm = bmesh.new()
    for o in objs:
        me = monde(o); me.transform(REPERE); bm.from_mesh(me); bpy.data.meshes.remove(me)
    return bm
corps = charger([car]); verre = charger(vitres)
coupe = [c - Y_NEZ for c in COUPE]; portes = [p - Y_NEZ for p in PORTES]

def miroir(bm):
    """Garde la moitié x < 0 (la face aux portes fermées) et la recopie en miroir."""
    geo = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geo, plane_co=(0, 0, 0), plane_no=(1, 0, 0), clear_outer=True, dist=1e-5)
    autre = bmesh.ops.duplicate(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:])
    vs = [g for g in autre['geom'] if isinstance(g, bmesh.types.BMVert)]
    fs = [g for g in autre['geom'] if isinstance(g, bmesh.types.BMFace)]
    for v in vs: v.co.x = -v.co.x
    bmesh.ops.reverse_faces(bm, faces=fs)
    bmesh.ops.remove_doubles(bm, verts=[v for v in bm.verts if abs(v.co.x) < 1e-4], dist=2e-4)

def travee(bm, y0, y1):
    """Retire ce qui est entre y0 et y1, et recolle la suite."""
    geo = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geo, plane_co=(0, y0, 0), plane_no=(0, 1, 0), dist=1e-5)
    geo = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=geo, plane_co=(0, y1, 0), plane_no=(0, 1, 0), dist=1e-5)
    bm.faces.ensure_lookup_table()
    dedans = [f for f in bm.faces if y0 + 1e-4 < f.calc_center_median().y < y1 - 1e-4]
    bmesh.ops.delete(bm, geom=dedans, context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    for v in bm.verts:
        if v.co.y > y1 - 1e-4: v.co.y -= (y1 - y0)
    bmesh.ops.remove_doubles(bm, verts=[v for v in bm.verts if abs(v.co.y - y0) < 1e-4], dist=2e-4)

miroir(corps); miroir(verre)
travee(corps, *coupe); travee(verre, *coupe)
L = coupe[1] - coupe[0]
portes = [p if p < coupe[0] else p - L for p in portes]

# ── le dessous : tout ce qui pend sous la caisse ──
sous = [f for f in corps.faces if f.calc_center_median().z < -0.085]
bmesh.ops.delete(corps, geom=sous, context='FACES')
bmesh.ops.delete(corps, geom=[v for v in corps.verts if not v.link_faces], context='VERTS')

ys = [v.co.y for v in corps.verts]; Y_ABOUT = max(ys)
print('voiture : de', round(min(ys), 3), 'à', round(Y_ABOUT, 3), '; portes à', [round(p, 2) for p in portes])

# ── les classes : par les sommets de chaque face (la face avant et le bas des flancs sont de grands triangles) ──
def dans(vs, x0, x1, z0, z1, ax=True):
    return all(x0 <= (abs(v.x) if ax else v.x) <= x1 and z0 <= v.z <= z1 for v in vs)
FEN = (0.0, 1.14, 1.32, 2.30)                                    # les deux vitres de la cabine (|x|, z)
def classe(f):
    c = f.calc_center_median(); n = f.normal; vs = [v.co for v in f.verts]; ax = abs(c.x)
    if c.y < 0.45 and n.y < -0.5:                                 # le nez, tourné vers l'avant
        if dans(vs, *FEN): return 'vitre_avant' if f.calc_area() > 0.004 else 'noir'
        if dans(vs, 0.74, 1.22, 0.36, 0.64) and c.y < 0.30: return 'phare'
        if dans(vs, 0.0, 0.64, 2.28, 2.54) and c.y < 0.30: return 'girouette'
        return 'avant'
    if c.y < 0.36 and ax < 1.42 and c.z > -0.03: return 'avant'          # les retours du nez
    if c.y > Y_ABOUT - 0.42 and n.y > 0.5: return 'arriere'
    if c.z > 2.50 and n.z > 0.3: return 'toit'
    if ax > 1.40 and (abs(n.x) > 0.5 or c.z > -0.03):                    # la peau, ses cadres, ses portes
        for p in portes:
            if all(abs(v.y - p) <= 0.71 and v.z <= 2.10 for v in vs): return 'porte'
        return 'caisse'
    if c.z < -0.03: return 'dessous'
    if n.z > 0.8 and c.z < 0.12: return 'sol'
    if n.z < -0.6 and c.z > 1.95: return 'plafond'
    if 0.70 < ax < 1.33 and 0.22 < c.z < 0.98 and not any(abs(c.y - p) < 0.75 for p in portes): return 'siege'
    return 'mur'

compte = collections.Counter()
for f in corps.faces:
    k = classe(f); f.material_index = CLASSES.index(k); compte[k] += 1
for f in verre.faces: f.material_index = CLASSES.index('vitre')
print('classes', dict(compte), '; vitres', len(verre.faces))

def objet(nom, bm):
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])        # l'atlas cuit ne sert plus
    for k in CLASSES:
        m = bpy.data.materials.get(k) or bpy.data.materials.new(k); me.materials.append(m)
    o = bpy.data.objects.new(nom, me); bpy.context.scene.collection.objects.link(o); return o

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for m in list(bpy.data.materials):
    if m.name not in CLASSES: bpy.data.materials.remove(m)
for im in list(bpy.data.images): bpy.data.images.remove(im)
objet('voiture', corps); objet('voiture_vitres', verre)
bpy.ops.export_scene.gltf(filepath=SORTIE, export_format='GLB', export_materials='EXPORT', export_texcoords=False,
                          export_normals=True, export_apply=False, export_yup=True)
print('écrit', SORTIE, os.path.getsize(SORTIE) // 1024, 'Ko')
