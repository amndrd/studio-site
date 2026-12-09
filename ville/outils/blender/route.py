# La ville, le kit : la route devant l'entrée du métro (scène 1), en trois variantes. La chaussée, la ligne discontinue, et ce qui
# est posé dessus ou dedans (caniveau, marques, reprises, fissures pontées, plaque).
# Dans la référence : un enrobé fin gris bleuté au grain clair, un peu brillant ; une ligne blanche discontinue de tirets courts
# (environ 0,77 m pour 0,88 m d'espace, larges de 14 cm, à 2,2 m de la bordure) ; les deux avaloirs au pied de la bordure ; pas de
# caniveau visible.
#   A  comme la référence : l'enrobé fin bleuté, son grain clair ; les tirets de la référence, la peinture un peu usée ; les
#      traces des roues, le bord sali contre la bordure ; deux fissures pontées au bitume.
#   B  la rue de Tokyo : un enrobé drainant, plus sombre et poreux ; le caniveau de béton en L le long de la bordure (50 cm, en
#      éléments de 2 m) ; les marques bleues de la voie cyclable (la flèche et le vélo blanc) dans le sens de la circulation.
#   C  la rue rapiécée : un vieil enrobé éclairci ; une tranchée rebouchée qui traverse la chaussée et coupe un tiret ; une plaque
#      d'égout dans son carré d'enrobé neuf ; des fissures pontées qui serpentent ; des rustines ; une tache d'huile ; les tirets
#      passés.
# Repère de la scène : x vers la droite, y vers la façade, z vers le haut ; la chaussée à z = 0, la bordure à y = 6,97.
# Retenu le 09/12 : A, l'enrobé fin de la référence (le défaut de la scène), sans mélange ; B et C restent dans le kit.
# Rendus du 09/12, en animé : ville/scenes/1-entree-du-metro/rendus/24-route ; la planche : pages/24-route (page_route.py).
# usage : import route ; route.route('A', coll, bordure=6.97, trous=[(x0, x1, y0, y1), …])   (trous : les avaloirs du trottoir)
import bpy, math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl                                           # le matériau sali
from trottoir import Sol, _moins, _var, _grain, plaque_ronde        # la géométrie par matériau, la découpe, le grain

X0, X1, Y0 = -40.0, 40.0, -20.0
TIRET_Y, TIRET_L, TIRET_P, TIRET_X = (4.66, 4.80), 0.77, 1.65, 0.29  # la ligne discontinue, mesurée sur la référence

# ── les matériaux ──
def _noeuds(m):
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = next((n for n in nt.nodes if n.type == 'TEX_COORD'), None) or nt.nodes.new('ShaderNodeTexCoord')
    return nt, b, tc

def _sur_couleur(m, fac, couleur):
    """Mêle une couleur à la couleur de base, dans la proportion fac (une sortie de nœud)."""
    nt, b, _ = _noeuds(m)
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(fac, mx.inputs['Factor'])
    if b.inputs['Base Color'].is_linked: nt.links.new(b.inputs['Base Color'].links[0].from_socket, mx.inputs[6])
    else: mx.inputs[6].default_value = tuple(b.inputs['Base Color'].default_value)
    mx.inputs[7].default_value = (*couleur, 1); nt.links.new(mx.outputs[2], b.inputs['Base Color'])

def _bruit(m, echelle, a, b_, etire=(1, 1, 1), force=1.0):
    nt, _, tc = _noeuds(m)
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = etire
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = echelle; nz.inputs['Detail'].default_value = 4
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = a; mr.inputs['From Max'].default_value = b_
    mr.inputs['To Max'].default_value = force; nt.links.new(nz.outputs['Fac'], mr.inputs['Value'])
    return mr.outputs['Result']

def _bande_y(m, yc, demi, flou, force):
    """Un masque le long de x : 1 autour de y = yc (demi-largeur demi), qui s'efface sur flou ; multiplié par force."""
    nt, _, tc = _noeuds(m)
    sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs['Vector'])
    d = nt.nodes.new('ShaderNodeMath'); d.operation = 'SUBTRACT'; nt.links.new(sp.outputs['Y'], d.inputs[0]); d.inputs[1].default_value = yc
    ab = nt.nodes.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; nt.links.new(d.outputs[0], ab.inputs[0])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = demi; mr.inputs['From Max'].default_value = demi + flou
    mr.inputs['To Min'].default_value = force; mr.inputs['To Max'].default_value = 0.0; nt.links.new(ab.outputs[0], mr.inputs['Value'])
    return mr.outputs['Result']

