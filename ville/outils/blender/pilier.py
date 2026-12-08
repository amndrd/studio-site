# La ville, le kit : le pilier sombre à droite de l'entrée du métro, son habillage et sa gaine, en trois variantes.
#   A  comme la référence : de grands panneaux sombres et mats, un soubassement en granit noir poli (jusqu'à 0,72 m) avec
#      un jonc en inox, et la gaine d'une climatisation : un cache-tuyaux gris clair à face bombée, qui sort du mur par une
#      pièce d'entrée à 2,31 m et monte jusqu'à 3,70 m ; au-dessus, les tuyaux continuent nus, scotchés en gris foncé,
#      tenus par des colliers, jusqu'à une ventouse dans le mur ; à côté, une gaine électrique noire annelée.
#   B  le carrelage : des carreaux bruns émaillés de 227 × 60 mm (les « nichōgake » des façades japonaises), posés à joints
#      décalés, une plinthe en mortier ; une descente d'eau en PVC gris de Ø 75 mm, ses colliers, ses manchons, un coude
#      dans le mur en haut et un scellement au pied ; un conduit électrique et sa boîte, qui alimentent la sortie de secours.
#   C  le métal : des cassettes d'aluminium anodisé bronze, vissées, à joints creux, une plinthe en inox brossé ; une goulotte
#      électrique en acier peint, sa boîte de tirage à 2,2 m (avec sa plaque), un conduit vers la sortie de secours et un
#      autre qui sort du trottoir.
# Le pilier : sa face en y = y_face, de x0 à x1 ; l'habillage est derrière cette face (de y_face à y_face + 0,03), le volume
# du pilier commence donc 3 cm plus loin. L'habillage tourne l'angle de l'entrée sur 25 cm (jusqu'à y_retour), sous le plafond.
# Les mesures viennent de la référence : la gaine (cache ou descente) est juste à droite de la sortie de secours.
# usage : import pilier ; pilier.pilier('A', coll, x0=3.29, x1=4.52, y_face=12.0, z_sol=0.15, z_haut=6.0, z_retour=3.0)
# Retenu le 08/12 : A, les panneaux sombres et la gaine de la clim (le défaut de la scène), la gaine juste à droite de la sortie
# de secours ; B et C restent dans le kit.
import bpy, bmesh, math, os, random, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl          # le matériau sali, les tubes, le texte
from auvent import Geo

# ── la géométrie : des boîtes, des prismes (un profil extrudé), des anneaux ──
class G3(Geo):
    def prisme(s, m, pts, a0, a1, axe='z', lisses=()):
        """Un profil 2D extrudé de a0 à a1 le long d'un axe. axe 'z' : points (x, y) ; 'x' : (y, z) ; 'y' : (x, z).
        lisses : les côtés (i → i+1) lissés, ceux d'un arrondi."""
        bm = s._b(m)
        P = {'z': lambda u, v, a: (u, v, a), 'x': lambda u, v, a: (a, u, v), 'y': lambda u, v, a: (u, a, v)}[axe]
        b = [bm.verts.new(P(u, v, a0)) for u, v in pts]; h = [bm.verts.new(P(u, v, a1)) for u, v in pts]
        fs = [bm.faces.new(b[::-1]), bm.faces.new(h)]
        for i in range(len(pts)):
            j = (i + 1) % len(pts); f = bm.faces.new((b[i], b[j], h[j], h[i])); fs.append(f)
            if i in lisses: f.smooth = True
        bmesh.ops.recalc_face_normals(bm, faces=fs)
    def anneau(s, m, c, axe, r_in, r_out, a0, a1, n=28, r_out2=None):
        """Un anneau (un collier, un manchon, un scellement) autour d'un axe passant par c, de a0 à a1 le long de l'axe."""
        bm = s._b(m); c = Vector(c); d = Vector(axe).normalized()
        u = d.orthogonal().normalized(); v = d.cross(u)
        r_out2 = r_out if r_out2 is None else r_out2
        def cercle(r, a): return [bm.verts.new(c + d * a + (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n)) * r) for k in range(n)]
        ib, ob, it, ot = cercle(r_in, a0), cercle(r_out, a0), cercle(r_in, a1), cercle(r_out2, a1)
        fs = []
        for k in range(n):
            j = (k + 1) % n
            for q, lisse in (((ob[k], ob[j], ot[j], ot[k]), True), ((ib[j], ib[k], it[k], it[j]), True),
                             ((ot[k], ot[j], it[j], it[k]), False), ((ib[k], ib[j], ob[j], ob[k]), False)):
                f = bm.faces.new(q); f.smooth = lisse; fs.append(f)
        bmesh.ops.recalc_face_normals(bm, faces=fs)

