# La ville, le kit : le graffiti en bulles du mur de l'immeuble de gauche (scène 1, l'entrée du métro), sous les boîtiers.
# Une décalcomanie : un plan à 1 mm du mur (x −4,72 à −3,54, z 0,80 à 1,86), l'image à fond transparent posée dessus ; la peinture
# prend un peu de la rugosité du mur. L'image vient de ville/textures/graffiti/<variante>/mur.png (ville/outils/graffiti_faces.py).
#   A  comme la référence (passé), B refait à neuf (rempli), C repeint par la ville (une plaque grise, le tag qui dépasse).
# usage : import graffiti_mur ; graffiti_mur.graffiti_mur('A', coll, y_mur=12.0)
# Retenu le 08/12 : A, le contour passé, le tag rouge « ml » gardé (le défaut de la scène) ; B et C restent dans le kit.
import bpy, bmesh, os

TEXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'graffiti')
X0, X1, Z0, Z1 = -4.72, -3.54, 0.80, 1.86

def materiau(var):
    nom = f'gm_{var}'
    if nom in bpy.data.materials: return bpy.data.materials[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES, var, 'mur.png'), check_existing=True)
    im.extension = 'CLIP'; im.interpolation = 'Cubic'
    nt.links.new(im.outputs['Color'], b.inputs['Base Color']); nt.links.new(im.outputs['Alpha'], b.inputs['Alpha'])
    b.inputs['Roughness'].default_value = 0.82
    bruit = nt.nodes.new('ShaderNodeTexNoise'); bruit.inputs['Scale'].default_value = 180.0; bruit.inputs['Detail'].default_value = 6.0
    bump = nt.nodes.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.12; bump.inputs['Distance'].default_value = 0.0006
    nt.links.new(bruit.outputs['Fac'], bump.inputs['Height']); nt.links.new(bump.outputs['Normal'], b.inputs['Normal'])
    try: m.surface_render_method = 'DITHERED'
    except AttributeError: m.blend_method = 'HASHED'
    return m

def graffiti_mur(var, coll, y_mur=12.0, x0=X0, x1=X1, z0=Z0, z1=Z1):
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap'); y = y_mur - 0.001
    V = [bm.verts.new(p) for p in ((x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1))]
    f = bm.faces.new(V)
    for l, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[uv].uv = c
    bm.normal_update()
    me = bpy.data.meshes.new(f'graffiti_mur_{var}'); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(f'graffiti_mur_{var}', me); coll.objects.link(o); me.materials.append(materiau(var))
    if o.data.polygons[0].normal.y > 0: me.flip_normals()                 # la face regarde la rue
    return o
