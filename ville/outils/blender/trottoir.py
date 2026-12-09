# La ville, le kit : le trottoir de l'entrée du métro (scène 1), en trois variantes. Le trottoir, l'entrée jusqu'à l'escalier, la
# bordure, et ce qui est posé dans le sol (avaloirs, bandes podotactiles, plaques).
# Dans la référence : de grandes dalles grises un peu brillantes (environ 60 cm), qui entrent sous l'auvent jusqu'aux portiques ;
# une bordure de pierre claire en éléments d'environ 90 cm ; deux fentes sombres au pied de la bordure, côté route (des avaloirs),
# l'une à gauche de l'entrée (x ≈ −2,7 à −2,2), l'autre à droite (x ≈ 3,4 à 4,1).
#   A  comme la référence : des dalles de granit gris 60 × 60, adoucies (un peu brillantes), joints fins ; la bordure de granit
#      clair en éléments de 90 cm, l'arête côté route arrondie ; deux avaloirs : la grille de fonte dans le caniveau, la bouche
#      ouverte dans la face de la bordure.
#   B  le trottoir de Tokyo : des pavés de béton 20 × 10 posés à joints décalés, gris mêlés de quelques beiges ; la bande de
#      guidage jaune (à barrettes) qui longe le trottoir et tourne vers l'entrée, les dalles d'éveil (à plots) au croisement et
#      devant les portiques ; la bordure de béton en blocs de 60 cm ; une plaque d'égout ronde et une plaque de câbles carrée,
#      aux marques inventées.
#   C  le vieux trottoir : des dalles de béton 30 × 30 fatiguées, des dalles remplacées plus claires, des dalles fendues, une
#      reprise au bitume ; la bordure de béton écornée ; un regard de fonte rectangulaire.
# Repère de la scène : x vers la droite, y vers la façade (y = 12), z vers le haut ; la route à z = 0, le trottoir à z = 0,15.
# usage : import trottoir ; trottoir.trottoir('A', coll, bordure=6.97, z=0.15, facade=12.0)
# Retenu le 09/12 : A, le granit comme la référence (le défaut de la scène), sans bande podotactile ; B et C restent dans le kit.
# Rendus du 09/12, en animé : ville/scenes/1-entree-du-metro/rendus/23-trottoir (metro-entree.py trottoir=A|B|C couches=oui,
# puis rendu_2d.py styles=1) ; la planche : pages/23-trottoir (ville/outils/page_trottoir.py).
import bpy, bmesh, math, os, random, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl                                           # le matériau sali

# les surfaces à paver : le trottoir devant les deux immeubles et l'entrée, puis le sol de l'entrée jusqu'à l'escalier
X0, X1 = -16.0, 18.0
ENTREE = (-2.92, 3.29, 16.0)                                        # x de l'entrée, y du haut de l'escalier
AVALOIRS = ((-2.72, -2.16), (3.40, 4.10))                           # x des deux avaloirs de la référence

# ── les matériaux : la couleur de chaque élément varie un peu (l'attribut « teinte », par face) ──
def _attr_mult(m):
    """Multiplie la couleur de base par l'attribut « teinte » de chaque face (avant la crasse : c'est le dessin, pas la saleté)."""
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'teinte'
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.0
    nt.links.new(at.outputs['Color'], mx.inputs[7])
    # la couleur de départ : le premier mélange de la chaîne (son entrée A), ou la couleur de base elle-même
    sock = b.inputs['Base Color']
    while sock.is_linked and sock.links[0].from_node.type == 'MIX':
        sock = sock.links[0].from_node.inputs[6]
    mx.inputs[6].default_value = tuple(sock.default_value)
    nt.links.new(mx.outputs[2], sock)
    return m

