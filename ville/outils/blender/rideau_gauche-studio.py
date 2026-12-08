# La ville, le kit : le rideau de fer de gauche au studio (à sa place de la scène : la façade en y = 12, le trottoir, la route).
# usage : Blender -b --factory-startup -P rideau_gauche-studio.py -- out=<dossier> [variantes=A,B,C] [vues=face,biais,detail]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rideau_gauche as rg, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/rideau_gauche'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'face,biais,detail').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
cl.boite('route', -14, 14, -10, 6.97, -0.2, 0.0, cl.materiau('st_route', (0.035, 0.036, 0.038), rough=0.85, sale=((0.05, 0.05, 0.05), 0.4)), studio)
cl.boite('bordure', -14, 14, 6.97, 7.15, -0.2, 0.15, cl.materiau('st_bordure', (0.2, 0.2, 0.2), rough=0.8, sale=((0.08, 0.075, 0.07), 0.5)), studio)
cl.boite('trottoir', -14, 14, 7.15, 12, -0.2, 0.15, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
MUR = cl.boite('mur', -14, 14, 12, 14.5, 0.0, 6.0, cl.materiau('st_mur', (0.16, 0.16, 0.165), rough=0.85, sale=((0.1, 0.095, 0.09), 0.4)), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-4.5, 7.0, 3.6), 500, (1.0, 0.95, 0.9), (-7.6, 11.9, 1.4), 4.0)
lumiere('remplissage', (-10.5, 8.0, 2.0), 160, (0.9, 0.95, 1.0), (-7.6, 11.9, 1.4), 4.0)
lumiere('haut', (-7.6, 10.0, 4.5), 120, (0.95, 0.97, 1.0), (-7.6, 11.9, 1.6), 3.0)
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
    'face': ((-7.65, 6.4, 1.55), (-7.65, 12.0, 1.5), 30),
    'biais': ((-4.3, 8.4, 1.45), (-7.3, 11.9, 1.5), 28),
    'detail': ((-5.55, 10.1, 2.05), (-6.45, 11.9, 2.2), 32),     # le bout droit : la coulisse, le bout du coffre, les traces rouges
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'rideau_gauche_{var}'); sc.collection.children.link(coll)
    rg.rideau_gauche(var, coll)
    if var == 'C': cl.trou(MUR, rg.ouverture(coll))
    else:
        for m in [m for m in MUR.modifiers if m.type == 'BOOLEAN']: MUR.modifiers.remove(m)
    for v in VUES:
        spec = VUESPEC[v]; pos, cible, f = spec[var] if isinstance(spec, dict) else spec
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = (round(RES * 0.72), RES) if v == 'portrait' else (RES, round(RES * 0.625))
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
