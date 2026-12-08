# La ville, le kit : le distributeur au studio (à ses mesures réelles, contre un mur ; la face vers −y).
# usage : Blender -b --factory-startup -P distributeur-studio.py -- out=<dossier> [variantes=A,B,C] [vues=entier,detail,bas]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import distributeur as di, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/distributeur'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'entier,detail,bas').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
cl.boite('sol', -14, 14, -16, 0.0, -0.2, 0.0, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
cl.boite('mur', -14.0, 14.0, 0.0, 0.2, 0.0, 6.0, cl.materiau('st_mur', (0.16, 0.16, 0.165), rough=0.85, sale=((0.1, 0.095, 0.09), 0.4)), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-2.2, -3.4, 3.2), 320, (1.0, 0.95, 0.9), (0.0, -0.4, 1.1), 3.0)
lumiere('remplissage', (3.2, -2.4, 1.8), 120, (0.9, 0.95, 1.0), (0.0, -0.4, 1.0), 3.0)
lumiere('haut', (0.6, -1.6, 4.0), 90, (0.95, 0.97, 1.0), (0.0, -0.3, 1.2), 2.0)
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

VUESPEC = {   # caméra, cible, focale ; par variante quand le détail change. La caméra de la référence voit le flanc droit (+x).
    'entier': {'A': ((1.75, -3.6, 1.45), (0.0, -0.2, 1.12), 42), 'B': ((1.85, -3.7, 1.35), (0.1, -0.35, 0.95), 42),
               'C': ((1.75, -3.7, 1.4), (-0.05, -0.3, 1.0), 42)},
    'detail': {'A': ((0.55, -1.3, 1.42), (-0.03, -0.24, 1.2), 30), 'B': ((0.5, -1.65, 1.35), (0.0, -0.62, 1.2), 30),
               'C': ((0.45, -1.55, 1.35), (-0.05, -0.54, 1.12), 30)},
    'bas': {'A': ((0.35, -1.2, 0.85), (0.0, -0.29, 0.52), 30), 'B': ((0.9, -1.6, 0.9), (0.22, -0.62, 0.5), 28),
            'C': ((-0.45, -1.5, 0.8), (-0.2, -0.54, 0.62), 28)},
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'distributeur_{var}'); sc.collection.children.link(coll)
    di.distributeur(var, coll, x0=-0.415, x1=0.415, y_mur=0.0, z_sol=0.0)
    for v in VUES:
        spec = VUESPEC[v]; pos, cible, f = spec[var] if isinstance(spec, dict) else spec
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = (round(RES * 0.72), RES) if v == 'entier' else (RES, round(RES * 0.625))
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