def _grain(m, echelle, force, clair=False):
    """Le grain de la pierre (granit, gravillons du béton) : de fines taches, mêlées à la couleur comme une crasse très fine."""
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = echelle; nz.inputs['Detail'].default_value = 2
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.55; mr.inputs['From Max'].default_value = 0.62
    mr.inputs['To Max'].default_value = force; nt.links.new(nz.outputs['Fac'], mr.inputs['Value'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(mr.outputs['Result'], mx.inputs['Factor'])
    src = b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].is_linked else None
    if src is not None: nt.links.new(src, mx.inputs[6])
    else: mx.inputs[6].default_value = tuple(b.inputs['Base Color'].default_value)
    mx.inputs[7].default_value = (0.9, 0.9, 0.88, 1) if clair else (0.06, 0.06, 0.065, 1)
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    return m

def mats(var):
    mt = cl.materiau
    M = dict(mortier=mt('tr_mortier', (0.09, 0.09, 0.09), 0.9),
             fonte=mt('tr_fonte', (0.15, 0.143, 0.135), 0.5, metal=0.3, sale=((0.1, 0.085, 0.07), 0.45), rouille=((0.22, 0.11, 0.05), 0.2)),
             fond=mt('tr_fond', (0.008, 0.008, 0.008), 1.0))
    if var == 'A':
        M['dalle'] = _grain(_attr_mult(mt('tr_A_granit', (0.40, 0.40, 0.41), 0.28, sale=((0.22, 0.21, 0.2), 0.3))), 160, 0.5)
        M['bordure'] = _grain(_attr_mult(mt('tr_A_bordure', (0.62, 0.61, 0.58), 0.45, sale=((0.3, 0.28, 0.25), 0.45), coulures=0.2)), 140, 0.45)
    elif var == 'B':
        M['dalle'] = _attr_mult(mt('tr_B_paves', (0.52, 0.52, 0.51), 0.6, sale=((0.25, 0.24, 0.22), 0.45)))
        M['bordure'] = _grain(_attr_mult(mt('tr_B_bordure', (0.6, 0.6, 0.58), 0.65, sale=((0.27, 0.26, 0.24), 0.55), coulures=0.35)), 90, 0.3)
        M['jaune'] = _attr_mult(mt('tr_B_jaune', (0.86, 0.62, 0.04), 0.5, sale=((0.4, 0.3, 0.1), 0.35)))
    else:
        M['dalle'] = _grain(_attr_mult(mt('tr_C_beton', (0.56, 0.555, 0.53), 0.7, sale=((0.2, 0.19, 0.17), 0.7), coulures=0.25)), 70, 0.35)
        M['bordure'] = _grain(_attr_mult(mt('tr_C_bordure', (0.58, 0.575, 0.55), 0.7, sale=((0.22, 0.21, 0.19), 0.7), coulures=0.5)), 70, 0.3)
        M['bitume'] = _grain(mt('tr_C_bitume', (0.085, 0.085, 0.088), 0.8, sale=((0.16, 0.15, 0.14), 0.35)), 320, 0.22, clair=True)
        M['tache'] = _attr_mult(mt('tr_C_gomme', (0.16, 0.155, 0.15), 0.6))
    return M

# ── la géométrie : un maillage par matériau, chaque élément garde sa teinte ──
class Sol:
    def __init__(s): s.bm, s.t = {}, {}
    def _b(s, m):
        if m.name not in s.bm:
            s.bm[m.name] = (bmesh.new(), m)
        return s.bm[m.name][0]
    def _teinte(s, bm, faces, t):
        lay = bm.loops.layers.float_color.get('teinte') or bm.loops.layers.float_color.new('teinte')   # (par coin, la même
        for f in faces:                                                                                # pour toute la face)
            for l in f.loops: l[lay] = (t[0], t[1], t[2], 1.0)
    def pave(s, m, pts, z0, z1, ch, t=(1, 1, 1), pente=(0.0, 0.0)):
        """Un élément de sol : le contour (x, y) extrudé de z0 à z1, le dessus chanfreiné de ch ; pente : (dz/dx, dz/dy) du dessus
        (une dalle qui a bougé)."""
        bm = s._b(m); c = Vector((sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)))
        def zz(p, z): return z + (p[0] - c.x) * pente[0] + (p[1] - c.y) * pente[1] if z == z1 else z
        def rentre(p, d):
            v = Vector(p) - c; return (c + v * max(0.0, (v.length - d * 1.41) / max(v.length, 1e-6))) if ch else Vector(p)
        bas = [bm.verts.new((p[0], p[1], z0)) for p in pts]
        mi = [bm.verts.new((p[0], p[1], zz(p, z1) - ch)) for p in pts]
        if ch:
            hi = [bm.verts.new((*rentre(p, ch), zz(p, z1))) for p in pts]
        fs = [bm.faces.new(bas[::-1])]
        n = len(pts)
        for i in range(n):
            j = (i + 1) % n; fs.append(bm.faces.new((bas[i], bas[j], mi[j], mi[i])))
            if ch: fs.append(bm.faces.new((mi[i], mi[j], hi[j], hi[i])))
        fs.append(bm.faces.new(hi if ch else mi))
        s._teinte(bm, fs, t)
        return fs
    def rect(s, m, x0, x1, y0, y1, z0, z1, ch=0.0, t=(1, 1, 1), pente=(0.0, 0.0)):
        return s.pave(m, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1, ch, t, pente)
    def cyl(s, m, x, y, r, z0, z1, n=10, t=(1, 1, 1)):
        return s.pave(m, [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n)) for k in range(n)], z0, z1, 0.0, t)
    def objets(s, coll, prefixe):
        out = []
        for nom, (bm, m) in s.bm.items():
            me = bpy.data.meshes.new(f'{prefixe}_{nom}'); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            bm.to_mesh(me); bm.free(); me.materials.append(m)
            o = bpy.data.objects.new(f'{prefixe}_{nom}', me); coll.objects.link(o); out.append(o)
        return out

