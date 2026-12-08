# La ville : un mouvement de caméra pour éprouver le rendu 2D (essai du 08/12/2026). La caméra de l'entrée du métro avance
# doucement vers l'entrée en glissant un peu à droite et en montant : les cônes, les barrières et le poteau défilent devant
# la façade. Chaque image écrit ses couches (rendu_2d.py) ; le style se compose ensuite, image par image.
# usage : Blender -b --factory-startup -P mouvement_2d.py -- out=<dossier> [images=96] [res=2944] [de=1] [a=96]
#         Blender -b --factory-startup -P rendu_2d.py -- couches=<dossier>/couches out=<dossier>/images suite=oui styles=1
#         ffmpeg -framerate 24 -i <dossier>/images/1-anime-%03d.png -c:v libx264 -pix_fmt yuv420p -crf 16 mouvement.mp4
import bpy, math, os, runpy, sys
from mathutils import Vector

ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
OUT = ARGS['out']; N = int(ARGS.get('images', 96)); RES = int(ARGS.get('res', 2944))
DE, A = int(ARGS.get('de', 1)), int(ARGS.get('a', N))
ICI = os.path.dirname(os.path.abspath(__file__))
sys.argv = [sys.argv[0], '--', f'out={OUT}', 'vues=aucune', 'couches=oui']      # la scène, sans rendu, matériaux préparés
runpy.run_path(os.path.join(ICI, 'metro-entree.py'), run_name='__main__')
sys.path.insert(0, ICI); import rendu_2d

sc = bpy.context.scene; cam = bpy.data.objects['cam_entree_metro']
sc.render.resolution_x, sc.render.resolution_y = RES, round(RES * 345 / 736); sc.render.resolution_percentage = 100
P0 = Vector(cam.location); P1 = P0 + Vector((0.6, 3.2, 0.2))                    # 3,2 m vers l'entrée, 0,6 m à droite, 0,2 m plus haut
for i in range(DE, A + 1):
    t = (i - 1) / (N - 1); t = t * t * (3 - 2 * t)                              # part et s'arrête en douceur
    cam.location = P0.lerp(P1, t)
    sc.frame_set(1)                                                             # (les sorties ne prennent pas le numéro de l'image)
    rendu_2d.couches(sc, f'{OUT}/couches/{i:03d}')
    sc.render.filepath = f'{OUT}/brut/{i:03d}.png'
    bpy.ops.render.render(write_still=False)
    print('image', i, tuple(round(x, 3) for x in cam.location), flush=True)
