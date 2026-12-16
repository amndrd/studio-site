# La ville, le kit : la rame du quai (scène 5, élément 7). Deux voitures de 14 m (33,4 m de quai), de la voiture de tête de la
# station de Sketchfab « Abandoned Metro Station - Backrooms Subway » (PropShop™, CC BY), préparée par prepare_rame.py : ses deux
# faces aux portes fermées, une travée en moins, ses faces rangées par classe. Ici, chaque classe reçoit la matière d'une livrée,
# et le reste est à nous : les bogies à nos rails (1,435 m, des roues de 86 cm, les frotteurs du troisième rail), les coffres
# sous la caisse, le chasse-pierres et l'attelage de la cabine, le soufflet entre les voitures, la girouette (Kazemori), l'insigne
# de la ligne, les phares (de vraies lampes, dans la brume), les feux rouges de queue, les rampes du plafond et la lumière de
# l'intérieur, qui sort par les vitres.
#   A  inox et bande verte : l'inox brossé, la bande de la ligne Hotaru sous les vitres et un filet au-dessus, la face avant en
#      inox, son masque noir autour des vitres ; des banquettes vertes ;
#   B  Tokyo : le bas de caisse vert de la ligne jusqu'aux vitres, un filet blanc, l'inox au-dessus ; la face avant noire
#      jusqu'au bas des phares ; des banquettes bleues, un plancher gris ;
#   C  Hong Kong : l'inox, une bande rouge sous les vitres bordée de blanc, les portes peintes du vert de la ligne ; la face
#      avant rouge sous un masque noir ; des banquettes d'inox.
# Le repère d'une voiture : x en travers (0 au milieu), y le long (0 au nez), z au-dessus du quai. La rame va vers −y (vers
# l'escalier) : la voiture de tête a son nez vers −y, la seconde est retournée.
# usage : import quai_rame ; quai_rame.rame('A'|'B'|'C', coll, g, nez=2.6) ; quai_rame.placer(nez)
import bpy, bmesh, math, os
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
import climatiseurs as cl, armoire as ar
from armoire import G4

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'modeles', 'sketchfab', '22-station-metro-abandonnee'))
VOITURE = os.path.join(D, 'voiture.glb')
TEXTURES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'quai_rame'))
RAMES = ('A', 'B', 'C')
ENTRE = 0.62                      # entre les abouts des deux voitures (le soufflet)
ARRET = 2.6                       # à l'arrêt : le nez à 2,6 m du bout du quai, côté escalier
RAIL = -1.10                      # le haut du rail, sous le quai (quai.QUAI_RAIL)
R_ROUE = 0.43
VOIE = 0.75                       # l'axe des rails, de part et d'autre de l'axe de la voie
X3 = 1.30                         # le troisième rail (quai.X3), côté mur d'en face
VERT = (0.027, 0.258, 0.155)      # le vert de la ligne Hotaru (#2E8B6E)
INOX = (0.60, 0.62, 0.64)
FROID = (0.90, 0.96, 1.00)        # les rampes de l'intérieur

def mt(nom, couleur, rough=0.5, metal=0.0, emit=0.0, sale=None, coulures=0.0):
    return cl.materiau('rame_' + nom, couleur, rough, metal, emit, sale=sale, coulures=coulures)

def livree(nom, base, bandes, rough=0.32, metal=0.75, sale=None, coulures=0.0, axe='z'):
    """La caisse : la couleur de fond, et des bandes (z0, z1, couleur) le long de la caisse, peintes par la hauteur (le repère de
    l'objet) ; la crasse par-dessus."""
    m = mt(nom, base, rough, metal, sale=sale, coulures=coulures)
    if not bandes or m.get('bandes'): return m
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    premier = [n for n in nt.nodes if n.type == 'MIX' and n.data_type == 'RGBA' and not n.inputs[6].is_linked]
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    rgb = nt.nodes.new('ShaderNodeRGB'); rgb.outputs[0].default_value = (*base, 1); src = rgb.outputs[0]
    for z0, z1, c in bandes:
        a = nt.nodes.new('ShaderNodeMath'); a.operation = 'GREATER_THAN'; nt.links.new(sp.outputs[axe.upper()], a.inputs[0]); a.inputs[1].default_value = z0
        bb = nt.nodes.new('ShaderNodeMath'); bb.operation = 'LESS_THAN'; nt.links.new(sp.outputs[axe.upper()], bb.inputs[0]); bb.inputs[1].default_value = z1
        f = nt.nodes.new('ShaderNodeMath'); f.operation = 'MULTIPLY'; nt.links.new(a.outputs[0], f.inputs[0]); nt.links.new(bb.outputs[0], f.inputs[1])
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(f.outputs[0], mx.inputs['Factor'])
        nt.links.new(src, mx.inputs[6]); mx.inputs[7].default_value = (*c, 1); src = mx.outputs[2]
    nt.links.new(src, premier[0].inputs[6] if premier else b.inputs['Base Color'])
    m['bandes'] = 1; return m