def _fois(m, a, b_):
    nt, _, _ = _noeuds(m)
    mt = nt.nodes.new('ShaderNodeMath'); mt.operation = 'MULTIPLY'; nt.links.new(a, mt.inputs[0]); nt.links.new(b_, mt.inputs[1])
    return mt.outputs[0]

def asphalte(nom, couleur, rough, clair, fonce, yb, roues=0.0, bord=0.0, nappe=0.12):
    """L'enrobé : la couleur, des nappes plus claires ou plus sombres (la pose, l'usure), le grain clair et sombre des gravillons ;
    roues : les deux traces polies de la voie le long de la bordure ; bord : la crasse qui s'amasse contre la bordure."""
    m = cl.materiau(nom, couleur, rough)
    _sur_couleur(m, _bruit(m, 0.35, 0.35, 0.7, force=nappe), tuple(c * 1.25 for c in couleur))
    _sur_couleur(m, _bruit(m, 1.6, 0.5, 0.75, (1, 2.5, 1), force=nappe * 0.8), tuple(c * 0.75 for c in couleur))
    _sur_couleur(m, _bruit(m, 5.0, 0.42, 0.78, force=nappe * 1.1), tuple(min(1.0, c * 1.35) for c in couleur))   # le moucheté
    _grain(m, 90, clair * 0.7, clair=True)                          # les gros gravillons clairs, visibles de près
    _grain(m, 320, clair, clair=True); _grain(m, 200, fonce)
    if roues:
        for yc in (yb - 0.62, yb - 1.95):
            _sur_couleur(m, _fois(m, _bande_y(m, yc, 0.12, 0.18, roues), _bruit(m, 2.0, 0.3, 0.6, (0.15, 1, 1))), tuple(c * 0.72 for c in couleur))
    if bord:
        _sur_couleur(m, _fois(m, _bande_y(m, yb, 0.08, 0.3, bord), _bruit(m, 4.0, 0.3, 0.65)), (0.05, 0.045, 0.038))
    return m

def peinture(nom, usure, yb_rien=None):
    """La peinture thermocollée des marques : blanche, salie, usée par plaques (l'enrobé reparaît)."""
    m = cl.materiau(nom, (0.82, 0.82, 0.8), 0.45, sale=((0.4, 0.4, 0.38), 0.35))
    a = 0.78 - usure * 0.4                                         # (usure 0 : intacte ; 0,5 : passée par plaques)
    _sur_couleur(m, _bruit(m, 7.0, a, a + 0.06, (1, 3, 1)), (0.16, 0.165, 0.17))
    return m

def mats(var, yb):
    mt = cl.materiau
    M = dict(fonte=mt('rt_fonte', (0.15, 0.143, 0.135), 0.5, metal=0.3, sale=((0.1, 0.085, 0.07), 0.45), rouille=((0.22, 0.11, 0.05), 0.2)),
             fond=mt('rt_fond', (0.008, 0.008, 0.008), 1.0),
             bitume=mt('rt_bitume', (0.04, 0.042, 0.046), 0.3))        # le bitume des fissures pontées : sombre, brillant
    if var == 'A':
        M['enrobe'] = asphalte('rt_A_enrobe', (0.105, 0.112, 0.125), 0.5, 0.3, 0.35, yb, roues=0.35, bord=0.6, nappe=0.2)
        M['peinture'] = peinture('rt_A_peinture', 0.06)
    elif var == 'B':
        M['enrobe'] = asphalte('rt_B_drainant', (0.06, 0.062, 0.067), 0.88, 0.16, 0.6, yb, roues=0.2, bord=0.3, nappe=0.08)
        M['peinture'] = peinture('rt_B_peinture', 0.02)
        M['caniveau'] = _grain(mt('rt_B_caniveau', (0.5, 0.5, 0.48), 0.75, sale=((0.2, 0.19, 0.17), 0.6), coulures=0.3), 90, 0.3)
        M['bleu'] = mt('rt_B_bleu', (0.02, 0.16, 0.5), 0.5, sale=((0.08, 0.1, 0.14), 0.35))
        M['blanc'] = mt('rt_B_blanc', (0.82, 0.82, 0.8), 0.45, sale=((0.4, 0.4, 0.38), 0.3))
    else:
        M['enrobe'] = asphalte('rt_C_vieux', (0.15, 0.15, 0.152), 0.8, 0.4, 0.5, yb, roues=0.3, bord=0.7, nappe=0.18)
        M['neuf'] = asphalte('rt_C_neuf', (0.055, 0.056, 0.06), 0.6, 0.15, 0.4, yb, nappe=0.06)
        M['rustine'] = asphalte('rt_C_rustine', (0.125, 0.125, 0.13), 0.7, 0.3, 0.45, yb, nappe=0.12)
        M['peinture'] = peinture('rt_C_peinture', 0.55)
        M['huile'] = mt('rt_C_huile', (0.085, 0.083, 0.088), 0.22)
    return M