def _var(rng, k, base=(1, 1, 1)):
    v = 1 + rng.uniform(-k, k); h = rng.uniform(-k, k) * 0.35
    return (base[0] * v * (1 + h), base[1] * v, base[2] * v * (1 - h))

# ── les dessins de pose ──
def _zones(bordure, facade):
    """Les rectangles à paver (x0, x1, y0, y1) : le trottoir, puis l'entrée."""
    yb = bordure + 0.18
    return [(X0, X1, yb, facade), (ENTREE[0], ENTREE[1], facade, ENTREE[2])]

def _moins(r, exclus):
    """Les morceaux du rectangle r (x0, x1, y0, y1) hors des rectangles exclus (une bande podotactile, une plaque, une reprise)."""
    morceaux = [r]
    for e in exclus:
        suite = []
        for (a0, a1, b0, b1) in morceaux:
            if e[0] >= a1 or e[1] <= a0 or e[2] >= b1 or e[3] <= b0: suite.append((a0, a1, b0, b1)); continue
            if e[0] > a0: suite.append((a0, e[0], b0, b1))
            if e[1] < a1: suite.append((e[1], a1, b0, b1))
            c0, c1 = max(a0, e[0]), min(a1, e[1])
            if e[2] > b0: suite.append((c0, c1, b0, e[2]))
            if e[3] < b1: suite.append((c0, c1, e[3], b1))
        morceaux = suite
    return [q for q in morceaux if q[1] - q[0] > 0.012 and q[3] - q[2] > 0.012]

def _dans(cell, zones):
    """La part d'une case de la grille dans les zones à paver ; deux parts l'une au-dessus de l'autre, de même largeur, n'en font
    qu'une (une dalle qui passe du trottoir à l'entrée reste entière)."""
    parts = []
    for (zx0, zx1, zy0, zy1) in zones:
        q = (max(cell[0], zx0), min(cell[1], zx1), max(cell[2], zy0), min(cell[3], zy1))
        if q[1] - q[0] > 0.012 and q[3] - q[2] > 0.012: parts.append(q)
    parts.sort(key=lambda q: q[2])
    for i in range(len(parts) - 1, 0, -1):
        a, b = parts[i - 1], parts[i]
        if abs(a[0] - b[0]) < 1e-6 and abs(a[1] - b[1]) < 1e-6 and abs(a[3] - b[2]) < 1e-6:
            parts[i - 1] = (a[0], a[1], a[2], b[3]); del parts[i]
    return parts

