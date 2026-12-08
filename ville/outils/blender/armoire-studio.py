# La ville, le kit : l'armoire brune au studio (l'armoire à ses mesures réelles, le mur de l'immeuble derrière, le trottoir).
# usage : Blender -b --factory-startup -P armoire-studio.py -- out=<dossier> [variantes=A,B,C] [vues=trois-quarts,face,detail,haut,flanc]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armoire as ar, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/armoire'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'trois-quarts,face,detail,haut,flanc').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
# les mesures de la scène, ramenées au studio : l'armoire de x = 0 à 0,46, sa face en y = 0, le mur en y = 0,36, le trottoir en z = 0
X1, YM = 0.46, 0.36
enduit = cl.materiau('st_enduit', (0.15, 0.145, 0.14), rough=0.88, sale=((0.11, 0.105, 0.1), 0.5), coulures=0.4)
cl.boite('sol', -9, 9, -9, 3, -0.2, 0.0, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
cl.boite('mur', -3.0, 3.5, YM, YM + 0.3, 0.0, 4.0, enduit, studio)
cl.boite('fond', -25.0, 25.0, 2.0, 2.2, 0.0, 16.0, cl.materiau('mur_fond', (0.03, 0.03, 0.032), rough=0.9), studio)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-2.2, -2.6, 2.6), 180, (1.0, 0.95, 0.9), (0.23, 0.0, 1.0), 2.5)
lumiere('remplissage', (2.4, -2.2, 1.2), 60, (0.9, 0.95, 1.0), (0.23, 0, 1.0), 2.5)
lumiere('dessous', (0.2, -1.4, 0.2), 18, (0.95, 0.97, 1.0), (0.23, 0, 1.4), 1.5)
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

VUESPEC = {   # caméra, cible, focale ; par variante quand le détail change de place
    'trois-quarts': ((-1.25, -2.1, 1.35), (0.25, 0.1, 0.95), 30),
    'face': ((0.23, -2.6, 1.0), (0.23, 0.0, 0.97), 38),            # en portrait
    'detail': {'A': ((0.05, -0.62, 1.05), (0.25, 0.0, 0.85), 30), 'B': ((0.05, -0.7, 1.25), (0.26, 0.12, 1.2), 30),
               'C': ((0.0, -0.7, 1.2), (0.23, 0.1, 1.35), 30)},
    'haut': ((0.12, -0.75, 1.0), (0.23, 0.02, 1.62), 26),          # en levant les yeux : la visière, la niche ou la vitre
    'flanc': ((-1.05, -0.45, 0.95), (0.0, 0.17, 0.8), 30),         # le flanc que voit la rue : l'autocollant, les ouïes, le socle
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'armoire_{var}'); sc.collection.children.link(coll)
    ar.armoire(var, coll, x0=0.0, x1=X1, y_face=0.0, y_mur=YM, z_sol=0.0)
    for v in VUES:
        spec = VUESPEC[v]; pos, cible, f = spec[var] if isinstance(spec, dict) else spec
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = (round(RES * 0.6), RES) if v == 'face' else (RES, round(RES * 0.625))
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
