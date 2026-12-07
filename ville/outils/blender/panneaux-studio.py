# La ville, le kit : les panneaux de la station au studio, tous les panneaux d'un style contre un mur.
# usage : Blender -b --factory-startup -P panneaux-studio.py -- out=<dossier> [variantes=A,B,C] [vues=ensemble,trois-quarts,detail,tableau]
#         [res=1600] [samples=96]
import bpy, bmesh, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import panneaux as pn

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/panneaux'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'ensemble,trois-quarts,detail,tableau').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
pn.RACINE[0] = None
pn.boite('sol', -8, 8, -8, 3, -0.2, 0.0, pn.materiau('sol', (0.05, 0.051, 0.055), rough=0.7), studio)
pn.boite('mur', -8, 8, 0.16, 0.4, 0.0, 6.0, pn.materiau('mur', (0.11, 0.11, 0.115), rough=0.85), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-3.5, -4.0, 3.8), 300, (1.0, 0.95, 0.9), (0, 0, 1.3), 3.0)
lumiere('remplissage', (4.0, -3.5, 2.0), 120, (0.9, 0.95, 1.0), (0, 0, 1.3), 3.0)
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

VUESPEC = {   # caméra, cible, focale
    'ensemble': ((0.8, -6.6, 1.35), (0.8, 0.0, 1.35), 32),
    'trois-quarts': ((-3.9, -2.4, 0.9), (-1.35, 0.0, 0.85), 38),
    'detail': ((1.5, -1.05, 2.15), (0.3, 0.0, 2.2), 38),
    'tableau': ((2.0, -1.9, 1.2), (3.4, 0.0, 1.05), 40),
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
coll = bpy.data.collections.new('panneaux'); sc.collection.children.link(coll)
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    pn.planche(var, coll)
    for v in VUES:
        pos, cible, f = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = RES, round(RES * 0.625)
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
