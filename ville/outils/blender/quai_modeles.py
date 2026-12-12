# La ville, le kit : les modèles de Sketchfab qui remplacent une partie du mobilier A du quai (scène 5, élément 4), choisis par
# l'utilisateur le 11/12 (ville/modeles/sketchfab, hors du dépôt ; auteurs et licences, tous CC Attribution, dans liste.json) :
#   distributeur  « Vending machine - Blue cow » (tboiston) : 1,00 × 0,89 × 1,84 m, repeint en Hibana (sa façade bombée reçoit
#                 notre affiche, ses côtés notre rouge, ses sept touches nos boissons ; les autres faces gardent leur texture) ;
#   banc          « Plastic Bench » (cguick) : quatre sièges coques verts sur une poutre, ramenés à 46 cm d'assise (×0,72) ;
#                 leur vert est déjà celui de la ligne Hotaru ;
#   panneau       « caution wet floor / cleaning sign » (sousinho) : 62 cm, les logos du fabricant et le code-barres effacés ;
#   telephone     « Phone booth » (YJ_) : le seul boîtier du téléphone et son cordon, sortis de la cabine, 56 cm, au mur sur une
#                 plaque d'acier, sa gaine jusqu'à la corniche ; tags et autocollants effacés, notre plaque Namitel et notre notice.
# Et, au mur du fond B (élément 5), choisi le 12/12 :
#   signal_extincteur  « Extinguisher-Information-Sign » (VIS-All-3D) : la plaque carrée rouge de 40 cm, le pictogramme blanc
#                 de l'extincteur (en géométrie, sans texture), au mur au-dessus de l'extincteur ;
#   extincteur    « Fire Extinguisher » (Loïc) : son étiquette remplacée par la nôtre (quai_modeles_textures.py), accroché au
#                 mur à droite de l'armoire du dévidoir. Ces deux-là, l'utilisateur les a téléchargés lui-même (un .blend, un
#                 Collada) : convertit_modeles.py en fait les modele.glb.
# Les textures retouchées viennent de ville/outils/quai_modeles_textures.py (dans <dossier>/retouche). Leurs matériaux importés
# ont des images : le rendu animé les prendrait pour des faces imprimées ; la propriété « texte » = 0 les rend à la matière.
# Chaque modèle se cale dans le repère de son meuble (quai_mobilier.Meuble) : au mur, x le long du mur, la face vers −y.
# Un modèle absent (pas téléchargé) : quai_mobilier garde le meuble modélisé à sa place.
import bpy, bmesh, math, os
from mathutils import Vector
import quai_mobilier as qm

MODELES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'modeles', 'sketchfab'))
DOSSIERS = dict(distributeur='23-distributeur-quai', banc='24-banc-plastique', panneau='25-panneau-sol-glissant',
                telephone='26-cabine-telephonique', signal_extincteur='27-panneau-extincteur', extincteur='28-extincteur')

def present(nom):
    return os.path.exists(os.path.join(MODELES, DOSSIERS[nom], 'modele.glb'))

def importer(nom, coll, parent, prefixe, avant=None):
    """Importe le modèle dans coll ; avant(objets) le retouche dans son propre repère (et rend ceux qu'on garde) ; puis tout passe
    sous un pivot, enfant du meuble. Les images retouchées remplacent les leurs."""
    d = os.path.join(MODELES, DOSSIERS[nom])
    o0, m0, i0 = set(bpy.data.objects), set(bpy.data.materials), set(bpy.data.images)
    bpy.ops.import_scene.gltf(filepath=os.path.join(d, 'modele.glb'))
    neufs = [o for o in bpy.data.objects if o not in o0]
    for o in neufs:
        for c in list(o.users_collection): c.objects.unlink(o)
        coll.objects.link(o)
    bpy.context.view_layer.update()
    mats = [m for m in bpy.data.materials if m not in m0]
    for im in [i for i in bpy.data.images if i not in i0]:
        f = os.path.join(d, 'retouche', im.name.split('.')[0] + '.png')
        if not os.path.exists(f): continue
        nv = bpy.data.images.load(f); nv.colorspace_settings.name = im.colorspace_settings.name
        for m in mats:
            for n in (m.node_tree.nodes if m.use_nodes else ()):
                if n.type == 'TEX_IMAGE' and n.image == im: n.image = nv
    for m in mats: m['texte'] = 0
    if avant: neufs = avant(neufs)
    pivot = bpy.data.objects.new(f'{prefixe}_pivot', None); coll.objects.link(pivot); pivot.parent = parent
    for o in neufs:
        if o.parent is None or o.parent not in neufs: o.parent = pivot
    return pivot, neufs

