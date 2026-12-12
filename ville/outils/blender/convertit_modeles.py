# La ville, le kit : convertit en modele.glb (ce que lit quai_modeles.py) les modèles de Sketchfab que l'utilisateur a
# téléchargés lui-même, en archive, le 12/12 (ville/modeles/sketchfab, hors du dépôt) :
#   27  « Extinguisher-Information-Sign » (VIS-All-3D, CC BY) : un .blend ; on l'ouvre sans ses scripts (-Y) et on exporte
#       ses maillages ;
#   28  « Fire Extinguisher » (Loïc, CC BY) : un Collada (source/model/model/model.dae) et ses images ; sa couleur est celle
#       que retouche ville/outils/quai_modeles_textures.py (notre étiquette), la rugosité, le métal et le relief les siens.
# usage : Blender -b -Y ville/modeles/sketchfab/27-panneau-extincteur/source/Extinguisher-Information-Sign.blend -P convertit_modeles.py -- 27
#         Blender -b -Y --factory-startup -P convertit_modeles.py -- 28
import bpy, os, sys
from mathutils import Vector

MODELES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'modeles', 'sketchfab'))
QUOI = sys.argv[sys.argv.index('--') + 1]

def bilan():
    bpy.context.view_layer.update()
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        pts = [o.matrix_world @ v.co for v in o.data.vertices]
        lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
        print('maillage', o.name, len(o.data.polygons), 'faces, de', tuple(round(c, 4) for c in lo), 'à', tuple(round(c, 4) for c in hi),
              [m.name for m in o.data.materials if m])

def image(chemin, couleur=True):
    im = bpy.data.images.load(chemin); im.colorspace_settings.name = 'sRGB' if couleur else 'Non-Color'; return im

if QUOI == '27':
    d = os.path.join(MODELES, '27-panneau-extincteur')
    bilan()
    bpy.ops.export_scene.gltf(filepath=os.path.join(d, 'modele.glb'), export_format='GLB')
elif QUOI == '28':
    d = os.path.join(MODELES, '28-extincteur'); src = os.path.join(d, 'source', 'model', 'model')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.collada_import(filepath=os.path.join(src, 'model.dae'))
    bilan()
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        nt = m.node_tree; b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if b is None: continue
        print('matériau', m.name, [n.image.name for n in nt.nodes if n.type == 'TEX_IMAGE' and n.image])
        if b.inputs['Alpha'].is_linked: continue                       # (le second matériau, son masque d'opacité : tel quel)
        for n in [n for n in nt.nodes if n.type in ('TEX_IMAGE', 'NORMAL_MAP')]: nt.nodes.remove(n)
        def tex(f, couleur, entree):
            t = nt.nodes.new('ShaderNodeTexImage'); t.image = image(f, couleur); nt.links.new(t.outputs['Color'], entree); return t
        tex(os.path.join(d, 'retouche', 'extincteur_albedo.png'), True, b.inputs['Base Color'])
        tex(os.path.join(src, 'textures', 'extincteur_roughness.jpg'), False, b.inputs['Roughness'])
        tex(os.path.join(src, 'textures', 'extincteur_metallic.jpg'), False, b.inputs['Metallic'])
        nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
        tex(os.path.join(src, 'textures', 'extincteur_normal.png'), False, nm.inputs['Color'])
    bpy.ops.export_scene.gltf(filepath=os.path.join(d, 'modele.glb'), export_format='GLB')
print('converti', QUOI)
