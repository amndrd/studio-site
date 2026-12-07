# La ville, le kit : les climatiseurs au studio (un pan de mur, l'unité sur ses consoles), pour choisir une variante.
# usage : Blender -b --factory-startup -P climatiseurs-studio.py -- out=<dossier> [variantes=A,B,C] [vues=trois-quarts,face,detail,dessous]
#         [res=1600] [samples=96]
import bpy, bmesh, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/climatiseurs'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'trois-quarts,face,detail,dessous').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)

# le sol du studio, et un pan de mur enduit (le mur est en y = 0,40)
bm = bmesh.new(); rr, cy = 1.8, 3.2
prof = [(-8.0, 0.0)] + [(cy + rr * math.sin(math.pi / 2 * i / 16), rr - rr * math.cos(math.pi / 2 * i / 16)) for i in range(17)] + [(cy + rr, 8.0)]
rows = [[bm.verts.new((x, y, z)) for (y, z) in prof] for x in (-10.0, 10.0)]
for j in range(len(prof) - 1): bm.faces.new((rows[0][j], rows[1][j], rows[1][j + 1], rows[0][j + 1]))
me = bpy.data.meshes.new('cyclo'); bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth = True
cyclo = bpy.data.objects.new('cyclo', me); studio.objects.link(cyclo)
me.materials.append(cl.materiau('cyclo', (0.055, 0.056, 0.06), rough=0.75))
cl.RACINE[0] = None
cl.boite('mur', -3.5, 3.5, 0.40, 0.60, 0.0, 6.0, cl.materiau('mur_enduit', (0.40, 0.39, 0.37), rough=0.88, sale=((0.3, 0.29, 0.27), 0.5), coulures=0.4), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-3.0, -3.2, 3.6), 230, (1.0, 0.95, 0.9), (0.2, 0.1, 1.4), 2.6)
lumiere('remplissage', (3.6, -3.0, 1.6), 70, (0.9, 0.95, 1.0), (0.2, 0.1, 1.4), 3.0)
lumiere('rasante', (2.4, -0.3, 3.0), 90, (0.95, 0.97, 1.0), (0.2, 0.2, 1.4), 1.0)
w = sc.world or bpy.data.worlds.new('monde'); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
bg.inputs['Color'].default_value = (0.02, 0.021, 0.023, 1); bg.inputs['Strength'].default_value = 1.0

sc.render.engine = 'CYCLES'
try:
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'METAL'; pr.get_devices()
    for d in pr.devices: d.use = True
    sc.cycles.device = 'GPU'
except Exception as e: print('GPU indisponible', e)
sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
sc.render.image_settings.file_format = 'PNG'

# l'unité : centre en x = 0,2, le bas du caisson à 1,15 m ; elle occupe x −0,15..0,55, z 1,15..1,70
VUESPEC = {   # caméra, cible, focale
    'trois-quarts': ((-1.25, -2.1, 1.05), (0.24, 0.05, 1.42), 46),
    'face': ((0.22, -3.2, 1.4), (0.22, 0.2, 1.38), 46),
    'detail': ((0.95, -0.85, 1.75), (0.38, 0.1, 1.4), 42),
    'dessous': ((-0.45, -1.5, 0.35), (0.22, 0.2, 1.3), 30),
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
coll = bpy.data.collections.new('climatiseurs'); sc.collection.children.link(coll)
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    cl.unite(var, (0.2, 0.40, 1.15), coll, goulotte=1.3, angle_pales=0.3)
    for v in VUES:
        pos, cible, f = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = RES, round(RES * 0.625)
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
