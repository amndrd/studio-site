# Les objets de la rue tirés des modèles Sketchfab (ville/modeles/sketchfab, hors du dépôt ; auteurs et licences dans liste.json,
# tous CC Attribution) : chacun importé, remis à sa vraie taille (ils arrivent en centimètres, en décimètres, ou trop grands),
# posé sur le trottoir ou au mur, sans rien traverser.
#   sacs        deux sacs-poubelle noirs de 65 cm, au pied du mur de gauche, entre le distributeur et le graffiti ;
#   poubelles   deux poubelles à roulettes de 240 L (1,07 m), devant le rideau de gauche, le couvercle vert ouvert ;
#   chaise      une chaise de jardin en plastique (77 cm), devant le rideau de gauche, tournée vers l'entrée ;
#   velos       un range-vélos en serpentin de 2,12 m, devant le rideau de droite, à côté de l'horodateur des vélos ;
#   camera      une caméra de surveillance (44 cm), au mur gauche de l'entrée, sous le plafond, tournée vers la rue.
# Un modèle absent (le dossier n'est pas dans le dépôt) est sauté. Les matériaux importés ont des textures : le rendu animé les
# prendrait pour des faces imprimées (gardées nettes) ; la propriété « texte » = 0 les rend à la matière.
import bpy, math, os
from mathutils import Vector, Matrix

MODELES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'modeles', 'sketchfab'))

# nom : (dossier, échelle pour la vraie taille, rotation z en degrés)
OBJETS = {
    'sacs':      ('14-sacs-poubelle', 0.55, 90.0),
    'poubelles': ('03-poubelle', 0.01, 0.0),
    'chaise':    ('07-chaise-monobloc', 1.0, 20.0),
    'velos':     ('06-range-velos', 1.0, 0.0),
    'camera':    ('08-camera-surveillance', 0.22, 180.0),
}
# où chacun se pose : l'emprise (après rotation) est calée sur ces bornes
#   ('sol', x, y_max, z) : centré en x, le dos à y_max, posé à z ; ('mur', x_mur, y, z_haut) : le dos au mur x_mur (vers +x), le haut à z_haut
PLACES = {
    'sacs':      ('sol', -4.66, 11.94, 0.15),
    'poubelles': ('sol', -8.05, 11.66, 0.15),       # (devant le seuil du rideau, qui avance jusqu'à y = 11,70)
    'chaise':    ('sol', -6.62, 11.40, 0.15),
    'velos':     ('sol', 6.55, 11.05, 0.15),
    'camera':    ('mur', -2.92, 12.50, 2.86),
}

def _emprise(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs if o.type == 'MESH' for c in o.bound_box]
    return (Vector([min(p[i] for p in pts) for i in range(3)]), Vector([max(p[i] for p in pts) for i in range(3)]))

def importer(nom, coll):
    dossier, ech, rot = OBJETS[nom]
    f = os.path.join(MODELES, dossier, 'modele.glb')
    if not os.path.exists(f):
        print(f'rue : {dossier} absent, sauté'); return None
    avant = set(bpy.data.objects); mats_avant = set(bpy.data.materials)
    bpy.ops.import_scene.gltf(filepath=f)
    neufs = [o for o in bpy.data.objects if o not in avant]
    for o in neufs:
        for c in list(o.users_collection): c.objects.unlink(o)
        coll.objects.link(o)
    pivot = bpy.data.objects.new(f'rue_{nom}', None); coll.objects.link(pivot)
    for o in neufs:
        if o.parent is None: o.parent = pivot
    pivot.scale = (ech, ech, ech); pivot.rotation_euler = (0, 0, math.radians(rot))
    bpy.context.view_layer.update()
    lo, hi = _emprise(neufs)
    sorte, a, b, c = PLACES[nom]
    if sorte == 'sol':                                    # centré en x, le dos à y = b, le dessous à z = c
        d = Vector((a - (lo.x + hi.x) / 2, b - hi.y, c - lo.z))
    else:                                                 # au mur x = a (le dos vers −x), centré en y = b, le haut à z = c
        d = Vector((a + 0.004 - lo.x, b - (lo.y + hi.y) / 2, c - hi.z))
    pivot.location += d
    for m in set(bpy.data.materials) - mats_avant: m['texte'] = 0
    for o in neufs: o['abri'] = 0.0
    bpy.context.view_layer.update()
    lo, hi = _emprise(neufs)
    print(f'rue : {nom} de {tuple(round(v, 2) for v in lo)} à {tuple(round(v, 2) for v in hi)}')
    return pivot

def rue(coll, noms=None):
    return [p for p in (importer(n, coll) for n in (noms or OBJETS)) if p]
