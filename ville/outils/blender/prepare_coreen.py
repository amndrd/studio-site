# La ville, le kit : prépare la voiture de la rame du quai (scène 5, élément 7) à partir du « Subway » de Sketchfab
# (Monokuma_, CC BY ; ville/modeles/sketchfab/29-metro-coreen, hors du dépôt) : une voiture de métro coréenne de 19,3 m, quatre
# portes par face, son intérieur entier (sièges, barres, poignées, écrans, signalétique), sans cabine : ses deux bouts sont des
# intercirculations. Son FBX vient sans ses textures. On la rend à notre quai :
#   la largeur   2,90 m de caisse, à l'échelle partout ailleurs (19,3 m, des portes de 1,83 m, le plancher à 2,47 m du toit) :
#                on l'élargit de 8 % (3,13 m, la largeur des voitures de Séoul) pour qu'elle longe le bord du quai à 22 cm ;
#   la travée    on retire une porte et sa travée (4,78 m, du milieu d'une porte au milieu de la suivante) : trois portes par
#                face, et deux voitures tiennent dans les 33,4 m du quai ;
#   la cabine    au bout +x : la banquette de bout et ce qui l'entoure partent, la cloison du bout (sa porte, ses plaques, son
#                extincteur) recule de 1,34 m et devient la cloison de la cabine ; la vitre de bout reste, c'est la vitre de
#                côté de la cabine. quai_rame.py ajoute devant elle le nez (0,45 m), la face avant et le pupitre ;
#   le passage   au bout −x, l'intercirculation (son plancher, ses parois) devient un objet à part, posé une fois entre les
#                deux voitures ;
#   les doublons des objets posés deux fois au même endroit (des barres, un extincteur) n'en gardent qu'un ; les 600 000
#                faces des vis du plafond partent ; les poignées, posées sur une seule barre d'une seule travée, sont allégées
#                et posées sur les deux barres des deux travées ; les seuils des portes, d'une seule face, sont recopiés en miroir ;
#                rien du dedans ne perce la peau (les cadres des affiches, les parois vitrées des banquettes la dépassaient d'1 cm) ;
#   les classes  chaque face reçoit une classe (un emplacement de matériau) d'après son matériau d'origine, sa place et sa
#                normale : la caisse (dehors) et les murs (dedans) étaient un même blanc ; les plaques imprimées gardent leurs
#                UV, refaites à plat et à l'endroit, et quai_rame_faces.py dessine les nôtres (en anglais, la ligne Hotaru).
# Le repère de la voiture : x en travers (0 au milieu), y le long (0 au nez de la cabine, L à l'about), z au-dessus du quai (le
# plancher à +0,04 m).
# Écrit ville/modeles/sketchfab/29-metro-coreen/voiture_coreen.blend (les maillages caisse, vitres, passage) et
# voiture_coreen.json (les mesures), hors du dépôt.
# usage : Blender -b --factory-startup -P prepare_coreen.py
import bpy, bmesh, os, json, math, collections
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'modeles', 'sketchfab', '29-metro-coreen'))
SOURCE = os.path.join(D, 'source', 'subway_last.fbx')
SORTIE = os.path.join(D, 'voiture_coreen.blend'); MESURES = os.path.join(D, 'voiture_coreen.json')
SX = 1.08                      # l'élargissement (en travers)
NEZ = 0.45                     # le nez de la cabine, devant le bout de la caisse
X_BOUT = 4.86                  # le bout +x de la caisse (repère du FBX), la cabine
X_ARRIERE = -14.42             # le bout −x de la peau
X_FOND = -14.66                # la face de l'about (la cloison du bout −x, dehors)
COUPE = (-7.175, -2.395)       # la travée retirée : du milieu d'une porte au milieu de la suivante
X_CLOISON = 3.25               # la face (côté salle) de la cloison de la cabine
X_MUR = 4.59                   # la face (côté salle) de la cloison du bout, où elle est
Z_SOL = -1.149                 # le plancher (repère du FBX)
SANS = {'Bolt.010', 'Cylinder.005', 'SIMBOLS.001', 'SIMBOLS.002'}
FENETRE_BOUT = {'basic.005', 'basic.006', 'basic.007'}
PLEIN = {'basic.016', 'basic.001', 'Cube.023', 'Cube.021', 'Cube.027', 'Plane.001', 'Cube.047', 'Cube.029', 'Cube.046'}
POIGNEES = {'Cube.001', 'Cube.002', 'Cube.146', 'Cube.147', 'Cube.148', 'Cube.149', 'Cube.150', 'Cube.151'}
SEUILS = {'Cube', 'Cube.137', 'Cube.138', 'Cube.139'}
BAIE_B = -9.575                # le milieu de la travée gardée de l'autre côté de la coupe (avant la coupe)

