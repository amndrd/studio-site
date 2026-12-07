# La ville, le kit : les portiques au studio (fond gris foncé, lumières de studio), pour choisir une variante.
# Trois unités de deux caissons, deux allées équipées entre elles ; les caissons des bouts n'ont pas d'allée.
# usage : Blender -b --factory-startup -P portiques-studio.py -- out=<dossier> [variantes=A,B,C] [vues=trois-quarts,face,detail,allee]
#         [res=1600] [samples=96] [ferme=1]
import bpy, bmesh, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import portiques

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS.get('out', '/tmp/portiques'); VARS = ARGS.get('variantes', 'A,B,C').split(',')
VUES = ARGS.get('vues', 'trois-quarts,face,detail,allee').split(',')
RES = int(ARGS.get('res', 1600)); SAMPLES = int(ARGS.get('samples', 96)); FERME = ARGS.get('ferme', '1') == '1'

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
studio = bpy.data.collections.new('studio'); sc.collection.children.link(studio)

# le cyclo : un sol qui remonte en arrondi vers un fond, à 3,2 m derrière
bm = bmesh.new(); rr, cy = 1.8, 3.2
prof = [(-8.0, 0.0)] + [(cy + rr * math.sin(math.pi / 2 * i / 16), rr - rr * math.cos(math.pi / 2 * i / 16)) for i in range(17)] + [(cy + rr, 8.0)]
rows = [[bm.verts.new((x, y, z)) for (y, z) in prof] for x in (-10.0, 10.0)]
for j in range(len(prof) - 1): bm.faces.new((rows[0][j], rows[1][j], rows[1][j + 1], rows[0][j + 1]))
me = bpy.data.meshes.new('cyclo'); bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth = True
cyclo = bpy.data.objects.new('cyclo', me); studio.objects.link(cyclo)
me.materials.append(portiques.materiau('cyclo', (0.055, 0.056, 0.06), rough=0.75))

def lumiere(nom, pos, energie, couleur, cible, taille):
    l = bpy.data.lights.new(nom, 'AREA'); l.energy = energie; l.color = couleur; l.size = taille
    o = bpy.data.objects.new(nom, l); studio.objects.link(o); o.location = pos
    o.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
lumiere('cle', (-3.4, -3.8, 4.2), 520, (1.0, 0.95, 0.9), (0, 0.6, 0.6), 2.6)
lumiere('remplissage', (4.4, -3.0, 1.9), 140, (0.9, 0.95, 1.0), (0, 0.6, 0.6), 3.0)
lumiere('contre', (1.6, 3.6, 3.4), 420, (0.95, 0.97, 1.0), (0, 0.6, 0.9), 2.0)
lumiere('dessus', (0, 0.4, 4.6), 160, (1.0, 1.0, 1.0), (0, 0.6, 0), 3.5)
w = sc.world or bpy.data.worlds.new('monde'); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
bg.inputs['Color'].default_value = (0.02, 0.021, 0.023, 1); bg.inputs['Strength'].default_value = 1.0

# le rendu : Cycles sur la carte graphique, débruité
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
    'trois-quarts': ((-2.7, -3.1, 1.75), (0.1, 0.65, 0.55), 34),
    'face': ((0.0, -6.0, 1.0), (0.0, 0.7, 0.62), 45),
    'detail': ((-1.05, -0.62, 1.38), (-0.33, 0.2, 0.86), 50),
    'allee': ((-0.82, 3.3, 1.45), (-0.82, 0.3, 0.62), 30),
}
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); studio.objects.link(cam); sc.camera = cam
coll = bpy.data.collections.new('portiques'); sc.collection.children.link(coll)
os.makedirs(OUT, exist_ok=True)
for var in VARS:
    for o in list(coll.objects): bpy.data.objects.remove(o, do_unlink=True)
    portiques.rangee(var, (-1.65, 0.0, 1.65), 0.0, 0.0, coll, ferme=FERME, sortie_seule=(2,))
    for v in VUES:
        pos, cible, f = VUESPEC[v]
        cam.location = pos; cam.data.lens = f
        cam.rotation_euler = (Vector(cible) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
        sc.render.resolution_x, sc.render.resolution_y = RES, round(RES * 0.625)
        sc.render.filepath = f'{OUT}/{var}-{v}.png'; bpy.ops.render.render(write_still=True)