def _grille(G, m, zones, pas_x, pas_y, joint, z, ep, ch, rng, k, decale=0.0, exclus=(), special=None):
    """Pose une seule grille d'éléments pas_x × pas_y sur toutes les zones (les joints du trottoir continuent dans l'entrée),
    décalée d'une rangée à l'autre de `decale` × pas_x ; chaque élément est coupé au bord des zones et autour des exclus.
    special(x0, x1, y0, y1, rng) → None ou (matériau, teinte, pente) pour un élément différent ; matériau None : pas d'élément."""
    gx, gy = X0, zones[0][2]
    ymax = max(zn[3] for zn in zones); xmin = min(zn[0] for zn in zones); xmax = max(zn[1] for zn in zones)
    j = 0
    while gy + j * pas_y < ymax - 1e-6:
        y0, y1 = gy + j * pas_y, gy + (j + 1) * pas_y; off = (j * decale % 1.0) * pas_x
        i = math.floor((xmin - gx + off) / pas_x)
        while gx - off + i * pas_x < xmax - 1e-6:
            x0 = gx - off + i * pas_x; i += 1
            parts = _dans((x0, x0 + pas_x, y0, y1), zones)
            if not parts: continue
            sp = special(*parts[0], rng) if special else None
            mm, t, pente = sp if sp else (m, _var(rng, k), (0.0, 0.0))
            if mm is None: continue
            for q in parts:
                for (a0, a1, b0, b1) in _moins(q, exclus):
                    G.rect(mm, a0 + joint / 2, a1 - joint / 2, b0 + joint / 2, b1 - joint / 2, z - ep, z, ch, t, pente)
        j += 1

def pose_bordure(G, M, var, yb, z, rng):
    """La bordure entre la route (z = 0) et le trottoir (z) : des éléments de longueur L, l'arête côté route arrondie (A) ou
    chanfreinée (B, C), écornés en C ; la bouche des avaloirs dans la face (A)."""
    L = {'A': 0.9, 'B': 0.6, 'C': 0.6}[var]; joint = 0.004 if var == 'A' else 0.008
    x = X0
    while x < X1 - 1e-6:
        x1 = min(x + L, X1); a, b = x + joint / 2, x1 - joint / 2
        t = _var(rng, 0.05 if var == 'A' else 0.09)
        # le profil (y, z) : la face côté route, son arrondi ou son chanfrein, le dessus ; extrudé de a à b
        r = 0.03 if var == 'A' else 0.02
        prof = [(yb, -0.2), (yb + 0.18, -0.2), (yb + 0.18, z), (yb + r, z)]
        prof += [(yb + r - r * math.sin(math.radians(90 * q / 4)), z - r + r * math.cos(math.radians(90 * q / 4))) for q in range(1, 5)] if var == 'A' else [(yb, z - r)]
        bm = G._b(M['bordure']); segs = [(a, b, False)]
        if var == 'A':                                              # la bouche : la face creusée sur la longueur de la grille
            for lo, hi in AVALOIRS:
                if a < hi and b > lo:
                    segs = [(a, max(a, lo), False), (max(a, lo), min(b, hi), True), (min(b, hi), b, False)]
        for s0, s1, creuse in segs:
            if s1 - s0 < 1e-4: continue
            p = prof if not creuse else [(yb + 0.06, -0.2), (yb + 0.18, -0.2), (yb + 0.18, z), (yb + r, z)] + \
                [(yb + r - r * math.sin(math.radians(90 * q / 4)), z - r + r * math.cos(math.radians(90 * q / 4))) for q in range(1, 5)] + \
                [(yb, z - 0.05), (yb + 0.06, z - 0.05)]
            vs0 = [bm.verts.new((s0, u, v)) for u, v in p]; vs1 = [bm.verts.new((s1, u, v)) for u, v in p]
            fs = [bm.faces.new(vs0[::-1]), bm.faces.new(vs1)]
            for i in range(len(p)):
                j = (i + 1) % len(p); fs.append(bm.faces.new((vs0[i], vs0[j], vs1[j], vs1[i])))
            G._teinte(bm, fs, t)
            if creuse: G.rect(M['fond'], s0, s1, yb + 0.055, yb + 0.06, -0.2, z - 0.05)   # le noir du dedans
        if var == 'C' and rng.random() < 0.35:                      # un coin écorné : un éclat sombre sur l'arête
            e = rng.uniform(a + 0.05, b - 0.12)
            G.rect(M['mortier'], e, e + rng.uniform(0.04, 0.09), yb - 0.002, yb + 0.012, z - 0.035, z - 0.004)
        x = x1

