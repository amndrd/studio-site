# La ville, le kit : l'auvent au studio (un pan de façade, un tronçon d'auvent de 3,6 m, deux petits panneaux sur le bandeau).
# usage : Blender -b --factory-startup -P auvent-studio.py -- out=<dossier> [variantes=A,B,C] [vues=trois-quarts,face,dessus,detail]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auvent as av, climatiseurs as cl, panneaux as pn

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/auvent'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'trois-quarts,face,dessus,detail').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
cl.boite('sol', -9, 9, -9, 3, -0.2, 0.0, cl.materiau('sol', (0.05, 0.051, 0.055), rough=0.75), studio)
cl.boite('mur', -7.0, 7.0, 0.5, 0.7, 0.0, 8.0, cl.materiau('mur_enduit', (0.40, 0.39, 0.37), rough=0.88, sale=((0.3, 0.29, 0.27), 0.5), coulures=0.4), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-3.6, -4.2, 5.6), 320, (1.0, 0.95, 0.9), (0, 0, 3.1), 3.5)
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

# l'auvent : x −1,8..1,8, la face en y = −0,5, le mur en y = 0,5 ; bandeau de 2,81 à 3,13 m
VUESPEC = {   # caméra, cible, focale
    'trois-quarts': ((-2.5, -3.1, 1.9), (0.0, -0.2, 3.15), 30),
    'face': ((0.0, -7.5, 3.15), (0.0, 0.0, 3.15), 42),
    'dessus': ((-2.3, -2.9, 5.1), (0.1, 0.0, 3.25), 30),
    'detail': ((-0.45, -1.7, 3.65), (-1.05, -0.3, 3.4), 40),
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
coll = bpy.data.collections.new('auvent'); sc.collection.children.link(coll)
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    av.auvent(var, coll, x0=-1.8, x1=1.8, y_face=-0.5, y_mur=0.5, tirants_x=(-1.1, 1.1))
    m = pn.mats('A'); pn.RACINE[0] = None                  # deux petits panneaux (style retenu) vissés sur le bandeau
    for face, a, b in (('dir_g', -1.5, -1.02), ('dir_1', -0.8, 0.19)):
        n = pn.caisson('A', face, a, b, -0.58, 2.80, 2.98, coll, m, ep=0.07, c=0.02)
        for k, x in enumerate((a + 0.08, b - 0.08)):
            pn.boite(f'{n}_patte_{k}', x - 0.02, x + 0.02, -0.51, -0.5, 2.87, 2.91, m['fer'], coll, 0.002)
    for v in VUES:
        pos, cible, f = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = RES, round(RES * 0.625)
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