def imp(var, face, couleur, emit=0.0):
    avant, ar.TEXTURES = ar.TEXTURES, TEXTURES
    try: return ar.imprime(f'rame_{var}_{face}', var, face, couleur, 0.4, 0.0, emit=emit)
    finally: ar.TEXTURES = avant

def emission(nom, couleur, force):
    m = mt(nom, couleur, 0.3, emit=force); return m

def vitre():
    """Les vitres de la caisse : un verre mince, à peine teinté, qui reflète (le verre du modèle, épais et réfractant, cachait
    l'intérieur éclairé)."""
    m = mt('vitre', (0.03, 0.04, 0.04), 0.04)
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Alpha'].default_value = 0.16
    try: m.surface_render_method = 'BLENDED'
    except Exception: m.blend_method = 'BLEND'
    return m

def mats(var):
    """Les matières de chaque classe (prepare_rame.CLASSES), et celles de nos pièces."""
    sale = ((0.30, 0.30, 0.29), 0.25)
    noir = (0.018, 0.018, 0.02)
    if var == 'A':
        caisse = livree('A_caisse', INOX, [(0.985, 1.105, VERT), (2.175, 2.225, VERT)], sale=sale)
        porte = caisse
        avant = livree('A_avant', INOX, [(0.985, 1.105, VERT), (1.24, 2.56, noir)], sale=sale, axe='z')
        siege = mt('A_siege', (0.05, 0.30, 0.17), 0.85); sol = mt('A_sol', (0.36, 0.34, 0.30), 0.7, sale=((0.2, 0.19, 0.17), 0.4))
    elif var == 'B':
        caisse = livree('B_caisse', INOX, [(-0.40, 1.07, VERT), (1.07, 1.115, (0.90, 0.92, 0.92))], sale=sale)
        porte = livree('B_porte', INOX, [(-0.40, 1.07, VERT), (1.07, 1.115, (0.90, 0.92, 0.92))], sale=sale)
        avant = livree('B_avant', noir, [(-0.40, 0.30, VERT), (0.30, 0.345, (0.90, 0.92, 0.92))], rough=0.25, metal=0.0, sale=sale)
        siege = mt('B_siege', (0.04, 0.10, 0.36), 0.85); sol = mt('B_sol', (0.28, 0.29, 0.30), 0.7, sale=((0.17, 0.17, 0.17), 0.4))
    else:
        rouge = (0.50, 0.02, 0.025); blanc = (0.88, 0.89, 0.88)
        caisse = livree('C_caisse', INOX, [(0.93, 0.96, blanc), (0.96, 1.10, rouge), (1.10, 1.13, blanc)], sale=sale)
        porte = livree('C_porte', VERT, [], rough=0.4, metal=0.0, sale=sale)
        avant = livree('C_avant', rouge, [(1.24, 2.56, noir), (0.93, 0.96, blanc), (1.10, 1.13, blanc)], rough=0.3, metal=0.0, sale=sale)
        siege = mt('C_siege', (0.62, 0.63, 0.64), 0.28, metal=0.9); sol = mt('C_sol', (0.30, 0.31, 0.31), 0.7, sale=((0.18, 0.18, 0.18), 0.4))
    m = dict(caisse=caisse, porte=porte, avant=avant, siege=siege, sol=sol,
             toit=mt('toit', (0.20, 0.20, 0.21), 0.8, sale=((0.08, 0.08, 0.07), 0.5)),
             vitre_avant=mt('vitre_avant', (0.015, 0.018, 0.02), 0.06),
             phare=emission('phare', (1.0, 0.93, 0.80), 25.0),
             girouette=mt('girouette_boite', (0.03, 0.03, 0.03), 0.4),
             arriere=mt('about', (0.32, 0.33, 0.34), 0.45, metal=0.6, sale=((0.15, 0.15, 0.14), 0.5)),
             dessous=mt('dessous', (0.05, 0.05, 0.05), 0.8, sale=((0.10, 0.08, 0.06), 0.5)),
             plafond=mt('plafond', (0.86, 0.87, 0.86), 0.5), mur=mt('mur', (0.80, 0.79, 0.74), 0.45),
             vitre=vitre(), noir=mt('noir', noir, 0.6),
             # nos pièces
             bogie=mt('bogie', (0.06, 0.06, 0.06), 0.7, sale=((0.13, 0.09, 0.06), 0.6)),
             roue=mt('roue', (0.20, 0.19, 0.18), 0.45, metal=0.7, sale=((0.16, 0.10, 0.06), 0.5)),
             coffre=mt('coffre', (0.07, 0.07, 0.075), 0.7, sale=((0.12, 0.10, 0.08), 0.5)),
             soufflet=mt('soufflet', (0.035, 0.035, 0.035), 0.8),
             bois=mt('frotteur', (0.20, 0.14, 0.08), 0.8),
             rampe=emission('rampe', FROID, 9.0),
             queue=emission('queue', (1.0, 0.05, 0.03), 6.0))
    m['girouette_led'] = imp(var, 'girouette', (0.02, 0.02, 0.02), emit=3.0)
    m['girouette_flanc'] = imp(var, 'girouette_flanc', (0.02, 0.02, 0.02), emit=3.0)
    m['insigne'] = imp(var, 'insigne', (0.9, 0.9, 0.9)); m['numero'] = imp(var, 'numero', INOX)
    return m

