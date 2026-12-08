# La ville, le kit : les enseignes suspendues et le bandeau brun au studio, à leur place de la scène : la façade de l'immeuble de
# gauche (y = 12) jusqu'à l'angle (x = −2,92), le trottoir ; les boîtiers et leurs gaines (variante A), où le bandeau s'interrompt.
# usage : Blender -b --factory-startup -P panneaux_suspendus-studio.py -- out=<dossier> [variantes=A]
#         [vues=biais,dessous,gauche,detail,pres] [res=1600] [samples=96]
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import panneaux_suspendus as ps, compteurs, climatiseurs as cl

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/panneaux_suspendus'); VARS = ARGS.get('variantes', 'A').split(',')
VUES = ARGS.get('vues', 'biais,dessous,gauche,detail,pres').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)
cl.RACINE[0] = None
cl.boite('route', -16, 10, -10, 6.97, -0.2, 0.0, cl.materiau('st_route', (0.035, 0.036, 0.038), rough=0.85, sale=((0.05, 0.05, 0.05), 0.4)), studio)
cl.boite('bordure', -16, 10, 6.97, 7.15, -0.2, 0.15, cl.materiau('st_bordure', (0.2, 0.2, 0.2), rough=0.8, sale=((0.08, 0.075, 0.07), 0.5)), studio)
cl.boite('trottoir', -16, 10, 7.15, 12, -0.2, 0.15, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
MAT_MUR = cl.materiau('st_mur', (0.16, 0.16, 0.165), rough=0.85, sale=((0.1, 0.095, 0.09), 0.4))
cl.boite('mur', -16, -2.92, 12, 18, 0.0, 7.5, MAT_MUR, studio)                           # l'immeuble de gauche
cl.boite('bloc', -2.92, 3.3, 12, 18, 3.0, 7.5, MAT_MUR, studio)                           # le haut de l'entrée, à droite de l'angle
cl.boite('auvent', -2.92, 3.3, 11.0, 18, 3.03, 3.13, MAT_MUR, studio)
cl.boite('sol_entree', -2.92, 6, 12, 18, -0.2, 0.15, cl.materiau('st_trottoir', (0.09, 0.09, 0.088), rough=0.8, sale=((0.05, 0.05, 0.048), 0.5)), studio)
contexte = bpy.data.collections.new('contexte'); sc.collection.children.link(contexte)
compteurs.compteurs('A', contexte)                                                        # les gaines qui traversent le bandeau
ps.bandeau(contexte)

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-1.5, 7.4, 2.6), 160, (1.0, 0.95, 0.9), (-5.4, 11.0, 3.8), 4.0)
lumiere('remplissage', (-9.0, 8.4, 2.2), 60, (0.9, 0.95, 1.0), (-5.4, 11.0, 3.8), 3.0)
lumiere('haut', (-5.4, 9.6, 5.6), 45, (0.95, 0.97, 1.0), (-5.4, 11.4, 3.8), 2.5)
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
    'biais': ((-0.8, 6.0, 2.0), (-5.4, 10.6, 3.75), 26),        # depuis la rue, comme la scène : les trois faces +x en enfilade
    'dessous': ((-3.3, 9.8, 1.65), (-5.4, 11.6, 3.85), 20),     # sous les enseignes : les potences, les dessous, le bandeau
    'gauche': ((-9.6, 7.6, 2.2), (-5.9, 10.4, 3.75), 26),       # depuis la gauche : les faces −x
    'detail': ((-3.65, 10.7, 3.45), (-4.75, 11.9, 3.86), 28),   # de près : la potence, le bloc, le bandeau coupé à la gaine
    'pres': ((-4.42, 11.02, 3.52), (-4.93, 11.55, 3.76), 32),     # tout près : le bout de l'enseigne, le treillis, ses platines boulonnées
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    coll = bpy.data.collections.new(f'panneaux_suspendus_{var}'); sc.collection.children.link(coll)
    ps.panneaux_suspendus(var, coll)
    for v in VUES:
        pos, cible, f = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = RES, round(RES * 0.625)
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(coll)