# les plaques imprimées : le matériau d'origine → notre classe (quai_rame_faces.py dessine chacune)
PLAQUES = {'ad': 't_pub', 'screen': 't_ecran1', 'screen2': 't_ecran2', 'lcd 1@4x': 't_bandeau', 'lcd 2@4x': 't_bandeau',
           '2232@4x': 't_numero', 'cctv@4x': 't_camera', 'corridor@4x': 't_passage', 'emergency call@4x': 't_interphone',
           'exit handle@4x': 't_secours', 'FIRE': 't_extincteur', 'no hand': 't_doigts', 'no no': 't_appui',
           'pragant': 't_prioritaire', 'reserved@4x': 't_places', 'sos call': 't_sos', 'switchboard 1@4x': 't_fauteuil',
           'switchboard 2@4x.001': 't_clim', 'warning@4x': 't_attention'}
VERRES = ('vitre', 'vitre_int', 'depoli')
CLASSES = ('caisse', 'toit', 'porte', 'porte_int', 'joint', 'about', 'mur', 'plafond', 'voussure', 'cloison', 'cloison_cab', 'sol', 'sol_bord',
           'seuil', 'inox', 'coque', 'coussin', 'prioritaire', 'poignee', 'plastique', 'plastique_sombre', 'noir', 'rouge', 'rampe',
           'diode', 'grille', 'tole', 'extincteur', 'etiquette') + VERRES + \
          ('t_pub1', 't_pub2', 't_pub3', 't_pub4') + tuple(sorted({v for v in PLAQUES.values() if v != 't_pub'}))

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=SOURCE); bpy.context.view_layer.update()
objs = [o for o in bpy.data.objects if o.type == 'MESH' and len(o.data.polygons) and o.name not in SANS]

def boite(o):
    bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return Vector([min(p[i] for p in bb) for i in range(3)]), Vector([max(p[i] for p in bb) for i in range(3)])

# ── les doublons : même nombre de faces, même boîte à 4 cm près ──
gardes = []; doublons = []
def mats_de(o): return sorted({m.name for m in o.data.materials if m})

PEAU_IN = 1.4485                  # dans l'épaisseur de la peau (1,449 dedans, 1,450 dehors) : le dedans s'arrête là
def dehors(o):
    """Ce qui est de la peau ou la traverse : la caisse, les cadres et joints des vitres, les portes et leurs vitres, les seuils,
    les autocollants posés sur les vitres."""
    return (o.name.startswith(('basic.', 'mirror.', 'no hand', 'no no', 'pragant', 'SIMBOLS')) or o.name in SEUILS
            or bool({'door pattern', 'black rubber', 'window top'} & set(mats_de(o))))
for o in sorted(objs, key=lambda o: o.name):
    lo, hi = boite(o)
    if any(len(g.data.polygons) == len(o.data.polygons) and mats_de(g) == mats_de(o) and (lo - glo).length < 0.04 and (hi - ghi).length < 0.04
           for g, glo, ghi in gardes) or o.name in ('korean_fire_extinguisher_01.002', 'korean_fire_extinguisher_01.003'):
        doublons.append(o.name); continue
    gardes.append((o, lo, hi))
print('doublons écartés :', len(doublons), doublons)

def bm_monde(o, M=None):
    bm = bmesh.new(); bm.from_mesh(o.data)
    T = (M or Matrix.Identity(4)) @ o.matrix_world
    bm.transform(T)
    if T.determinant() < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.normal_update(); return bm

