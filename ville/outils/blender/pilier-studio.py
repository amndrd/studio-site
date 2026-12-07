# La ville, le kit : le pilier sombre au studio (le pilier à ses mesures réelles, le début de l'immeuble voisin à droite,
# l'angle de l'entrée à gauche avec son plafond, la sortie de secours verte à sa place).
# usage : Blender -b --factory-startup -P pilier-studio.py -- out=<dossier> [variantes=A,B,C] [vues=trois-quarts,face,detail,haut,bas]
#         [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pilier as pl, climatiseurs as cl, panneaux as pn

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/pilier'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'trois-quarts,face,detail,haut,bas').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
# les mesures de la scène, ramenées au studio : le pilier de x = 0 à 1,23, sa face en y = 0, le trottoir en z = 0
X1, ZH, ZR, ZS = 1.23, 5.2, 2.85, 0.0
enduit = cl.materiau('st_enduit', (0.15, 0.145, 0.14), rough=0.88, sale=((0.11, 0.105, 0.1), 0.5), coulures=0.4)
cl.boite('sol', -9, 9, -9, 3, -0.2, 0.0, cl.materiau('sol', (0.05, 0.051, 0.055), rough=0.75), studio)
cl.boite('mur', -25.0, 25.0, 1.6, 1.8, 0.0, 16.0, cl.materiau('mur_fond', (0.03, 0.03, 0.032), rough=0.9), studio)
cl.boite('st_pilier', 0.0, X1, 0.03, 1.6, 0.0, ZH, cl.materiau('st_gris', (0.12, 0.12, 0.12), rough=0.85), studio)
cl.boite('st_voisin', X1, 2.8, 0.0, 1.6, 0.0, ZH, enduit, studio)
cl.boite('st_dessus_entree', -1.8, 0.0, 0.0, 1.6, ZR, ZH, enduit, studio)
# la sortie de secours (le kit des panneaux, style A retenu), à sa place sur le pilier : 3,64–4,20 m, 3,14–3,36 m dans la scène
pn.RACINE[0] = None
pn.caisson('A', 'secours', 3.64 - 3.29, 4.20 - 3.29, -0.09, 3.14 - 0.15, 3.36 - 0.15, studio, pn.mats('A'), ep=0.085, c=0.02, eclat=1.2)
SECOURS = (3.62 - 3.29, 4.22 - 3.29, 3.124 - 0.15)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-3.2, -4.0, 4.4), 360, (1.0, 0.95, 0.9), (0.6, -0.2, 1.8), 3.5)
lumiere('remplissage', (4.2, -3.4, 1.4), 120, (0.9, 0.95, 1.0), (0.6, 0, 1.8), 3.5)
lumiere('dessous', (0.6, -2.4, 0.3), 45, (0.95, 0.97, 1.0), (0.6, 0, 3.0), 2.0)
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
    'trois-quarts': ((-1.6, -3.4, 1.5), (0.62, 0.0, 2.3), 22),
    'face': ((0.62, -5.3, 2.5), (0.62, 0.0, 2.5), 35),          # en portrait
    'detail': ((0.45, -0.95, 1.75), (1.0, 0.0, 2.2), 30),         # le bas de la gaine, sa pièce d'entrée ou sa boîte
    'haut': ((0.35, -1.1, 2.15), (1.0, 0.0, 3.85), 24),           # en levant les yeux le long de la gaine
    'bas': ((-0.35, -1.25, 0.8), (0.75, 0.0, 0.3), 28),          # le pied : le soubassement, l'angle, le pied des conduits
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'pilier_{var}'); sc.collection.children.link(coll)
    pl.pilier(var, coll, x0=0.0, x1=X1, y_face=0.0, z_sol=ZS, z_haut=ZH, z_retour=ZR, y_retour=0.25, x_gaine=4.325 - 3.29,
              z_entree=2.31 - 0.15, z_cache=3.70 - 0.15, secours=SECOURS, eviter=((0.31, 0.95, 2.95, 3.25),))
    for v in VUES:
        pos, cible, f = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = (round(RES * 0.6), RES) if v == 'face' else (RES, round(RES * 0.625))
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