def emprise(objs, ref):
    """La boîte des sommets dans le repère de ref."""
    bpy.context.view_layer.update(); R = ref.matrix_world.inverted()
    pts = [R @ o.matrix_world @ v.co for o in objs if o.type == 'MESH' for v in o.data.vertices]
    return Vector([min(p[i] for p in pts) for i in range(3)]), Vector([max(p[i] for p in pts) for i in range(3)])

def caler(pivot, objs, ref, x=None, y_dos=None, y=None, z=0.0):
    """Déplace le pivot : centré en x (x donné), le dos (le y le plus grand) à y_dos ou centré en y, le dessous à z."""
    lo, hi = emprise(objs, ref); d = Vector((0, 0, z - lo.z))
    if x is not None: d.x = x - (lo.x + hi.x) / 2
    if y_dos is not None: d.y = y_dos - hi.y
    elif y is not None: d.y = y - (lo.y + hi.y) / 2
    pivot.location += d
    return emprise(objs, ref)

def projeter(o, garder, mat, x0, x1, z0, z1):
    """Donne mat aux faces que garder(normale, centre) retient, leurs coordonnées d'image projetées de face (x, z)."""
    me = o.data; M = o.matrix_world; N = M.to_3x3().inverted().transposed()
    me.materials.append(mat); k = len(me.materials) - 1; uv = me.uv_layers.active
    for p in me.polygons:
        if not garder((N @ p.normal).normalized(), M @ p.center): continue
        p.material_index = k
        if uv is None: continue
        for li, vi in zip(p.loop_indices, p.vertices):
            w = M @ me.vertices[vi].co; uv.data[li].uv = ((w.x - x0) / (x1 - x0), (w.z - z0) / (z1 - z0))

def centre(o):
    M = o.matrix_world; ps = [M @ Vector(c) for c in o.bound_box]
    return sum(ps, Vector()) / 8, max(p.x for p in ps) - min(p.x for p in ps)

# ── le distributeur ──
def distributeur(coll, g, y):
    m = qm.au_mur(coll, 'quai_distrib_A', g, y)
    rouge = qm.mt('A_distrib_rouge', (0.55, 0.05, 0.035), 0.4, sale=((0.35, 0.04, 0.03), 0.3))
    facade = qm.imp('facade', 'A', 'facade', (0.55, 0.05, 0.035), 0.4, emit=0.8)
    touches = qm.imp('touches', 'A', 'touches', (0.16, 0.02, 0.02), 0.4, emit=0.8)
    def repeindre(objs):                                          # (dans son repère, en centimètres : la face vers −y)
        mesh = [o for o in objs if o.type == 'MESH']
        corps = max(mesh, key=lambda o: centre(o)[1])                         # la caisse (la plus large)
        boutons = min(mesh, key=lambda o: (centre(o)[0] - Vector((40.7, -37.9, 107.9))).length)   # la colonne des sept touches
        projeter(corps, lambda n, c: n.y < -0.5 and c.x < 35.5, facade, -50.2, 35.6, 2.17, 184.17)          # la façade bombée
        projeter(corps, lambda n, c: abs(n.x) > 0.9 and abs(c.x) > 49, rouge, 0, 1, 0, 1)                  # les côtés
        projeter(boutons, lambda n, c: True, touches, 35.83, 45.64, 95.74, 120.05)
        return objs
    pivot, objs = importer('distributeur', coll, m.racine, 'quai_distrib_A', repeindre)
    pivot.scale = (0.01, 0.01, 0.01)
    lo, hi = caler(pivot, objs, m.racine, x=0.0, y_dos=-0.015)
    m.lampe((0.0, lo.y - 0.12, 1.0), -90, (0.7, 1.3), 12.0, (1.0, 0.55, 0.45))          # la lueur de la façade, sur le quai
    m.fin()

# ── le banc ──
def banc(coll, g, y, k):
    m = qm.au_mur(coll, f'quai_banc_A{k}', g, y)
    pivot, objs = importer('banc', coll, m.racine, f'quai_banc_A{k}')
    pivot.scale = (0.72, 0.72, 0.72); pivot.rotation_euler = (0, 0, math.pi)              # (son dos vers le mur)
    caler(pivot, objs, m.racine, x=0.0, y_dos=-0.03)
    m.fin()

# ── le panneau « sol glissant » ──
def panneau(coll, g, x, y):
    m = qm.Meuble(coll, 'quai_sol_A', (x, y, g['Z']), math.radians(20))                  # (un peu tourné vers le quai)
    pivot, objs = importer('panneau', coll, m.racine, 'quai_sol_A')
    s = 0.62 / 124.73; pivot.scale = (s, s, s)
    caler(pivot, objs, m.racine, x=0.0, y=0.0)
    m.fin()

