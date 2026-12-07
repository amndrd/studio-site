# La ville, le kit : l'enseigne verticale au studio (un pan de façade, l'enseigne à sa hauteur réelle, le bas à 3,20 m).
# usage : Blender -b --factory-startup -P enseigne-studio.py -- out=<dossier> [variantes=A,B,C] [vues=trois-quarts,face,bout,detail]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import enseigne as en, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/enseigne'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'trois-quarts,face,bout,detail').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
cl.boite('sol', -9, 9, -9, 3, -0.2, 0.0, cl.materiau('sol', (0.05, 0.051, 0.055), rough=0.75), studio)
cl.boite('mur', -25.0, 25.0, 0.0, 0.2, 0.0, 16.0, cl.materiau('mur_enduit', (0.40, 0.39, 0.37), rough=0.88, sale=((0.3, 0.29, 0.27), 0.5), coulures=0.4), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-3.6, -4.2, 5.6), 320, (1.0, 0.95, 0.9), (0, -0.5, 4.8), 3.5)
lumiere('remplissage', (4.0, -3.6, 1.2), 110, (0.9, 0.95, 1.0), (0, 0, 3.0), 3.5)
lumiere('dessous', (0.0, -2.0, 0.6), 50, (0.95, 0.97, 1.0), (0, 0, 3.0), 2.0)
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

# l'enseigne : la face tournée vers −x en x = −0,14, de y = −1,0 à −0,15, la façade en y = 0
VUESPEC = {   # caméra, cible, focale
    'trois-quarts': ((-2.3, -3.7, 1.9), (0.0, -0.55, 4.9), 24),
    'face': ((-8.0, -0.55, 5.0), (0.0, -0.55, 5.0), 36),
    'bout': ((0.6, -5.2, 2.4), (0.0, -0.6, 4.9), 34),
    'detail': ((-1.25, -1.5, 3.05), (-0.05, -0.4, 3.75), 30),
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'enseigne_{var}'); sc.collection.children.link(coll)
    en.enseigne(var, coll, X=-0.14, y0=-1.0, y1=-0.15, y_mur=0.0, z0=3.2)
    for v in VUES:
        pos, cible, f = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = RES, round(RES * 0.625)
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
