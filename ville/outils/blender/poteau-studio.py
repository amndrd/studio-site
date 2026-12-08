# La ville, le kit : le poteau au studio (à ses mesures réelles, sur le trottoir ; la rue vers −y, le dos vers +y).
# usage : Blender -b --factory-startup -P poteau-studio.py -- out=<dossier> [variantes=A,B,C] [vues=entier,tete,bas]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import poteau as po, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/poteau'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'entier,tete,bas').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
cl.boite('sol', -14, 14, -16, 14, -0.2, 0.0, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
cl.boite('fond', -30.0, 30.0, 9.0, 9.2, 0.0, 20.0, cl.materiau('mur_fond', (0.05, 0.05, 0.052), rough=0.9), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-3.5, -3.5, 5.0), 1400, (1.0, 0.95, 0.9), (0.0, -0.3, 2.8), 4.0)
lumiere('remplissage', (4.0, -2.5, 2.5), 450, (0.9, 0.95, 1.0), (0.0, 0, 2.0), 4.0)
lumiere('dos', (1.5, 4.0, 3.5), 600, (0.95, 0.97, 1.0), (0.0, 0, 2.0), 4.0)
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

VUESPEC = {   # caméra, cible, focale ; par variante quand la tête change
    'entier': ((-5.6, -3.9, 2.4), (0.0, -0.35, 2.85), 33),
    'tete': {'A': ((-1.55, -2.05, 3.75), (0.0, -0.52, 4.33), 32),
             'B': ((-2.3, -2.35, 3.2), (0.0, -0.42, 3.85), 28),
             'C': ((-1.9, -2.3, 4.1), (0.0, -0.3, 4.95), 28)},
    'bas': ((-0.7, 1.55, 0.95), (0.0, 0.0, 0.85), 24),       # le dos : la trappe, la plaque, le cône de raccord, le scellement
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'poteau_{var}'); sc.collection.children.link(coll)
    po.poteau(var, coll, x=0.0, y=0.0, z_sol=0.0, dos_angle=90)
    for v in VUES:
        spec = VUESPEC[v]; pos, cible, f = spec[var] if isinstance(spec, dict) else spec
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = (round(RES * 0.6), RES) if v == 'entier' else (RES, round(RES * 0.625))
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