# ── les téléphones ──
def telephone(coll, g, y, k):
    m = qm.au_mur(coll, f'quai_tel_A{k}', g, y); G, P = m.G, m.P
    acier = qm.mt('A_tel_acier', (0.16, 0.17, 0.18), 0.45, 0.6, sale=((0.10, 0.10, 0.10), 0.4))
    gaine = qm.mt('A_tel_gaine', (0.32, 0.33, 0.33), 0.55, 0.4, sale=((0.2, 0.2, 0.2), 0.3))
    def boitier(objs):                                            # le boîtier et son cordon : la cabine, sa vitre, sa lampe s'en vont
        garde = []
        for o in objs:
            if o.type != 'MESH': garde.append(o); continue
            if 'box_tex' in o.name or 'glass_tex' in o.name: bpy.data.objects.remove(o); continue
            if 'line_tex' in o.name:                              # (la lampe du plafond et le cordon : on garde le cordon)
                bm = bmesh.new(); bm.from_mesh(o.data); M = o.matrix_world
                bmesh.ops.delete(bm, geom=[v for v in bm.verts if (M @ v.co).z > 55], context='VERTS')
                bm.to_mesh(o.data); bm.free()
            garde.append(o)
        return garde
    pivot, objs = importer('telephone', coll, m.racine, f'quai_tel_A{k}', boitier)
    s = 0.56 / 17.683; pivot.scale = (s, s, s); pivot.rotation_euler = (0, 0, math.radians(45))   # (sa face vers le quai)
    lo, hi = caler(pivot, objs, m.racine, x=0.0, y_dos=-0.012, z=1.02)
    lo, hi = emprise([o for o in objs if 'phone_tex' in o.name], m.racine)                       # (le boîtier seul, sans le cordon)
    G.boite(acier, lo.x - 0.03, hi.x + 0.03, -0.012, -0.002, lo.z - 0.04, hi.z + 0.08)            # la plaque du mur
    xg = hi.x - 0.25 * (hi.x - lo.x)
    m.tube(gaine, [(xg, -0.04, hi.z - 0.01), (xg, -0.04, 2.749)], 0.016, lisse=False)            # la gaine, jusqu'à la corniche
    for z in (1.95, 2.35, 2.65):                                                                 # ses colliers
        P.boite(acier, xg - 0.022, xg + 0.022, -0.062, -0.057, z - 0.008, z + 0.008)
        for x0 in (xg - 0.026, xg + 0.018):
            P.boite(acier, x0, x0 + 0.008, -0.057, -0.002, z - 0.008, z + 0.008)
    m.fin()

# ── le panneau de l'extincteur, au mur du fond B ──
def signal_extincteur(coll, parent, x, z0, larg=0.40):
    """La plaque plate, relevée face au quai si elle arrive couchée ou de profil, ramenée à larg de côté, 2 mm devant le mur."""
    pivot, objs = importer('signal_extincteur', coll, parent, 'qf_signal_B')
    lo, hi = emprise(objs, parent); d = hi - lo
    if d.z < min(d.x, d.y): pivot.rotation_euler = (math.pi / 2, 0, 0)          # (couchée : on la relève)
    elif d.x < min(d.y, d.z): pivot.rotation_euler = (0, 0, math.pi / 2)        # (de profil : on la tourne)
    lo, hi = emprise(objs, parent); d = hi - lo
    s = larg / max(d.x, d.z); pivot.scale = (s, s, s)
    return caler(pivot, objs, parent, x=x, y_dos=-0.002, z=z0)

# ── l'extincteur, au mur du fond B ──
R_EXTINCTEUR = 0.00275 / 0.02                                 # le rayon du corps, rapporté à la hauteur (le corps a son axe à l'origine)
def extincteur(coll, parent, x, y_axe, z0, haut=0.58, rz=math.radians(-30)):
    """Debout, ramené à haut (un 6 kg), tourné de rz autour de l'axe de son corps (−30° : l'étiquette face au quai), cet axe en
    (x, y_axe), le dessous à z0."""
    pivot, objs = importer('extincteur', coll, parent, 'qf_extincteur_B')
    lo, hi = emprise(objs, parent); s = haut / (hi.z - lo.z)
    pivot.scale = (s, s, s); pivot.rotation_euler = (0, 0, rz); pivot.location = (x, y_axe, 0.0)
    return caler(pivot, objs, parent, z=z0)