# ── la voiture préparée : importée une fois, partagée par les deux voitures ──
_CACHE = {}
def charger():
    if 'corps' in _CACHE: return _CACHE
    o0 = set(bpy.data.objects); m0 = set(bpy.data.materials)
    bpy.ops.import_scene.gltf(filepath=VOITURE)
    neufs = [o for o in bpy.data.objects if o not in o0]
    for o in neufs:
        o.data.transform(o.matrix_world); o.matrix_world = Matrix.Identity(4)
    corps = next(o.data for o in neufs if o.name.startswith('voiture') and 'vitres' not in o.name)
    vitres = next(o.data for o in neufs if 'vitres' in o.name)
    for o in neufs: bpy.data.objects.remove(o, do_unlink=True)
    classes = [mm.name.split('.')[0] for mm in corps.materials]
    for mm in set(bpy.data.materials) - m0:
        if mm.users == 0: bpy.data.materials.remove(mm)
    # quelques mesures, prises par des rayons lancés sur la caisse
    L = max(v.co.y for v in corps.vertices)
    bvh = BVHTree.FromPolygons([v.co for v in corps.vertices], [tuple(p.vertices) for p in corps.polygons])
    def touche(o, d, coord, pts):
        h = [bvh.ray_cast(Vector(o(*q)), Vector(d)) for q in pts]
        return [x[0][coord] for x in h if x[0] is not None]
    def devant(x0, x1, z0, z1):                       # le y de la face avant sur un rectangle (le plus en avant)
        return min(touche(lambda x, z: (x, -2.0, z), (0, 1, 0), 1, [(x0 + (x1 - x0) * i / 4, z0 + (z1 - z0) * j / 4) for i in range(5) for j in range(5)]))
    def flanc(y0, y1, z0, z1):                        # le |x| du flanc sur un rectangle (le plus en dehors)
        return max(touche(lambda y, z: (3.0, y, z), (-1, 0, 0), 0, [(y0 + (y1 - y0) * i / 4, z0 + (z1 - z0) * j / 4) for i in range(5) for j in range(5)]))
    gir = [corps.vertices[i].co for p in corps.polygons if classes[p.material_index] == 'girouette' for i in p.vertices]
    gx = max(abs(v.x) for v in gir); gz0 = min(v.z for v in gir); gz1 = max(v.z for v in gir)
    zp = min(touche(lambda x, y: (x, y, 1.5), (0, 0, 1), 2, [(sx * 0.55, 2.0 + k * 1.0) for sx in (-1, 1) for k in range(int(L - 3))]))
    _CACHE.update(corps=corps, vitres=vitres, classes=classes, L=L, z_plafond=zp, devant=devant, flanc=flanc,
                  girouette=(gx, gz0, gz1, devant(-gx + 0.05, gx - 0.05, gz0 + 0.03, gz1 - 0.03)),
                  z_bas=min(v.co.z for v in corps.vertices))
    print('rame : voiture de', round(L, 2), 'm ; plafond à', round(zp, 3), '; girouette', [round(c, 3) for c in _CACHE['girouette']],
          '; bas de caisse à', round(_CACHE['z_bas'], 3))
    return _CACHE