# ── les éléments ──
def tirets(G, m, sauf=()):
    """La ligne discontinue de la référence, de X0 à X1 ; sauf : des intervalles de x où le tiret manque (une tranchée)."""
    k = math.floor((X0 - TIRET_X) / TIRET_P)
    while TIRET_X + k * TIRET_P < X1:
        a, b = TIRET_X + k * TIRET_P, TIRET_X + k * TIRET_P + TIRET_L; k += 1
        morceaux = [(a, b)]
        for s0, s1 in sauf:
            morceaux = [p for q in morceaux for p in ((q[0], min(q[1], s0)), (max(q[0], s1), q[1])) if p[1] - p[0] > 0.04] \
                if any(q[0] < s1 and q[1] > s0 for q in morceaux) else morceaux
        for p0, p1 in morceaux:
            G.rect(m, p0, p1, TIRET_Y[0], TIRET_Y[1], 0.0, 0.003, 0.001)

def fissure(G, m, x, y, n, ang, rng, larg=(0.012, 0.024), z=0.0, branche=0.0):
    """Une fissure pontée : une bande de bitume noir qui serpente, posée sur l'enrobé ; parfois une branche."""
    a = math.radians(ang)
    for _ in range(n):
        l = rng.uniform(0.08, 0.2); a += rng.uniform(-0.45, 0.45); w = rng.uniform(*larg) / 2
        x1, y1 = x + l * math.cos(a), y + l * math.sin(a); nx, ny = -math.sin(a) * w, math.cos(a) * w
        G.pave(m, [(x - nx, y - ny), (x1 - nx, y1 - ny), (x1 + nx, y1 + ny), (x + nx, y + ny)], z, z + 0.001 + rng.uniform(0, 0.0008), 0.0)
        if branche and rng.random() < branche:
            fissure(G, m, x1, y1, rng.randint(2, 5), math.degrees(a) + rng.choice((-1, 1)) * rng.uniform(35, 70), rng, larg, z)
        x, y = x1, y1

def tache(G, m, x, y, rx, ry, rng, z=0.0, n=14):
    """Une tache plate, au contour irrégulier (l'huile, une rustine)."""
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n; r = rng.uniform(0.78, 1.0)
        pts.append((x + rx * r * math.cos(a), y + ry * r * math.sin(a)))
    G.pave(m, pts, z, z + 0.0008, 0.0)

def ligne(G, m, p, q, w, z0, z1):
    dx, dy = q[0] - p[0], q[1] - p[1]; l = math.hypot(dx, dy); nx, ny = -dy / l * w / 2, dx / l * w / 2
    G.pave(m, [(p[0] - nx, p[1] - ny), (q[0] - nx, q[1] - ny), (q[0] + nx, q[1] + ny), (p[0] + nx, p[1] + ny)], z0, z1, 0.0)

def anneau(G, m, c, r, w, z0, z1, n=20):
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        G.pave(m, [(c[0] + r * math.cos(a0), c[1] + r * math.sin(a0)), (c[0] + r * math.cos(a1), c[1] + r * math.sin(a1)),
                   (c[0] + (r - w) * math.cos(a1), c[1] + (r - w) * math.sin(a1)), (c[0] + (r - w) * math.cos(a0), c[1] + (r - w) * math.sin(a0))], z0, z1, 0.0)

def marque_velo(G, M, cx, cy):
    """La marque de la voie cyclable, dans le sens +x : la flèche bleue (1,2 × 0,6 m) et le vélo blanc dessus, lisible depuis le
    trottoir d'en face (le haut du vélo vers +y)."""
    P = lambda u, v: (cx + u, cy + v)
    G.pave(M['bleu'], [P(-0.6, -0.3), P(0.2, -0.3), P(0.6, 0.0), P(0.2, 0.3), P(-0.6, 0.3)], 0.0, 0.0015, 0.0)
    z0, z1, w = 0.0015, 0.003, 0.024
    R, F, B, S, H = (-0.40, -0.12), (-0.06, -0.12), (-0.25, -0.10), (-0.31, 0.08), (-0.11, 0.08)
    for c in (R, F): anneau(G, M['blanc'], P(*c), 0.095, w, z0, z1)
    for p, q in ((R, B), (R, S), (S, B), (S, H), (H, B), (H, F), ((-0.36, 0.105), (-0.26, 0.105)), (H, (-0.05, 0.15))):
        ligne(G, M['blanc'], P(*p), P(*q), w, z0, z1)