def arc(cx, cy, R, a0, a1, n):
    return [(cx + R * math.cos(a0 + (a1 - a0) * k / n), cy + R * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]

def profil_bombe(xa, xb, Y, d, flanc, n=10):
    """Le profil d'un cache-tuyaux vu de dessus : le dos contre le mur (y = Y), les flancs droits sur `flanc`,
    la face bombée jusqu'à Y − d. Rend les points et les côtés à lisser."""
    w = xb - xa; s = d - flanc; R = (w * w / 4 + s * s) / (2 * s); xc = (xa + xb) / 2; yc = Y - d + R
    t = math.asin(w / 2 / R)
    pts = [(xa, Y), (xa, Y - flanc)] + arc(xc, yc, R, -math.pi / 2 - t, -math.pi / 2 + t, n)[1:-1] + [(xb, Y - flanc), (xb, Y)]
    return pts, set(range(1, n + 1))

# ── les matériaux ──
def _neuf(nom):
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree
    return m, nt, next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')

def granit(nom):
    """Un granit noir poli : des grains noirs, gris, quelques points clairs (une texture de Voronoi en paliers)."""
    if nom in cl.M: return cl.M[nom]
    m, nt, b = _neuf(nom)
    tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 230.0
    nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    bw = nt.nodes.new('ShaderNodeRGBToBW'); nt.links.new(vo.outputs['Color'], bw.inputs['Color'])
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'; e = cr.color_ramp.elements
    e[0].position = 0.0; e[0].color = (0.011, 0.011, 0.012, 1); e[1].position = 0.6; e[1].color = (0.03, 0.029, 0.03, 1)
    for p, c in ((0.8, (0.075, 0.072, 0.072)), (0.9, (0.24, 0.23, 0.22))):
        el = e.new(p); el.color = (*c, 1)
    nt.links.new(bw.outputs['Val'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.12
    cl.M[nom] = m; return m

def bandes(nom, couleur, rough, periode, force, profil='SIN', axe='Z'):
    """Une matière en bandes en relief (le scotch enroulé, une gaine annelée) : une texture d'ondes en bosselage."""
    if nom in cl.M: return cl.M[nom]
    m, nt, b = _neuf(nom)
    b.inputs['Base Color'].default_value = (*couleur, 1); b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord'); wv = nt.nodes.new('ShaderNodeTexWave')
    wv.wave_type = 'BANDS'; wv.bands_direction = axe; wv.wave_profile = profil
    wv.inputs['Scale'].default_value = (2 * math.pi / 20) / periode
    nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = force; bp.inputs['Distance'].default_value = 0.0015
    nt.links.new(wv.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    cl.M[nom] = m; return m

def relief(m, echelle, force, etire=(1, 1, 1)):
    """Ajoute un léger relief (un bruit en bosselage) à une matière : les stries d'un carreau, le grain d'une tôle."""
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    if b.inputs['Normal'].is_linked: return m
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = etire
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = echelle; nz.inputs['Detail'].default_value = 6
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = force; bp.inputs['Distance'].default_value = 0.0006
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
    nt.links.new(nz.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m

def mats(var):
    mt = cl.materiau
    M = dict(fond=mt('pl_fond', (0.012, 0.012, 0.013), 0.9),
             inox=mt('pl_inox', (0.56, 0.56, 0.55), 0.32, 1.0),
             galva=mt('pl_galva', (0.42, 0.42, 0.41), 0.42, 0.85, sale=((0.2, 0.19, 0.17), 0.4)),
             vis=mt('pl_vis', (0.5, 0.5, 0.49), 0.35, 1.0),
             caoutchouc=mt('pl_caoutchouc', (0.02, 0.02, 0.02), 0.7))
    if var == 'A':
        M.update(panneau=mt('pl_A_panneau', (0.034, 0.033, 0.034), 0.55, 0.05, sale=((0.02, 0.02, 0.02), 0.45), coulures=0.5),
                 granit=granit('pl_A_granit'),
                 cache=mt('pl_A_cache', (0.43, 0.425, 0.40), 0.45, sale=((0.28, 0.26, 0.22), 0.4), coulures=0.4),
                 scotch=bandes('pl_A_scotch', (0.03, 0.031, 0.034), 0.42, 0.03, 0.3, 'SAW'),
                 annele=bandes('pl_A_annele', (0.016, 0.016, 0.018), 0.5, 0.0075, 0.8))
    elif var == 'B':
        tons = ((0.042, 0.026, 0.019), (0.034, 0.022, 0.017), (0.05, 0.031, 0.022), (0.03, 0.021, 0.018), (0.045, 0.03, 0.024))
        M.update({f'carreau_{k}': relief(mt(f'pl_B_carreau_{k}', c, 0.3, sale=((0.035, 0.025, 0.018), 0.3)), 420, 0.22, (1, 1, 0.06))
                  for k, c in enumerate(tons)})                      # des carreaux striés à la verticale, comme les nichōgake
        M.update(joint=mt('pl_B_joint', (0.075, 0.071, 0.065), 0.92, sale=((0.04, 0.038, 0.034), 0.5)),
                 mortier=mt('pl_B_mortier', (0.2, 0.19, 0.175), 0.9, sale=((0.09, 0.085, 0.075), 0.6), coulures=0.4),
                 pvc=mt('pl_B_pvc', (0.36, 0.37, 0.37), 0.38, sale=((0.2, 0.2, 0.18), 0.35), coulures=0.45),
                 conduit=mt('pl_B_conduit', (0.045, 0.045, 0.047), 0.45, sale=((0.06, 0.06, 0.055), 0.3)),
                 boite=mt('pl_B_boite', (0.4, 0.41, 0.41), 0.42, sale=((0.22, 0.21, 0.19), 0.4)),
                 colliers=mt('pl_B_colliers', (0.38, 0.38, 0.37), 0.45, 0.8, sale=((0.2, 0.19, 0.17), 0.4), rouille=((0.12, 0.06, 0.03), 0.08)))
    else:
        M.update(alu=mt('pl_C_alu', (0.052, 0.044, 0.036), 0.36, 0.75, sale=((0.03, 0.028, 0.025), 0.35), coulures=0.35),
                 brosse=mt('pl_C_inox_brosse', (0.5, 0.5, 0.49), 0.42, 1.0, sale=((0.2, 0.19, 0.17), 0.5)),
                 goulotte=mt('pl_C_goulotte', (0.42, 0.43, 0.43), 0.45, 0.1, sale=((0.22, 0.21, 0.19), 0.4), coulures=0.5),
                 conduit=mt('pl_C_conduit', (0.46, 0.47, 0.47), 0.4, 0.3, sale=((0.22, 0.21, 0.19), 0.35)),
                 plaque=mt('pl_C_plaque', (0.75, 0.74, 0.7), 0.4),
                 encre=mt('pl_C_encre', (0.02, 0.02, 0.02), 0.6))
    return M

# ── les habillages ──
def _grille(za, zb, h_mod, joint):
    """Des rangées entre za et zb, d'environ h_mod de haut, séparées par des joints : [(z0, z1), …]."""
    n = max(1, round((zb - za) / h_mod)); h = (zb - za) / n
    return [(za + k * h + (joint / 2 if k else 0), za + (k + 1) * h - (joint / 2 if k < n - 1 else 0)) for k in range(n)]

def _dans(x, z, eviter, marge=0.02):
    return any(a - marge <= x <= b + marge and c - marge <= z <= d + marge for a, b, c, d in eviter)

def coin(G, m, x0, Y, z0, z1, er):
    """La cornière qui couvre l'angle de l'entrée : une aile sur la face, une sur le retour."""
    G.boite(m, x0 - er - 0.003, x0 + 0.022, Y - 0.002, Y, z0, z1)
    G.boite(m, x0 - er - 0.003, x0 - er, Y, Y + 0.022, z0, z1)

def habillage_A(G, Gp, M, x0, x1, Y, zs, zh, zr, yr, ep):
    er = 0.025; zk = zs + 0.72                                       # le soubassement : 0,72 m au-dessus du trottoir
    G.boite(M['fond'], x0, x1, Y + 0.02, Y + ep, zs, zh)            # le fond des joints
    G.boite(M['fond'], x0 - 0.005, x0, Y + 0.02, yr, zs, zr)
    xm = (x0 + x1) / 2
    # le granit : deux dalles sur la face, une sur le retour ; le jonc en inox au-dessus
    G.boite(M['granit'], x0 - er - 0.012, xm - 0.0015, Y - 0.012, Y + 0.02, zs, zk)
    G.boite(M['granit'], xm + 0.0015, x1, Y - 0.012, Y + 0.02, zs, zk)
    G.boite(M['granit'], x0 - er - 0.012, x0 - 0.005, Y + 0.02, yr, zs, zk)
    G.boite(M['inox'], x0 - er - 0.016, x1, Y - 0.016, Y + 0.02, zk, zk + 0.012)
    G.boite(M['inox'], x0 - er - 0.016, x0 - 0.005, Y + 0.02, yr, zk, zk + 0.012)
    # les panneaux : deux colonnes, des rangées d'environ 1,25 m, des joints creux de 8 mm
    for z0, z1 in _grille(zk + 0.018, zh, 1.25, 0.008):
        G.boite(M['panneau'], x0 + 0.002, xm - 0.004, Y, Y + 0.02, z0, z1)
        G.boite(M['panneau'], xm + 0.004, x1 - 0.002, Y, Y + 0.02, z0, z1)
        if z0 < zr - 0.05:
            G.boite(M['panneau'], x0 - er, x0 - 0.005, Y + 0.002, yr - 0.004, z0, min(z1, zr))
    G.boite(M['panneau'], x0 - er - 0.002, x0, yr - 0.004, yr, zk + 0.012, zr)      # le profilé de fin du retour
    coin(Gp, M['panneau'], x0, Y, zk + 0.012, min(zr, 2.65 + zs), er)

def habillage_B(G, Gp, M, x0, x1, Y, zs, zh, zr, yr, ep, graine=7):
    rnd = random.Random(graine); er = 0.025; zp = zs + 0.1
    # la plinthe en mortier, le fond (les joints), puis les carreaux
    G.boite(M['mortier'], x0, x1, Y - 0.005, Y + ep, zs, zp)
    G.boite(M['mortier'], x0 - er - 0.005, x0, Y - 0.005, yr, zs, zp)
    G.boite(M['joint'], x0, x1, Y + 0.004, Y + ep, zp, zh)
    G.boite(M['joint'], x0 - er + 0.004, x0, Y + 0.004, yr - 0.002, zp, zr)
    L, H, J = 0.227, 0.060, 0.008
    tons = [k for k in M if k.startswith('carreau_')]
    def carreau(xa, xb, ya, yb, za, zb):
        G.boite(M[rnd.choice(tons)], xa, xb, ya, yb, za, zb)
    z = zp + J / 2; rang = 0
    while z + H <= zh - 0.001:
        za, zb = z, z + H
        retour = za < zr - 0.02
        xa = x0 - er if retour else x0 + J / 2
        dec = (L + J) / 2 if rang % 2 else 0.0
        bords = [xa]; xx = xa + L - dec if dec else xa + L
        while xx < x1 - J / 2 - 0.04:
            bords += [xx, xx + J]; xx += L + J
        bords.append(x1 - J / 2)
        for k in range(0, len(bords) - 1, 2):
            j = rnd.uniform(0, 0.0008); a, b = bords[k], bords[k + 1]
            if a < x0 and zb > zr:                                   # l'angle, sous le plafond : le carreau d'angle est recoupé
                carreau(a, x0, Y + j, Y + 0.004, za, zr); a = x0
            carreau(a, b, Y + j, Y + 0.004, za, zb)
        if retour:                                                   # le retour : un carreau par rang, le long de l'angle
            j = rnd.uniform(0, 0.0008)
            carreau(x0 - er + j, x0 - er + 0.004, Y + 0.004 + J / 2, yr - 0.002, za, min(zb, zr - 0.002))
        z += H + J; rang += 1
    G.boite(M['mortier'], x0 - er - 0.003, x0, yr - 0.002, yr + 0.004, zp, zr)   # le bord du retour

def habillage_C(G, Gp, M, x0, x1, Y, zs, zh, zr, yr, ep, eviter):
    er = 0.03; zk = zs + 0.2
    G.boite(M['fond'], x0, x1, Y + 0.025, Y + ep, zs, zh)
    G.boite(M['fond'], x0 - 0.005, x0, Y + 0.025, yr, zs, zr)
    G.boite(M['brosse'], x0 - er, x1, Y - 0.002, Y + 0.025, zs, zk)             # la plinthe en inox brossé
    G.boite(M['brosse'], x0 - er, x0 - 0.005, Y + 0.025, yr, zs, zk)
    xm = (x0 + x1) / 2
    def vis(p, n):
        Gp.cyl(M['vis'], p, Vector(p) + Vector(n) * 0.0025, 0.0045, 10)
    for z0, z1 in _grille(zk + 0.01, zh, 0.9, 0.01):
        for xa, xb in ((x0 + 0.003, xm - 0.005), (xm + 0.005, x1 - 0.003)):
            G.boite(M['alu'], xa, xb, Y, Y + 0.025, z0, z1)
            for xv in (xa + 0.03, xb - 0.03):
                for zv in (z0 + 0.03, z1 - 0.03):
                    if not _dans(xv, zv, eviter): vis((xv, Y, zv), (0, -1, 0))
        if z0 < zr - 0.05:
            G.boite(M['alu'], x0 - er, x0 - 0.005, Y + 0.003, yr - 0.004, z0, min(z1, zr))
            for yv in (Y + 0.04, yr - 0.035):
                for zv in (z0 + 0.03, min(z1, zr) - 0.03):
                    vis((x0 - er, yv, zv), (-1, 0, 0))
    G.boite(M['alu'], x0 - er - 0.002, x0, yr - 0.004, yr, zk, zr)
    coin(Gp, M['alu'], x0, Y, zk, min(zr, 2.65 + zs), er)

# ── les gaines ──
def gaine_A(G, Gp, M, xg, Y, zs, zh, z_ent, z_cache, coll):
    """Le cache-tuyaux d'une climatisation : la pièce d'entrée dans le mur, le cache bombé, un manchon, l'embout ;
    au-dessus, les tuyaux scotchés et leurs colliers, jusqu'à la ventouse ; la gaine noire annelée à côté."""
    w, d, fl = 0.14, 0.09, 0.05
    xa, xb = xg - w / 2, xg + w / 2
    # la pièce d'entrée : un capot plus profond, arrondi en haut, sur la sortie des tuyaux
    h = 0.26; pe = 0.125; rr = 0.03
    pts = [(Y, z_ent), (Y - pe + 0.012, z_ent), (Y - pe, z_ent + 0.012)] + arc(Y - pe + rr, z_ent + h - rr, rr, math.pi, math.pi / 2, 6) + [(Y, z_ent + h)]
    G.prisme(M['cache'], pts, xa - 0.015, xb + 0.015, axe='x', lisses=set(range(3, 9)))
    # le cache, coupé par un manchon, et son embout en haut
    p, ls = profil_bombe(xa, xb, Y, d, fl)
    pm, lm = profil_bombe(xa - 0.004, xb + 0.004, Y, d + 0.004, fl)
    zj = (z_ent + h + z_cache) / 2
    G.prisme(M['cache'], p, z_ent + h, zj - 0.025, lisses=ls)
    G.prisme(M['cache'], pm, zj - 0.025, zj + 0.025, lisses=lm)
    G.prisme(M['cache'], p, zj + 0.025, z_cache - 0.045, lisses=ls)
    G.prisme(M['cache'], pm, z_cache - 0.045, z_cache, lisses=lm)
    # au-dessus : deux tuyaux isolés, scotchés (le gros, le petit) ; leurs colliers ; la ventouse dans le mur
    ze = zh - 0.22; yt = Y - 0.045
    for k, (dx, r) in enumerate(((-0.02, 0.021), (0.022, 0.017))):
        cl.tube(f'pilier_A_tuyau_{k}', [(xg + dx, yt, z_cache), (xg + dx, yt, ze - 0.035)], r, M['scotch'], coll, lisse=False, res=4)
    z = z_cache + 0.35
    while z < ze - 0.2:
        Gp.boite(M['galva'], xg - 0.05, xg + 0.046, Y - 0.069, Y - 0.066, z - 0.01, z + 0.01)
        for xp in ((xg - 0.05, xg - 0.042), (xg + 0.04, xg + 0.048)):
            Gp.boite(M['galva'], *xp, Y - 0.066, Y, z - 0.01, z + 0.01)
            Gp.cyl(M['vis'], (sum(xp) / 2, Y - 0.069, z), (sum(xp) / 2, Y - 0.0725, z), 0.004, 8)
        z += 0.6
    Gp.cyl(M['cache'], (xg, Y, ze), (xg, Y - 0.012, ze), 0.078, 32)                 # la ventouse : la collerette, le capot
    Gp.cyl(M['cache'], (xg, Y - 0.012, ze), (xg, Y - 0.088, ze), 0.062, 32)
    # la gaine électrique noire, qui sort du mur à droite de la pièce d'entrée et monte à côté du cache
    xc = xb + 0.045; yc = Y - 0.018; za, zb = z_ent + 0.12, ze - 0.02
    cl.tube('pilier_A_gaine', [(xc, Y + 0.01, za), (xc, yc, za + 0.02), (xc, yc, za + 0.1), (xc, yc, zb - 0.12), (xc, yc, zb - 0.03), (xc, Y + 0.01, zb)],
            0.014, M['annele'], coll, res=3)
    for zz in (za, zb):
        Gp.anneau(M['caoutchouc'], (xc, Y, zz), (0, -1, 0), 0.014, 0.024, 0.0, 0.008)
    z = za + 0.35
    while z < zb - 0.2:
        Gp.boite(M['galva'], xc - 0.022, xc + 0.022, Y - 0.034, Y - 0.032, z - 0.006, z + 0.006)
        for s in (-1, 1):
            Gp.boite(M['galva'], xc + s * 0.022 - 0.004, xc + s * 0.022 + 0.004, Y - 0.032, Y, z - 0.006, z + 0.006)
        z += 0.5

def gaine_B(G, Gp, M, xg, Y, zs, zh, z_ent, secours, coll):
    """La descente d'eau en PVC (Ø 75), ses colliers à patte, ses manchons, son coude dans le mur, son scellement ;
    le conduit gris foncé qui sort du trottoir, sa boîte (à la hauteur de la référence), puis monte à la sortie de secours."""
    r = 0.0375; yc = Y - r - 0.03
    zc = zh - 0.16; R = Y - yc
    coude = [(xg, Y - R * math.cos(t), zc + R * math.sin(t)) for t in [math.pi / 2 * k / 12 for k in range(13)]]
    cl.tube('pilier_B_descente', [(xg, yc, zs)] + coude + [(xg, Y + 0.004, zc + R)], r, M['pvc'], coll, lisse=False, res=4)
    G.anneau(M['mortier'], (xg, yc, zs), (0, 0, 1), r, 0.075, 0.0, 0.035, r_out2=0.05)           # le scellement au pied
    G.anneau(M['pvc'], (xg, Y, zc + R), (0, -1, 0), r, 0.058, 0.0, 0.012)                   # la rosace du coude
    for zm in (zs + 1.9, zs + 3.9):                                                             # les manchons
        if zm < zc - 0.4: G.anneau(M['pvc'], (xg, yc, zm), (0, 0, 1), r, r + 0.005, 0.0, 0.085)
    z = zs + 0.9
    while z < zc - 0.3:                                                                         # les colliers à patte
        if not any(zm - 0.03 < z < zm + 0.12 for zm in (zs + 1.9, zs + 3.9)):
            Gp.anneau(M['colliers'], (xg, yc, z), (0, 0, 1), r, r + 0.003, -0.011, 0.011)
            Gp.boite(M['colliers'], xg - 0.006, xg + 0.006, yc + r + 0.0025, Y - 0.005, z - 0.008, z + 0.008)
            Gp.cyl(M['colliers'], (xg, Y, z), (xg, Y - 0.005, z), 0.014, 12)
            for s in (-1, 1):
                Gp.cyl(M['vis'], (xg + s * 0.0065, yc + r + 0.012, z), (xg + s * 0.012, yc + r + 0.012, z), 0.0035, 6)
        z += 1.0
    # le conduit et sa boîte
    sx0, sx1, sz = secours
    xk = sx1 - 0.09; bx0, bx1, bz0, bz1 = xk - 0.07, xk + 0.07, z_ent, z_ent + 0.14
    Gp.boite(M['boite'], bx0, bx1, Y - 0.065, Y, bz0, bz1)
    Gp.boite(M['boite'], bx0 + 0.004, bx1 - 0.004, Y - 0.07, Y - 0.065, bz0 + 0.004, bz1 - 0.004)
    for xv in (bx0 + 0.016, bx1 - 0.016):
        for zv in (bz0 + 0.016, bz1 - 0.016):
            Gp.cyl(M['vis'], (xv, Y - 0.07, zv), (xv, Y - 0.0725, zv), 0.0045, 8)
    yk = Y - 0.025; rk = 0.011
    cl.tube('pilier_B_conduit_bas', [(xk, yk, zs), (xk, yk, bz0)], rk, M['conduit'], coll, lisse=False, res=3)
    cl.tube('pilier_B_conduit_haut', [(xk, yk, bz1), (xk, yk, sz)], rk, M['conduit'], coll, lisse=False, res=3)
    G.anneau(M['mortier'], (xk, yk, zs), (0, 0, 1), rk, 0.03, 0.0, 0.02, r_out2=0.018)
    for zz, sgn in ((bz0, -1), (bz1, 1), (sz, -1)):                                              # les raccords
        Gp.anneau(M['conduit'], (xk, yk, zz), (0, 0, sgn), rk, rk + 0.005, 0.0, 0.022)
    for z in [zs + 0.45 + 0.6 * k for k in range(4)] + [bz1 + 0.35]:                            # les selles
        if z < sz - 0.1 and not bz0 - 0.03 < z < bz1 + 0.05:
            Gp.boite(M['colliers'], xk - 0.018, xk + 0.018, yk - rk - 0.002, yk - rk, z - 0.007, z + 0.007)
            for s in (-1, 1):
                Gp.boite(M['colliers'], xk + s * 0.018 - 0.004, xk + s * 0.018 + 0.004, yk - rk, Y, z - 0.007, z + 0.007)

def gaine_C(G, Gp, M, xg, Y, zs, zh, secours, coll):
    """La goulotte en acier peint (150 × 80), son couvercle vissé, ses éclisses ; la boîte de tirage et sa plaque ;
    le conduit vers la sortie de secours ; celui qui sort du trottoir."""
    w, d = 0.15, 0.08; xa, xb = xg - w / 2, xg + w / 2
    bx0, bx1, bz0, bz1 = xg - 0.13, xg + 0.13, 2.03 + zs, 2.37 + zs
    zt = zh - 0.06
    G.boite(M['goulotte'], xa, xb, Y - d, Y, bz1, zt)
    G.boite(M['goulotte'], xa - 0.002, xb + 0.002, Y - d - 0.004, Y, zt, zt + 0.01)              # le bouchon
    G.boite(M['goulotte'], xa - 0.001, xb + 0.001, Y - d - 0.003, Y - d, bz1, zt)                # le couvercle
    z = bz1 + 0.3
    while z < zt - 0.1:
        Gp.cyl(M['vis'], (xg, Y - d - 0.003, z), (xg, Y - d - 0.006, z), 0.005, 10); z += 0.6
    z = bz1 + 1.2
    while z < zt - 0.3:                                                                            # les éclisses
        Gp.boite(M['goulotte'], xa - 0.004, xb + 0.004, Y - d - 0.006, Y - d - 0.003, z - 0.03, z + 0.03)
        for s, xx in ((-1, xa), (1, xb)):
            Gp.boite(M['goulotte'], min(xx - s * 0.001, xx + s * 0.004), max(xx - s * 0.001, xx + s * 0.004), Y - d - 0.003, Y, z - 0.03, z + 0.03)
        z += 2.0
    # la boîte de tirage
    G.boite(M['goulotte'], bx0, bx1, Y - 0.13, Y, bz0, bz1)
    G.boite(M['goulotte'], bx0 - 0.003, bx1 + 0.003, Y - 0.136, Y - 0.13, bz0 - 0.003, bz1 + 0.003)
    for xv in (bx0 + 0.018, bx1 - 0.018):
        for zv in (bz0 + 0.018, bz1 - 0.018):
            Gp.cyl(M['vis'], (xv, Y - 0.136, zv), (xv, Y - 0.139, zv), 0.0055, 10)
    Gp.boite(M['plaque'], xg - 0.06, xg + 0.06, Y - 0.1375, Y - 0.136, bz1 - 0.085, bz1 - 0.045)
    cl.texte('pilier_C_plaque_texte', 'EP-3  200V', (xg, Y - 0.1379, bz1 - 0.065), 0.015, M['encre'], coll)
    # le conduit vers la sortie de secours : il sort du flanc gauche, tourne, monte jusqu'au fond du caisson
    sx0, sx1, sz = secours; xk = sx1 - 0.09; rk = 0.011; yk = Y - rk - 0.014; zk = bz0 + 0.27
    cl.tube('pilier_C_conduit_secours', [(bx0, yk, zk), (xk + 0.02, yk, zk), (xk, yk, zk + 0.02), (xk, yk, zk + 0.06), (xk, yk, sz)], rk, M['conduit'], coll, res=3)
    Gp.anneau(M['conduit'], (bx0, yk, zk), (-1, 0, 0), rk, rk + 0.006, 0.0, 0.02)
    Gp.anneau(M['conduit'], (xk, yk, sz), (0, 0, -1), rk, rk + 0.006, 0.0, 0.02)
    for z in (zk + 0.2,):
        Gp.boite(M['conduit'], xk - 0.018, xk + 0.018, yk - rk - 0.002, yk - rk, z - 0.007, z + 0.007)
        for s in (-1, 1):
            Gp.boite(M['conduit'], xk + s * 0.018 - 0.004, xk + s * 0.018 + 0.004, yk - rk, Y, z - 0.007, z + 0.007)
    # le conduit qui sort du trottoir (l'arrivée du câble), jusqu'au fond de la boîte
    xs = xg + 0.06; ys = Y - 0.035; rs = 0.014
    cl.tube('pilier_C_conduit_sol', [(xs, ys, zs), (xs, ys, bz0)], rs, M['conduit'], coll, lisse=False, res=3)
    G.anneau(M['fond'], (xs, ys, zs), (0, 0, 1), rs, 0.032, 0.0, 0.012)
    Gp.anneau(M['conduit'], (xs, ys, bz0), (0, 0, -1), rs, rs + 0.006, 0.0, 0.022)
    for z in (zs + 0.55, zs + 1.15, zs + 1.75):
        Gp.boite(M['conduit'], xs - 0.022, xs + 0.022, ys - rs - 0.002, ys - rs, z - 0.007, z + 0.007)
        for s in (-1, 1):
            Gp.boite(M['conduit'], xs + s * 0.022 - 0.004, xs + s * 0.022 + 0.004, ys - rs, Y, z - 0.007, z + 0.007)

# ── l'ensemble ──
def pilier(var, coll, x0=3.29, x1=4.52, y_face=12.0, z_sol=0.15, z_haut=6.0, z_retour=3.0, y_retour=12.25, ep=0.03,
           x_gaine=4.325, z_entree=2.31, z_cache=3.70, secours=(3.62, 4.22, 3.124), eviter=()):
    """secours : (x gauche, x droit, z du bas) de la sortie de secours que les conduits alimentent (B, C) ;
    eviter : des rectangles (x0, x1, z0, z1) de la face où rien ne se visse (ce qui est posé sur le pilier)."""
    M = mats(var); G = G3(); Gp = G3()
    racine = bpy.data.objects.new(f'pilier_{var}', None); coll.objects.link(racine)
    cl.RACINE[0] = racine
    Y = y_face; zs, zh, zr, yr = z_sol, z_haut, z_retour, y_retour
    if var == 'A':
        habillage_A(G, Gp, M, x0, x1, Y, zs, zh, zr, yr, ep)
        gaine_A(G, Gp, M, x_gaine, Y, zs, zh, z_entree, z_cache, coll)
    elif var == 'B':
        habillage_B(G, Gp, M, x0, x1, Y, zs, zh, zr, yr, ep)
        gaine_B(G, Gp, M, x_gaine, Y, zs, zh, z_entree, secours, coll)
    else:
        w = 0.15; ev = list(eviter) + [(x_gaine - 0.14, x_gaine + 0.14, zs, zh)]
        habillage_C(G, Gp, M, x0, x1, Y, zs, zh, zr, yr, ep, ev)
        gaine_C(G, Gp, M, x_gaine, Y, zs, zh, secours, coll)
    G.objets(coll, f'pilier_{var}', parent=racine, biseau=0.002)
    Gp.objets(coll, f'pilier_{var}_petit', parent=racine, biseau=0.0006)
    cl.RACINE[0] = None
    return racine