# ── nos pièces, dans le repère d'une voiture ──
def bogie(G, M, yb, tete):
    """Un bogie : quatre roues de 86 cm sur nos rails, les essieux, les boîtes et leurs ressorts, les longerons, la traverse,
    les coussins d'air sous la caisse, les cylindres de frein, les frotteurs du troisième rail (des deux côtés)."""
    zc = RAIL + R_ROUE + 0.001
    for s in (-1, 1):
        ya = yb + s * 1.05
        G.cyl(M['roue'], (-0.83, ya, zc), (0.83, ya, zc), 0.075, 16)                                          # l'essieu
        for sx in (-1, 1):
            G.anneau(M['roue'], (0, ya, zc), (1, 0, 0), 0.076, R_ROUE, sx * 0.687, sx * 0.817, n=36)          # la roue, sa table
            G.anneau(M['roue'], (0, ya, zc), (1, 0, 0), 0.076, R_ROUE + 0.025, sx * 0.662, sx * 0.687, n=36)   # le boudin, dedans
            G.boite(M['bogie'], sx * 0.89 - 0.06, sx * 0.89 + 0.06, ya - 0.15, ya + 0.15, zc - 0.13, zc + 0.12)   # la boîte d'essieu
            G.cyl(M['bogie'], (sx * 0.89, ya, zc + 0.12), (sx * 0.89, ya, zc + 0.27), 0.085, 12)              # son ressort
            G.boite(M['bogie'], sx * 0.51 - 0.07, sx * 0.51 + 0.07, ya - s * 0.40 - 0.12, ya - s * 0.40 + 0.12, zc - 0.05, zc + 0.12)  # le frein
            if s > 0:                                                                                         # le frotteur : son bras, sa semelle
                G.boite(M['bois'], sx * 0.99 - 0.03, sx * 0.99 + 0.03, ya + 0.30, ya + 0.38, RAIL + 0.087, zc - 0.05)
                xa, xb = sorted((sx * 0.96, sx * 1.36))
                G.boite(M['bogie'], xa, xb, ya + 0.22, ya + 0.46, RAIL + 0.075, RAIL + 0.087)
    for sx in (-1, 1):
        G.boite(M['bogie'], sx * 0.89 - 0.07, sx * 0.89 + 0.07, yb - 1.30, yb + 1.30, zc + 0.27, zc + 0.43)          # le longeron
        G.cyl(M['bogie'], (sx * 0.95, yb, zc + 0.43), (sx * 0.95, yb, -0.09), 0.21, 18)                          # le coussin d'air
    G.boite(M['bogie'], -0.86, 0.86, yb - 0.17, yb + 0.17, zc + 0.20, zc + 0.40)                                 # la traverse

def dessous(G, M, L):
    """Sous la caisse : les coffres entre les bogies ; à la cabine, le chasse-pierres (ouvert pour l'attelage) et l'attelage ; à
    l'about, l'attelage qui rejoint celui de l'autre voiture."""
    yb1, yb2 = 2.40, L - 2.20
    for y0, y1, lx, zb in ((yb1 + 1.75, yb1 + 3.25, 1.15, -0.62), (yb1 + 3.40, yb1 + 4.30, 0.95, -0.52), (yb1 + 4.45, yb2 - 3.20, 1.20, -0.66),
                           (yb2 - 3.05, yb2 - 1.75, 1.05, -0.55)):
        G.boite(M['coffre'], -lx, lx, y0, y1, zb, -0.085)
        for k in range(int((y1 - y0) / 0.45)):                                   # leurs ouïes, de chaque côté
            yy = y0 + 0.15 + k * 0.45
            for sx in (-1, 1): G.boite(M['noir'], sx * lx - 0.004, sx * lx + 0.004, yy, yy + 0.25, zb + 0.12, zb + 0.30)
    for yb in (yb1, yb2): bogie(G, M, yb, yb == yb1)
    for sx in (-1, 1):                                                            # le chasse-pierres, en V
        G.barre(M['dessous'], (sx * 1.30, 0.44, -0.55), (sx * 0.24, 0.25, -0.55), 0.70, 0.012, (0, 1, 0))
    G.boite(M['dessous'], -1.32, 1.32, 0.46, 0.95, -0.15, -0.085)                 # la traverse de tête
    G.boite(M['bogie'], -0.16, 0.16, -0.12, 0.30, -0.34, -0.12)                   # la tête d'attelage, sa tige
    G.boite(M['noir'], -0.10, 0.10, 0.30, 1.20, -0.30, -0.17)
    G.boite(M['bogie'], -0.12, 0.12, L - 0.80, L + ENTRE / 2 - 0.005, -0.32, -0.17)

