# La ville, le kit : le grand rideau de fer au studio (un pan de façade, le sol, le rideau et son coffre à leurs mesures réelles).
# usage : Blender -b --factory-startup -P rideau-studio.py -- out=<dossier> [variantes=A,B,C] [vues=trois-quarts,face,detail,haut,graffiti]
#         [peintures=A1,A2,A3] (la variante A avec chacune de ces peintures : les images s'appellent alors <peinture>-<vue>.png)
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rideau as ri, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/rideau'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'trois-quarts,face,detail,haut').split(',')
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
lumiere('cle', (-3.6, -4.2, 4.6), 320, (1.0, 0.95, 0.9), (0, -0.3, 1.6), 3.5)
lumiere('remplissage', (4.0, -3.6, 1.2), 110, (0.9, 0.95, 1.0), (0, 0, 1.6), 3.5)
lumiere('dessous', (0.0, -2.4, 0.3), 40, (0.95, 0.97, 1.0), (0, 0, 2.6), 2.0)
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

# le rideau : la façade en y = 0, le sol en z = 0, les lames de x = −1,79 à 1,79 (les mesures de la scène, le seuil compris)
VUESPEC = {   # caméra, cible, focale
    'trois-quarts': ((-2.7, -4.6, 1.5), (0.0, -0.2, 1.45), 28),
    'face': ((0.0, -6.6, 1.5), (0.0, 0.0, 1.5), 35),
    'detail': ((-0.85, -0.85, 0.62), (-1.45, -0.04, 0.2), 32),
    'haut': ((-1.0, -1.35, 2.05), (-1.65, -0.15, 2.72), 30),
    'graffiti': ((-0.62, -2.7, 1.4), (-0.92, 0.0, 1.38), 32),     # la travée de gauche, de près
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
TOURS = [('A', p, p) for p in ARGS['peintures'].split(',')] if 'peintures' in ARGS else [(v, None, v) for v in VARS]
for var, peinture, nom in TOURS:
    coll = bpy.data.collections.new(f'rideau_{nom}'); sc.collection.children.link(coll)
    ri.rideau(var, coll, x0=-1.79, x1=1.79, poteau=(-0.06, 0.06), y_mur=0.0, z_sol=0.0, z_seuil=0.10, z_haut=2.64,
              z_coffre=2.87, z_poutre=3.0, x_poutre=(-2.4, 2.4), peinture=peinture)
    for v in VUES:
        pos, cible, f = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = RES, round(RES * 0.625)
        sc.render.filepath = f'{OUT}/{nom}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