def couper(bm, x, garder_moins):
    """Coupe au plan x et garde le côté x < x (garder_moins) ou x > x."""
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(x, 0, 0), plane_no=(1, 0, 0), dist=1e-5)
    hors = [f for f in bm.faces if (f.calc_center_median().x > x + 1e-5) == garder_moins and abs(f.calc_center_median().x - x) > 1e-5]
    bmesh.ops.delete(bm, geom=hors, context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')

def couper_axe(bm, axe, val, garder_moins):
    no = [0, 0, 0]; no[axe] = 1; co = [0, 0, 0]; co[axe] = val
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no, dist=1e-5)
    hors = [f for f in bm.faces if (f.calc_center_median()[axe] > val + 1e-5) == garder_moins and abs(f.calc_center_median()[axe] - val) > 1e-5]
    bmesh.ops.delete(bm, geom=hors, context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')

def travee(bm):
    """Retire la travée entre les deux coupes et recolle la suite (le côté −x avance de 4,78 m)."""
    x0, x1 = COUPE
    for x in COUPE:
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(x, 0, 0), plane_no=(1, 0, 0), dist=1e-5)
    dedans = [f for f in bm.faces if x0 + 1e-4 < f.calc_center_median().x < x1 - 1e-4]
    bmesh.ops.delete(bm, geom=dedans, context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    for v in bm.verts:
        if v.co.x < x0 + 1e-4: v.co.x += (x1 - x0)
    bmesh.ops.remove_doubles(bm, verts=[v for v in bm.verts if abs(v.co.x - x1) < 1e-4], dist=2e-4)

# ── les poignées : allégées (16 000 faces chacune), puis posées sur les deux barres des deux travées ──
dg = bpy.context.evaluated_depsgraph_get()
def allege(o, ratio=0.12):
    mod = o.modifiers.new('allege', 'DECIMATE'); mod.ratio = ratio
    dg.update(); ev = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(ev); o.modifiers.remove(mod)
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    bm.transform(o.matrix_world)
    if o.matrix_world.determinant() < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return bm

# ── chaque objet : son maillage (repère du FBX), ses coupes, ses classes ──
dest = {'caisse': [], 'vitres': [], 'passage': []}
noms_src = []
def classe(m, o, c, n, deplace):
    """La classe d'une face : son matériau d'origine (m), son objet, son centre et sa normale (repère du FBX, après coupe)."""
    sy = 1 if c.y >= 0 else -1; nom = o.name.split('|')[-3] if '|Dupli|' in o.name else o.name
    if m in PLAQUES: return PLAQUES[m]
    if len(o.data.polygons) == 1496: return 'inox'                    # les cadres des petites affiches
    if m == 'black rubber': return 'joint'
    if m == 'window top': return 'vitre'
    if m in ('window.001', 'trans glass', 'trans plastic') or m.endswith('_glass') or m.endswith('_glass.001'): return 'vitre_int'
    if m == 'dim glass': return 'depoli'
    if m in ('metal', 'metal.001', 'kim metal'): return 'inox'
    if m == 'kim metal.001': return 'seuil'
    if m in ('chair ivory', 'chair ivory.001'): return 'mur' if nom in ('Cube.063', 'Cube.162') else 'coque'
    if m in ('gray seat02', 'gray seat.001'): return 'coussin'
    if m in ('PINK', 'Material.002'): return 'prioritaire'
    if m == 'deep green':
        if nom in POIGNEES: return 'poignee'
        if deplace and n.x > 0.5: return 'cloison_cab'
        if c.x < X_ARRIERE - 0.20 and abs(n.x) > 0.5: return 'about'          # la face de l'about, dehors (ses normales vont où elles veulent)
        return 'cloison'
    if m in ('light gray', 'light gray plastic'): return 'plastique'
    if m == 'dark gray plastic': return 'plastique_sombre'
    if m in ('BLACK PLASTIC', 'dark', 'Dark gray rubber', 'mic', 'call button'): return 'noir'
    if m in ('red', 'red plastic'): return 'rouge'
    if m == 'white': return 'rampe'
    if m == 'door green light': return 'diode'
    if m == 'hole metal.001': return 'grille'
    if m == 'pass way': return 'tole'
    if 'extinguisher_01_body' in m: return 'extincteur'
    if 'extinguisher_01_paper' in m: return 'etiquette'
    if m == 'door pattern':
        d = sy * n.y
        return 'porte' if d > 0.3 or (d > -0.3 and abs(c.y) > 1.47) else 'porte_int'
    if m == 'FLOOR CENTER': return 'sol'
    if m in ('FLOOR CENTER.001 side', 'floor side'): return 'sol_bord' if c.z < 0 else 'plafond'
    if m == '-':                                                     # sans matériau : par l'objet
        if nom in ('Cube.029', 'Cube.046'): return 'grille'
        if nom in ('Cube.041', 'Cube.054', 'Cube.107', 'Cube.114', 'Cube.121', 'Cube.135'): return 'plastique'
        if nom in ('Cube.037', 'Cube.158', 'Cylinder.009', 'Cylinder.038'): return 'tole'
        if nom.startswith(('Cube.022', 'Cube.024', 'Cube.025', 'Cube.026', 'Cube.027')): return 'plafond'
        if nom.startswith(('side wall clamp',)): return 'mur'
        return 'inox'
    # le blanc d'origine : dehors, la caisse et le toit ; dedans, les murs et le plafond
    if abs(c.y) >= 1.445 and sy * n.y > 0.3: return 'caisse'
    if abs(c.y) > 1.455: return 'caisse'
    if c.z > 1.31 and n.z > 0.5: return 'toit'
    if c.z >= 0.66: return 'voussure' if abs(c.y) > 0.95 else 'plafond'    # au-dessus des vitres : la voussure des affiches, le plafond
    return 'mur'

def uv_a_plat(bm, faces, vers):
    """Refait les UV d'une plaque imprimée : à plat sur son plan, à l'endroit vu du côté « vers » (la salle), 0..1."""
    uv = bm.loops.layers.uv.active or bm.loops.layers.uv.new('UVMap')
    n = sum((f.normal for f in faces), Vector()).normalized()
    if n.dot(vers) < 0:
        bmesh.ops.reverse_faces(bm, faces=faces); n = -n
    haut = Vector((0, 0, 1)) - n * n.z
    if haut.length < 0.2: haut = Vector((1, 0, 0)) - n * n.x
    haut.normalize(); droite = haut.cross(n).normalized()
    pts = [v.co for f in faces for v in f.verts]
    u0 = min(p.dot(droite) for p in pts); u1 = max(p.dot(droite) for p in pts)
    v0 = min(p.dot(haut) for p in pts); v1 = max(p.dot(haut) for p in pts)
    for f in faces:
        for l in f.loops:
            l[uv].uv = ((l.vert.co.dot(droite) - u0) / max(u1 - u0, 1e-6), (l.vert.co.dot(haut) - v0) / max(v1 - v0, 1e-6))
    return u1 - u0, v1 - v0

Y_ABOUT = X_BOUT + NEZ - (X_FOND + (COUPE[1] - COUPE[0]))                       # l'about, dans le repère de la voiture
REPERE = Matrix(((0, SX, 0, 0), (-1, 0, 0, X_BOUT + NEZ), (0, 0, 1, -Z_SOL + 0.04), (0, 0, 0, 1)))   # FBX → voiture
plaques = collections.defaultdict(list); n_pub = [0]
compte = collections.Counter()

def iles(bm, cls):
    """Les plaques d'un objet : par classe, ses îles de faces liées par leurs sommets."""
    out = []
    for k in sorted({v for v in cls.values() if v.startswith('t_')}):
        reste = {f for f in bm.faces if cls[f.index] == k}
        while reste:
            f0 = reste.pop(); ile = [f0]; pile = [f0]
            while pile:
                f = pile.pop()
                for v in f.verts:
                    for g in v.link_faces:
                        if g in reste: reste.remove(g); ile.append(g); pile.append(g)
            out.append((k, ile))
    return out

def ajoute(groupe, bm, o, deplace=False):
    """Classe les faces, refait les plaques, passe au repère de la voiture et range le maillage dans son groupe."""
    mats = [m.name if m else '-' for m in o.data.materials] or ['-']
    bm.faces.index_update(); bm.faces.ensure_lookup_table()
    cls = {}
    for f in bm.faces:
        m = mats[f.material_index] if f.material_index < len(mats) else '-'
        k = classe(m, o, f.calc_center_median(), f.normal, deplace)
        if k == 't_pub': n_pub[0] += 1; k = f't_pub{(n_pub[0] - 1) % 4 + 1}'
        cls[f.index] = k
    bm.transform(REPERE); bm.normal_update()
    for f in bm.faces: f.material_index = CLASSES.index(cls[f.index]); compte[cls[f.index]] += 1
    # les plaques : une île par classe et par objet, vue de la salle
    milieu = Vector((0, 7.5, 1.2))
    for k, fs in iles(bm, cls):
        c = sum((f.calc_center_median() for f in fs), Vector()) / len(fs)
        n = sum((f.normal for f in fs), Vector())
        if abs(n.x) >= abs(n.y): vers = Vector((-1 if c.x > 0 else 1, 0, 0))
        else: vers = Vector((0, -1 if c.y > milieu.y else 1, 0))
        if groupe == 'passage':                                     # dans l'intercirculation : vus du passage ; sur l'about, de la salle
            vers = Vector((-1 if c.x > 0 else 1, 0, 0)) if abs(n.x) >= abs(n.y) else Vector((0, -1 if c.y < Y_ABOUT else 1, 0))
        w, h = uv_a_plat(bm, fs, vers)
        plaques[k].append((round(w, 3), round(h, 3)))
    if bm.loops.layers.uv.active is None: bm.loops.layers.uv.new('UVMap')
    me = bpy.data.meshes.new('tmp'); bm.to_mesh(me); bm.free()
    if me.uv_layers: me.uv_layers[0].name = 'UVMap'
    dest[groupe].append(me)

bout_mur = []
for o, lo, hi in gardes:
    nom = o.name
    if hi.x > 4.90: continue                                                        # l'intercirculation du bout +x
    if lo.x >= 4.50:                                                                # la cloison du bout : elle recule
        bm = bm_monde(o, Matrix.Translation((X_CLOISON - X_MUR, 0, 0)))
        for ax, val, moins in ((1, 1.44, True), (1, -1.44, False), (2, 1.30, True)): couper_axe(bm, ax, val, moins)
        if not bm.faces: bm.free(); continue
        if nom == 'Cube.008': bout_mur.append(bm.copy())
        ajoute('caisse', bm, o, deplace=True); continue
    if lo.x >= 3.18 and hi.x <= 4.62 and nom not in FENETRE_BOUT: continue          # la banquette de bout et son coin
    if (hi.x < X_ARRIERE + 0.02 and not nom.startswith('reserved wall|')) or nom.startswith(('reserved wall|no no', 'reserved wall|corridor')):
        bm = bm_monde(o); travee(bm); ajoute('passage', bm, o); continue            # l'intercirculation du bout −x
    if nom in POIGNEES: continue
    bm = bm_monde(o)
    if lo.x < X_FOND: couper(bm, X_FOND, False)                                     # rien ne dépasse de l'about
    if nom.startswith('reserved wall|Cube.008'):                                   # la cloison de l'about : dans la peau
        for ax, val, moins in ((1, 1.44, True), (1, -1.44, False), (2, 1.30, True)): couper_axe(bm, ax, val, moins)
    if lo.x < X_CLOISON < hi.x and nom not in PLEIN and nom not in FENETRE_BOUT: couper(bm, X_CLOISON, True)
    if max(-lo.y, hi.y) > PEAU_IN and not dehors(o):                               # rien du dedans ne perce la peau
        for ax, val, moins in ((1, PEAU_IN, True), (1, -PEAU_IN, False)): couper_axe(bm, ax, val, moins)
    if not bm.faces: bm.free(); continue
    travee(bm)
    if not bm.faces: bm.free(); continue
    groupe = 'caisse'
    ajoute(groupe, bm, o)
    if nom in SEUILS:                                                               # le seuil, recopié sur l'autre face
        bm = bm_monde(o, Matrix.Scale(-1, 4, (0, 1, 0))); travee(bm)
        if bm.faces: ajoute('caisse', bm, o)

# la peau de l'about : la cloison du bout −x dépasse la peau de 0,24 m ; on prolonge les flancs et le toit jusqu'à elle
me = bpy.data.meshes.new('rallonge')
P = [(X_FOND, 1.45, Z_SOL), (X_ARRIERE, 1.45, Z_SOL), (X_ARRIERE, 1.45, 1.316), (X_FOND, 1.45, 1.316),
     (X_FOND, -1.45, Z_SOL), (X_ARRIERE, -1.45, Z_SOL), (X_ARRIERE, -1.45, 1.316), (X_FOND, -1.45, 1.316)]
me.from_pydata(P, [], [(0, 3, 2, 1), (4, 5, 6, 7), (3, 7, 6, 2)])                # les normales dehors : la caisse, le toit; me.materials.append(bpy.data.materials['basic white'])
rallonge = bpy.data.objects.new('rallonge', me); bpy.context.scene.collection.objects.link(rallonge)
bm = bm_monde(rallonge); travee(bm); ajoute('caisse', bm, rallonge)

# les poignées : la travée A (la leur, +y), son miroir, et la travée B (de l'autre côté de la coupe), ses deux faces
src = {o.name: o for o, lo, hi in gardes}
for nom in sorted(POIGNEES):
    o = src.get(nom)
    if not o: continue
    legere = allege(o)
    for dx in (0.0, BAIE_B):
        for miroir in (False, True):
            bm = legere.copy()
            T = Matrix.Translation((dx, 0, 0)) @ (Matrix.Scale(-1, 4, (0, 1, 0)) if miroir else Matrix.Identity(4))
            bm.transform(T)
            if miroir: bmesh.ops.reverse_faces(bm, faces=bm.faces)
            bm.normal_update(); travee(bm)
            if bm.faces: ajoute('caisse', bm, o)
            else: bm.free()
    legere.free()

# ── la porte de la cloison de la cabine : l'ouverture, cherchée par des rayons au travers de la cloison ──
ouverture = None
if bout_mur:
    bm = bout_mur[0]; bm.transform(REPERE)
    bvh = BVHTree.FromBMesh(bm)
    libres = [(x / 100, z / 100) for x in range(-90, 91, 2) for z in range(10, 240, 2)
              if bvh.ray_cast(Vector((x / 100, 0.5, z / 100)), Vector((0, 1, 0)), 3.0)[0] is None]
    if libres:
        xs = [p[0] for p in libres if abs(p[0]) < 0.9 and 1.0 < p[1] < 1.6]; zs = [p[1] for p in libres if abs(p[0]) < 0.3]
        ouverture = dict(x0=min(xs), x1=max(xs), z0=min(zs), z1=max(zs))
    ys = [v.co.y for v in bm.verts]; cloison = dict(y_cabine=min(ys), y_salle=max(ys)); bm.free()
print('la porte de la cloison :', ouverture, cloison)

# ── les maillages de sortie ──
mats_cl = {k: (bpy.data.materials.get('k_' + k) or bpy.data.materials.new('k_' + k)) for k in CLASSES}
def fusion(nom, mes):
    bm = bmesh.new(); bm.loops.layers.uv.new('UVMap')
    for me in mes: bm.from_mesh(me); bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    for k in CLASSES: me.materials.append(mats_cl[k])
    return me

def separe_verres(mes):
    """Les faces de verre vont dans un maillage à part (les vitres : un objet sans ombre dans la scène)."""
    opaques, verres = [], []
    iv = {CLASSES.index(k) for k in VERRES}
    for me in mes:
        bm = bmesh.new(); bm.from_mesh(me)
        a = bm.copy(); b = bm.copy(); bm.free()
        bmesh.ops.delete(a, geom=[f for f in a.faces if f.material_index in iv], context='FACES')
        bmesh.ops.delete(b, geom=[f for f in b.faces if f.material_index not in iv], context='FACES')
        for x, lst in ((a, opaques), (b, verres)):
            bmesh.ops.delete(x, geom=[v for v in x.verts if not v.link_faces], context='VERTS')
            if x.faces:
                m2 = bpy.data.meshes.new('tmp'); x.to_mesh(m2); lst.append(m2)
            x.free()
        bpy.data.meshes.remove(me)
    return opaques, verres

op, ve = separe_verres(dest['caisse'])
caisse = fusion('coreen_caisse', op); vitres = fusion('coreen_vitres', ve); passage = fusion('coreen_passage', dest['passage'])
for me in (caisse, vitres, passage): me.use_fake_user = True

# ── les mesures, pour quai_rame.py et les faces ──
V = [v.co for v in caisse.vertices]
L = max(v.y for v in V)
def portes():
    cs = (2.40, -2.395, -11.92 - (COUPE[0] - COUPE[1]))
    return [round(X_BOUT + NEZ - c, 3) for c in cs]
mes = dict(L=round(L, 3), nez=NEZ, portes=portes(), peau=round(1.449 * SX, 3), cadres=round(1.509 * SX, 3),
           portes_dehors=round(1.50 * SX, 3), sol=round(0.04, 3), toit=round(1.316 - Z_SOL + 0.04, 3),
           haut=round(max(v.z for v in V), 3), fenetres=[round(-0.254 - Z_SOL + 0.04, 3), round(0.566 - Z_SOL + 0.04, 3)],
           cloison=cloison, ouverture=ouverture, passage=round(X_FOND - (-15.16), 3),
           plaques={k: v for k, v in sorted(plaques.items())})
json.dump(mes, open(MESURES, 'w'), indent=1, ensure_ascii=False)
print('classes', dict(compte))
print('mesures', json.dumps({k: v for k, v in mes.items() if k != 'plaques'}))
print('plaques', {k: v[:2] for k, v in plaques.items()})
print('faces : caisse', len(caisse.polygons), '; vitres', len(vitres.polygons), '; passage', len(passage.polygons))

for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
bpy.data.libraries.write(SORTIE, {caisse, vitres, passage}, fake_user=True)
print('écrit', SORTIE, os.path.getsize(SORTIE) // 1024, 'Ko')
