# La ville, le kit : les boîtiers, les gaines et les câbles du mur de gauche au studio (à leur place de la scène : la façade en y = 12).
# usage : Blender -b --factory-startup -P compteurs-studio.py -- out=<dossier> [variantes=A,B,C] [vues=ensemble,haut,bas]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compteurs as cp, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/compteurs'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'ensemble,haut,bas').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
cl.boite('route', -14, 14, -10, 6.97, -0.2, 0.0, cl.materiau('st_route', (0.035, 0.036, 0.038), rough=0.85, sale=((0.05, 0.05, 0.05), 0.4)), studio)
cl.boite('bordure', -14, 14, 6.97, 7.15, -0.2, 0.15, cl.materiau('st_bordure', (0.2, 0.2, 0.2), rough=0.8, sale=((0.08, 0.075, 0.07), 0.5)), studio)
cl.boite('trottoir', -14, 14, 7.15, 12, -0.2, 0.15, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
MUR = cl.boite('mur', -14, 14, 12, 14.5, 0.0, 7.0, cl.materiau('st_mur', (0.16, 0.16, 0.165), rough=0.85, sale=((0.1, 0.095, 0.09), 0.4)), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-2.6, 8.4, 4.6), 240, (1.0, 0.95, 0.9), (-4.4, 11.9, 3.2), 4.0)
lumiere('remplissage', (-7.0, 8.5, 2.5), 80, (0.9, 0.95, 1.0), (-4.4, 11.9, 3.0), 4.0)
lumiere('haut', (-4.4, 10.2, 6.5), 60, (0.95, 0.97, 1.0), (-4.4, 11.9, 4.0), 3.0)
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
    'ensemble': ((-4.35, 7.9, 3.35), (-4.35, 12.0, 3.45), 26, True),     # tout, des crochets au pied du flexible
    'haut': ((-3.55, 10.55, 3.75), (-4.1, 12.0, 3.65), 34, False),       # le coffret du haut, les tubes, la boucle, les câbles qui pendent
    'bas': ((-3.95, 10.45, 2.0), (-4.45, 12.0, 2.05), 30, False),        # le coffret du bas, la boîte de la gaine, les petites boîtes
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'compteurs_{var}'); sc.collection.children.link(coll)
    cp.compteurs(var, coll)
    for v in VUES:
        pos, cible, f, portrait = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = (round(RES * 0.72), RES) if portrait else (RES, round(RES * 0.625))
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
