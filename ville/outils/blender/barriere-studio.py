# La ville, le kit : la barrière au studio (une barrière de 4 m à ses mesures réelles, sur le trottoir, son bout cintré à droite).
# usage : Blender -b --factory-startup -P barriere-studio.py -- out=<dossier> [variantes=A,B,C] [vues=trois-quarts,face,detail,bout,pied]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import barriere as ba, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/barriere'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'trois-quarts,face,detail,bout,pied').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
# la barrière de x = 0 à 4 m, en y = 0, sur le trottoir en z = 0 ; un mur sombre loin derrière
cl.boite('sol', -9, 12, -9, 6, -0.2, 0.0, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
cl.boite('fond', -25.0, 25.0, 3.0, 3.2, 0.0, 16.0, cl.materiau('mur_fond', (0.05, 0.05, 0.052), rough=0.9), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (0.5, -3.2, 3.0), 400, (1.0, 0.95, 0.9), (2.5, 0.0, 0.5), 3.0)
lumiere('remplissage', (6.0, -2.0, 1.2), 120, (0.9, 0.95, 1.0), (3.0, 0, 0.5), 3.0)
lumiere('dessus', (2.0, 1.5, 3.5), 150, (0.95, 0.97, 1.0), (2.0, 0, 0.5), 3.0)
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
    'trois-quarts': ((5.6, -3.0, 1.45), (2.6, 0.0, 0.55), 26),
    'face': ((2.0, -4.8, 0.8), (2.0, 0.0, 0.55), 30),
    'detail': ((3.15, -1.15, 0.95), (3.45, 0.0, 0.62), 30),     # la travée du bout : les barreaux, la plaque de B, les pattes de C
    'bout': ((4.75, -1.15, 1.25), (3.9, 0.0, 0.72), 30),        # le bout cintré
    'pied': ((3.4, -0.95, 0.42), (3.95, 0.0, 0.1), 28),         # les scellements dans le trottoir
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'barriere_{var}'); sc.collection.children.link(coll)
    ba.barriere(var, coll, x0=0.0, x1=4.0, y=0.0, z_sol=0.0, nom='studio', bout='x1')
    for v in VUES:
        spec = VUESPEC[v]; pos, cible, f = spec[var] if isinstance(spec, dict) else spec
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = (RES, round(RES * 0.42)) if v == 'face' else (RES, round(RES * 0.625))
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