def carre_troue(G, m, c, hx, hy, r, z0, z1, n=32):
    """Un carré d'enrobé (demi-côtés hx, hy) percé d'un rond de rayon r : des secteurs entre le cercle et le bord du carré."""
    def bord(a):
        ca, sa = math.cos(a), math.sin(a); t = min(hx / abs(ca) if abs(ca) > 1e-9 else 1e9, hy / abs(sa) if abs(sa) > 1e-9 else 1e9)
        return (c[0] + t * ca, c[1] + t * sa)
    coins = [(c[0] + hx, c[1] + hy, math.atan2(hy, hx)), (c[0] - hx, c[1] + hy, math.pi - math.atan2(hy, hx)),
             (c[0] - hx, c[1] - hy, math.pi + math.atan2(hy, hx)), (c[0] + hx, c[1] - hy, 2 * math.pi - math.atan2(hy, hx))]
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        pts = [(c[0] + r * math.cos(a0), c[1] + r * math.sin(a0)), (c[0] + r * math.cos(a1), c[1] + r * math.sin(a1)), bord(a1)]
        pts += [(x, y) for x, y, ac in reversed(coins) if a0 < ac < a1] + [bord(a0)]
        G.pave(m, pts, z0, z1, 0.0)

# ── l'assemblage ──
def route(var, coll, bordure=6.97, trous=(), graine=11):
    rng = random.Random(graine); yb = bordure; M = mats(var, yb); G = Sol()
    trous = list(trous); sous = []                                  # sous : ce qui est découpé dans la chaussée (posé à sa place)
    if var == 'A':
        tirets(G, M['peinture'])
        fissure(G, M['bitume'], -6.5, 5.9, 9, -15, rng, (0.008, 0.014)); fissure(G, M['bitume'], 2.4, 3.2, 12, 70, rng, (0.008, 0.014), branche=0.2)
    elif var == 'B':
        tirets(G, M['peinture'])
        yc = yb - 0.5                                               # le caniveau en L : 50 cm, des éléments de 2 m
        x = X0
        while x < X1 - 1e-6:
            for (a0, a1, b0, b1) in _moins((x + 0.005, min(x + 2.0, X1) - 0.005, yc + 0.004, yb), trous):
                G.rect(M['caniveau'], a0, a1, b0, b1, -0.2, 0.0, 0.004, _var(rng, 0.06))
            x += 2.0
        sous.append((X0, X1, yc, yb))
        for cx in (-9.0, -1.0, 7.0, 15.0):                          # les marques cyclables, tous les 8 m, au milieu de la voie
            marque_velo(G, M, cx, (TIRET_Y[1] + yc) / 2 + 0.05)
    else:
        tranchee = (0.70, 1.30, -6.0, yb)                           # une tranchée rebouchée, de la bordure vers le milieu
        plaque = (-1.9, 5.55); carre = (0.62, 0.55)                 # la plaque d'égout et son carré d'enrobé neuf
        sous += [tranchee, (plaque[0] - carre[0], plaque[0] + carre[0], plaque[1] - carre[1], plaque[1] + carre[1])]
        tirets(G, M['peinture'], sauf=[tranchee[:2]])
        G.rect(M['neuf'], *tranchee, -0.03, 0.002, 0.0, _var(rng, 0.03))
        carre_troue(G, M['neuf'], plaque, *carre, 0.335, -0.03, 0.002)
        plaque_ronde(G, M, *plaque, 0.004, rng)
        for (x, y, n, a, b) in ((-6.2, 6.3, 14, -8, 0.15), (-4.5, 4.3, 10, 40, 0.3), (2.0, 5.2, 16, 5, 0.25), (3.6, 6.6, 8, -60, 0.0),
                                (-0.6, 3.6, 9, 80, 0.2), (5.5, 5.0, 12, 170, 0.2)):
            fissure(G, M['bitume'], x, y, n, a, rng, (0.01, 0.02), branche=b)
        for (x, y, rx, ry) in ((-3.6, 6.1, 0.32, 0.24), (2.6, 4.2, 0.45, 0.3), (4.9, 6.35, 0.25, 0.2)):
            tache(G, M['rustine'], x, y, rx, ry, rng, n=26)
        tache(G, M['huile'], 3.3, 5.6, 0.3, 0.17, rng, n=26)
    # la chaussée elle-même, découpée autour des trous (les avaloirs) et de ce qui est posé à sa place
    for (a0, a1, b0, b1) in _moins((X0, X1, Y0, yb), trous + sous):
        G.rect(M['enrobe'], a0, a1, b0, b1, -0.2, 0.0)
    return G.objets(coll, f'route_{var}')