def avaloirs(G, M, yb):
    """La grille de fonte dans le caniveau, contre la bordure : le cadre, 11 barreaux, le noir dessous."""
    for lo, hi in AVALOIRS:
        y0, y1 = yb - 0.36, yb - 0.002
        G.rect(M['fond'], lo, hi, y0, y1, -0.12, -0.03)
        G.rect(M['fonte'], lo - 0.03, lo, y0 - 0.03, y1, -0.03, 0.0); G.rect(M['fonte'], hi, hi + 0.03, y0 - 0.03, y1, -0.03, 0.0)
        G.rect(M['fonte'], lo, hi, y0 - 0.03, y0, -0.03, 0.0); G.rect(M['fonte'], lo, hi, y1 - 0.02, y1, -0.03, 0.0)
        n = 11; w = (hi - lo) / n
        for k in range(n):
            G.rect(M['fonte'], lo + k * w + w * 0.28, lo + (k + 1) * w - w * 0.28, y0, y1 - 0.02, -0.03, -0.002)
        G.rect(M['fonte'], lo, hi, (y0 + y1) / 2 - 0.012, (y0 + y1) / 2 + 0.012, -0.03, -0.002)   # la traverse du milieu

# ── B : la bande de guidage, les dalles d'éveil, les plaques ──
GUIDE_Y = 10.35                                                     # le milieu de la bande qui longe le trottoir
GUIDE_X = 0.44                                                      # là où elle tourne vers l'entrée : l'allée du milieu des portiques

def _podo(G, M, x0, y0, type_, rng, z, sens='x'):
    """Une dalle podotactile 30 × 30 : la dalle jaune, ses 4 barrettes (guidage, dans le sens de la marche) ou ses 25 plots (éveil)."""
    t = _var(rng, 0.04)
    G.rect(M['jaune'], x0 + 0.002, x0 + 0.298, y0 + 0.002, y0 + 0.298, z - 0.06, z, 0.002, t)
    if type_ == 'plots':
        for i in range(5):
            for j in range(5):
                G.cyl(M['jaune'], x0 + 0.03 + 0.06 * i, y0 + 0.03 + 0.06 * j, 0.0115, z, z + 0.005, 10, t)
    else:
        for i in range(4):
            c = 0.0375 + 0.075 * i
            if sens == 'x': G.rect(M['jaune'], x0 + 0.02, x0 + 0.28, y0 + c - 0.0085, y0 + c + 0.0085, z, z + 0.005, 0.002, t)
            else: G.rect(M['jaune'], x0 + c - 0.0085, x0 + c + 0.0085, y0 + 0.02, y0 + 0.28, z, z + 0.005, 0.002, t)

def bandes(G, M, z, facade, rng):
    """La bande de guidage le long du trottoir (une rangée de 30 cm), le croisement en plots, la branche vers l'entrée,
    les plots devant les portiques. Rend les rectangles occupés (à laisser vides dans les pavés)."""
    occ = []; y0 = GUIDE_Y - 0.15; xc = GUIDE_X - 0.15
    x = X0
    while x + 0.3 <= X1 + 1e-6:
        if not (xc - 1e-6 <= x <= xc + 1e-6):
            _podo(G, M, x, y0, 'barres', rng, z, 'x')
        x += 0.3
    _podo(G, M, xc, y0, 'plots', rng, z)                             # le croisement
    y = y0 + 0.3
    while y + 0.3 <= 13.3 + 1e-6:                                   # la branche vers l'entrée, puis les plots devant les portiques
        _podo(G, M, xc, y, 'barres', rng, z, 'y'); y += 0.3
    for k in range(-1, 2):
        _podo(G, M, xc + 0.3 * k, y, 'plots', rng, z)
    # le dessin des zones occupées : la bande sur toute la longueur, la branche, la rangée de plots
    occ.append((X0, X0 + math.floor((X1 - X0) / 0.3) * 0.3, y0, y0 + 0.3))
    occ.append((xc, xc + 0.3, y0 + 0.3, y + 0.3)); occ.append((xc - 0.3, xc + 0.6, y, y + 0.3))
    return occ

