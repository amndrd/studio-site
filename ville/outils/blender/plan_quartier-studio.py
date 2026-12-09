# La ville, le kit : le plan du quartier au studio, à sa place de la scène : le plan compact centré sur le mur de l'entrée
# (x = −2,92), de y = 12,29 à 13,61, entre l'angle de la façade (y = 12) et l'avant des portiques ; le trottoir qui entre sous l'auvent.
# usage : Blender -b --factory-startup -P plan_quartier-studio.py -- out=<dossier> [variantes=A] [vues=face,biais,detail]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plan_quartier as pq, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/plan_quartier'); VARS = ARGS.get('variantes', 'A').split(',')
VUES = ARGS.get('vues', 'face,biais,detail').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
cl.boite('route', -14, 14, -10, 6.97, -0.2, 0.0, cl.materiau('st_route', (0.035, 0.036, 0.038), rough=0.85, sale=((0.05, 0.05, 0.05), 0.4)), studio)
cl.boite('bordure', -14, 14, 6.97, 7.15, -0.2, 0.15, cl.materiau('st_bordure', (0.2, 0.2, 0.2), rough=0.8, sale=((0.08, 0.075, 0.07), 0.5)), studio)
cl.boite('trottoir', -14, 14, 7.15, 12, -0.2, 0.15, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
MAT_MUR = cl.materiau('st_mur', (0.16, 0.16, 0.165), rough=0.85, sale=((0.1, 0.095, 0.09), 0.4))
MUR = cl.boite('mur', -14, -2.92, 12, 18, 0.0, 7.0, MAT_MUR, studio)                     # l'immeuble de gauche, son angle
cl.boite('sol_entree', -2.92, 6, 12, 18, -0.2, 0.15, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
cl.boite('auvent', -2.92, 3.3, 11.0, 18, 3.03, 3.13, MAT_MUR, studio)                     # le dessous de l'auvent et de l'entrée

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (0.2, 10.2, 3.2), 110, (1.0, 0.95, 0.9), (-2.85, 12.95, 1.7), 4.0)
lumiere('remplissage', (-1.0, 15.6, 2.2), 35, (0.9, 0.95, 1.0), (-2.85, 12.95, 1.7), 3.0)
lumiere('haut', (-1.6, 12.35, 2.95), 22, (0.95, 0.97, 1.0), (-2.85, 12.95, 1.6), 2.0)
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

VUESPEC = {   # caméra, cible, focale, portrait
    'face': ((-0.6, 12.95, 1.70), (-2.84, 12.95, 1.70), 24, False),        # de face, depuis l'entrée : le plan entier, l'angle, les portiques
    'biais': ((-0.6, 8.2, 1.55), (-2.85, 13.0, 1.5), 26, False),          # depuis le trottoir, comme la scène
    'detail': ((-1.85, 13.0, 1.82), (-2.84, 12.80, 1.74), 30, False),     # de près : la carte, vous êtes ici, le cadre
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'plan_quartier_{var}'); sc.collection.children.link(coll)
    pq.plan_quartier(var, coll)
    for v in VUES:
        pos, cible, f, portrait = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = (round(RES * 0.72), RES) if portrait else (RES, round(RES * 0.625))
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