def soufflet(G, M, y0, y1):
    """Le soufflet entre les deux voitures : ses plis de caoutchouc."""
    n = 7
    for k in range(n):
        a = y0 + (y1 - y0) * k / n; b = y0 + (y1 - y0) * (k + 1) / n; m_ = (a + b) / 2
        G.boite(M['soufflet'], -0.60, 0.60, a, m_, 0.02, 2.08)
        G.boite(M['soufflet'], -0.56, 0.56, m_, b, 0.06, 2.04)

def voiture(var, coll, M, C, nom, tete):
    """Une voiture : la caisse importée (ses classes reçoivent la livrée), ses vitres, et nos pièces ; un pivot à son nez."""
    pivot = bpy.data.objects.new(nom, None); coll.objects.link(pivot)
    corps = C['corps'].copy() if tete else C['corps']
    for i, k in enumerate(C['classes']):
        if k == 'phare' and not tete: corps.materials[i] = M['queue']               # la voiture de queue : les feux rouges
        else: corps.materials[i] = M[k]
    oc = bpy.data.objects.new(nom + '_caisse', corps); coll.objects.link(oc); oc.parent = pivot
    for i in range(len(C['vitres'].materials)): C['vitres'].materials[i] = M['vitre']
    ov = bpy.data.objects.new(nom + '_vitres', C['vitres']); coll.objects.link(ov); ov.parent = pivot; ov.visible_shadow = False
    G = G4(); L = C['L']
    dessous(G, M, L)
    # la lumière de l'intérieur : deux rampes au plafond, et leurs lampes
    zp = C['z_plafond']
    for sx in (-1, 1):
        G.boite(M['rampe'], sx * 0.55 - 0.06, sx * 0.55 + 0.06, 1.30, L - 0.50, zp - 0.030, zp - 0.004)
        d = bpy.data.lights.new(f'{nom}_rampe', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = 0.12, L - 1.9
        d.energy = 260.0; d.color = FROID
        o = bpy.data.objects.new(d.name, d); coll.objects.link(o); o.parent = pivot
        o.location = (sx * 0.55, (1.30 + L - 0.50) / 2, zp - 0.04)
        e = bpy.data.lights.new(f'{nom}_vitres', 'AREA'); e.shape = 'RECTANGLE'; e.size, e.size_y = 0.55, L - 2.6   # ce qui sort
        e.energy = 150.0; e.color = FROID                                                     # par les vitres, sur le quai
        o = bpy.data.objects.new(e.name, e); coll.objects.link(o); o.parent = pivot
        o.location = (sx * 1.10, (1.30 + L - 0.50) / 2, 1.60); o.rotation_euler = (0, math.radians(-sx * 60), 0)
    # les faces imprimées : la girouette, celles des flancs, l'insigne et le numéro sur la face avant
    F = _Faces()
    gx, gz0, gz1, yg = C['girouette']; yg -= 0.003; xg = gx - 0.05; zm = (gz0 + gz1) / 2; hg = min(gz1 - gz0 - 0.05, xg * 2 * 170 / 1100) / 2
    F.quad(M['girouette_led'], [(-xg, yg, zm - hg), (xg, yg, zm - hg), (xg, yg, zm + hg), (-xg, yg, zm + hg)])
    for y0, y1 in ((0.80, 1.29), (L - 0.95, L - 0.46)):
        xp = C['flanc'](y0, y1, 2.02, 2.11) + 0.002
        F.quad(M['girouette_flanc'], [(xp, y0, 2.005), (xp, y1, 2.005), (xp, y1, 2.125), (xp, y0, 2.125)])
        F.quad(M['girouette_flanc'], [(-xp, y1, 2.005), (-xp, y0, 2.005), (-xp, y0, 2.125), (-xp, y1, 2.125)])
    yn = C['devant'](0.55, 0.79, 0.80, 1.04) - 0.003
    F.quad(M['insigne'], [(0.55, yn, 0.80), (0.79, yn, 0.80), (0.79, yn, 1.04), (0.55, yn, 1.04)])
    yn = C['devant'](-0.86, -0.50, 0.86, 0.95) - 0.003
    F.quad(M['numero'], [(-0.86, yn, 0.86), (-0.50, yn, 0.86), (-0.50, yn, 0.95), (-0.86, yn, 0.95)])
    for o in G.objets(coll, nom, parent=pivot, biseau=0.004) + F.objets(coll, nom + '_face', parent=pivot): pass
    # les phares (la voiture de tête) ou les feux de queue : de vraies lampes, vers l'avant
    for sx in (-1, 1):
        if tete:
            d = bpy.data.lights.new(f'{nom}_phare', 'SPOT'); d.energy = 900.0; d.color = (1.0, 0.94, 0.82)
            d.spot_size = math.radians(34); d.spot_blend = 0.6; d.shadow_soft_size = 0.06
        else:
            d = bpy.data.lights.new(f'{nom}_feu', 'POINT'); d.energy = 6.0; d.color = (1.0, 0.08, 0.04); d.shadow_soft_size = 0.05
        o = bpy.data.objects.new(d.name, d); coll.objects.link(o); o.parent = pivot
        o.location = (sx * 0.98, C['devant'](sx * 0.96, sx * 1.0, 0.48, 0.52) - 0.04, 0.50); o.rotation_euler = (math.radians(90), 0, math.radians(180))   # le cône vers −y
    return pivot

class _Faces:
    def __init__(s): s.bm = {}; s.mat = {}
    def quad(s, m, pts):
        if m.name not in s.bm:
            b = bmesh.new(); b.loops.layers.uv.new('UVMap'); s.bm[m.name] = b; s.mat[m.name] = m
        bm = s.bm[m.name]; lay = bm.loops.layers.uv.active
        f = bm.faces.new([bm.verts.new(p) for p in pts])
        for l, t in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[lay].uv = t
    def objets(s, coll, prefixe, parent=None):
        out = []
        for nom, bm in s.bm.items():
            me = bpy.data.meshes.new(f'{prefixe}_{nom}'); bm.to_mesh(me); bm.free()
            o = bpy.data.objects.new(f'{prefixe}_{nom}', me); coll.objects.link(o); me.materials.append(s.mat[nom])
            if parent: o.parent = parent
            out.append(o)
        s.bm = {}; return out

_RAME = {}
def rame(var, coll, g, nez=ARRET):
    """La rame de deux voitures sur la voie du quai ; nez : la distance du bout du quai (côté escalier) au nez de la rame."""
    if not os.path.exists(VOITURE):
        print('rame : voiture.glb absente (lancer prepare_rame.py)'); return None
    C = charger(); M = mats(var); L = C['L']
    racine = bpy.data.objects.new('rame', None); coll.objects.link(racine)
    tete = voiture(var, coll, M, C, 'rame_tete', True); tete.parent = racine
    queue = voiture(var, coll, M, C, 'rame_queue', False); queue.parent = racine
    queue.location = (0, 2 * L + ENTRE, 0); queue.rotation_euler = (0, 0, math.pi)
    G = G4(); soufflet(G, M, L, L + ENTRE); G.objets(coll, 'rame_soufflet', parent=racine, biseau=0.0)
    racine.location = (g['XT'], g['Y_FIN'] + nez, g['Z'])
    for o in coll.all_objects:
        if o.name.startswith('rame'): o['abri'] = 1.0; o['reel'] = 1.0
    _RAME.update(racine=racine, g=g)
    print('rame', var, ': deux voitures de', round(L, 2), 'm, le nez à', round(nez, 2), 'm du bout du quai')
    return racine

def placer(nez):
    """Avance la rame : son nez à nez mètres du bout du quai (côté escalier)."""
    if _RAME: _RAME['racine'].location.y = _RAME['g']['Y_FIN'] + nez