def plaque_ronde(G, M, x, y, z, rng):
    """La plaque d'égout (60 cm) : le cadre de fonte, le couvercle à motif en relief (des anneaux et des rayons, le blason
    inventé de Hakoniwa : un petit jardin carré), le trou de levage."""
    G.cyl(M['fonte'], x, y, 0.33, z - 0.06, z - 0.002, 40)
    G.cyl(M['fonte'], x, y, 0.30, z - 0.06, z, 40)                  # le couvercle, à fleur
    for r in (0.27, 0.19, 0.11):                                    # les anneaux en relief
        for k in range(36 if r > 0.2 else 24):
            a = 2 * math.pi * k / (36 if r > 0.2 else 24)
            G.rect(M['fonte'], x + r * math.cos(a) - 0.006, x + r * math.cos(a) + 0.006, y + r * math.sin(a) - 0.006,
                   y + r * math.sin(a) + 0.006, z, z + 0.004)
    for k in range(8):                                              # les rayons
        a = 2 * math.pi * k / 8
        for q in range(6):
            r = 0.125 + q * 0.024
            G.rect(M['fonte'], x + r * math.cos(a) - 0.007, x + r * math.cos(a) + 0.007, y + r * math.sin(a) - 0.007,
                   y + r * math.sin(a) + 0.007, z, z + 0.004)
    G.rect(M['fonte'], x - 0.05, x + 0.05, y - 0.05, y + 0.05, z, z + 0.005)          # le jardin carré du blason
    G.rect(M['fond'], x - 0.03, x + 0.03, y - 0.03, y + 0.03, z + 0.001, z + 0.0052)
    G.rect(M['fond'], x + 0.2, x + 0.24, y - 0.012, y + 0.012, z - 0.01, z + 0.0005)   # le trou de levage

def plaque_carree(G, M, x0, y0, c, z, rng, n=8):
    """Une plaque de fonte carrée ou rectangulaire, à damier en relief."""
    lx, ly = c
    G.rect(M['fonte'], x0 - 0.02, x0 + lx + 0.02, y0 - 0.02, y0 + ly + 0.02, z - 0.06, z - 0.001)
    G.rect(M['fonte'], x0, x0 + lx, y0, y0 + ly, z - 0.06, z)
    px, py = lx / n, ly / round(n * ly / lx)
    for i in range(n):
        for j in range(round(n * ly / lx)):
            if (i + j) % 2 == 0:
                G.rect(M['fonte'], x0 + i * px + 0.008, x0 + (i + 1) * px - 0.008, y0 + j * py + 0.008, y0 + (j + 1) * py - 0.008, z, z + 0.003)

def fente(G, m, x, y, n, ang, z, rng):
    """Une fente : n segments de 4 à 9 cm qui changent un peu de direction, larges de 4 à 7 mm, juste au-dessus de la dalle."""
    a = math.radians(ang)
    for _ in range(n):
        l = rng.uniform(0.04, 0.09); a += rng.uniform(-0.6, 0.6); w = rng.uniform(0.002, 0.0035)
        x1, y1 = x + l * math.cos(a), y + l * math.sin(a); nx, ny = -math.sin(a) * w, math.cos(a) * w
        G.pave(m, [(x - nx, y - ny), (x1 - nx, y1 - ny), (x1 + nx, y1 + ny), (x + nx, y + ny)], z - 0.001, z + 0.0006, 0.0)
        x, y = x1, y1

# ── l'assemblage ──
def trottoir(var, coll, bordure=6.97, z=0.15, facade=12.0, graine=7):
    rng = random.Random(graine); M = mats(var); G = Sol(); yb = bordure
    zones = _zones(bordure, facade)
    # le lit de pose : le dessous sombre entre les éléments
    for (zx0, zx1, zy0, zy1) in zones:
        G.rect(M['mortier'], zx0, zx1, zy0, zy1, -0.2, z - 0.03)
    if var == 'A':
        _grille(G, M['dalle'], zones, 0.6, 0.6, 0.004, z, 0.03, 0.002, rng, 0.045)
        avaloirs(G, M, yb)
    elif var == 'B':
        occ = bandes(G, M, z, facade, rng)
        egout, cables = (-1.75, 8.15), (2.55, 11.15)                      # la plaque d'égout ; la plaque de câbles (près du pilier)
        occ += [(egout[0] - 0.36, egout[0] + 0.36, egout[1] - 0.36, egout[1] + 0.36), (cables[0] - 0.02, cables[0] + 0.62, cables[1] - 0.02, cables[1] + 0.42)]
        beige = (1.12, 1.03, 0.86)
        def sp(a0, a1, y0, y1, rng):
            if rng.random() < 0.16: return (M['dalle'], _var(rng, 0.03, beige), (0.0, 0.0))
            return None
        _grille(G, M['dalle'], zones, 0.2, 0.1, 0.003, z, 0.03, 0.003, rng, 0.06, decale=0.5, exclus=occ, special=sp)
        plaque_ronde(G, M, *egout, z, rng); plaque_carree(G, M, *cables, (0.6, 0.4), z, rng)
    else:
        regard = (-1.2, 7.55)                                           # le regard rectangulaire, près de la bordure
        reprise = (1.95, 3.15, 7.15, 7.75)                              # une reprise au bitume, entre la bordure et l'entrée
        occ = [(regard[0] - 0.05, regard[0] + 0.65, regard[1] - 0.05, regard[1] + 0.5), reprise]
        def sp(a0, a1, y0, y1, rng):
            r = rng.random()
            if r < 0.07: return (M['dalle'], _var(rng, 0.03, (1.16, 1.15, 1.13)), (0.0, 0.0))        # remplacée, plus claire
            if r < 0.12: return (M['dalle'], _var(rng, 0.08), (rng.uniform(-0.02, 0.02), rng.uniform(-0.02, 0.02)))   # qui a bougé
            return None
        _grille(G, M['dalle'], zones, 0.3, 0.3, 0.006, z, 0.03, 0.004, rng, 0.09, decale=0.0, exclus=occ, special=sp)
        # la reprise au bitume, bombée et un peu plus haute
        G.rect(M['bitume'], reprise[0] + 0.003, reprise[1] - 0.003, reprise[2] + 0.003, reprise[3] - 0.003, z - 0.03, z + 0.004, 0.003)
        # des fentes qui courent sur deux ou trois dalles (un trait sombre brisé, posé sur le dessus)
        for (fx, fy, n, ang) in ((-3.3, 8.3, 9, 20), (0.6, 10.4, 7, -35), (-5.6, 10.9, 8, 60), (3.6, 9.1, 6, 150)):
            fente(G, M['mortier'], fx, fy, n, ang, z, rng)
        # les chewing-gums, des taches sombres rondes, plus nombreuses près de l'entrée et de la bordure
        for _ in range(260):
            gx, gy = rng.uniform(-7, 7), 7.2 + abs(rng.gauss(0, 1.6))
            if gy > 11.95 or (reprise[0] - 0.1 < gx < reprise[1] + 0.1 and gy < reprise[3] + 0.1) or \
               (regard[0] - 0.08 < gx < regard[0] + 0.68 and regard[1] - 0.08 < gy < regard[1] + 0.53): continue
            G.cyl(M['tache'], gx, gy, rng.uniform(0.008, 0.02), z, z + 0.0008, 8, _var(rng, 0.25))
        plaque_carree(G, M, *regard, (0.6, 0.45), z, rng, n=10)
    pose_bordure(G, M, var, yb, z, rng)
    return G.objets(coll, f'trottoir_{var}')
