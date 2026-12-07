# La ville, le kit : l'auvent de l'entrée du métro et ce qui le borde, en trois variantes.
# Retenu le 07/12 : A, la poutre en treillis Warren, à la hauteur de la référence (le défaut de la scène) ; B et C restent dans le kit.
# L'auvent : une dalle en porte-à-faux, une sous-face en panneaux, un bandeau de rive (sur lequel se fixent les petits panneaux
# de direction, comme dans la référence) avec sa couvertine et ses deux retours jusqu'à la façade. Sur le bord, au choix :
#   A  une poutre en treillis Warren (comme la référence) : deux membrures en cornière, des montants, des diagonales en W,
#      des goussets boulonnés ; 0,35 m de haut, peinte en brun-gris ;
#   B  un treillis croisé, à la manière des vieux ponts et des passerelles : des fers plats à 45°, rivetés à chaque croisement,
#      entre deux cornières, avec des poteaux ; 0,40 m, peint en vert ;
#   C  un garde-corps réglementaire de 1,10 m (poteaux, main courante, lisse, plinthe) en aluminium, et deux tirants
#      en inox, avec leurs ridoirs, qui tiennent l'auvent à la façade.
# Toutes les pièces d'un même matériau sont réunies en un seul objet (des milliers de pièces, peu d'objets).
# Les dimensions sont celles de la référence, projetées depuis la caméra (bandeau de 2,81 à 3,13 m, treillis au-dessus).
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl          # le matériau sali (crasse, coulures, rouille)

def mats(var):
    if var == 'A':
        peint = ((0.105, 0.094, 0.082), 0.55, 0.08)
        return dict(rive=cl.materiau('av_A_rive', peint[0], peint[1], peint[2], sale=((0.06, 0.055, 0.05), 0.5), coulures=0.6),
                    sous=cl.materiau('av_A_sous', (0.085, 0.08, 0.075), 0.7, 0.05, sale=((0.05, 0.05, 0.05), 0.4)),
                    acier=cl.materiau('av_A_acier', (0.15, 0.135, 0.12), 0.5, 0.1, sale=((0.07, 0.06, 0.05), 0.4), rouille=((0.11, 0.055, 0.03), 0.05)),
                    boulon=cl.materiau('av_A_boulon', (0.2, 0.19, 0.18), 0.45, 0.7),
                    dalle=cl.materiau('av_dalle', (0.18, 0.18, 0.17), 0.8, 0.3))
    if var == 'B':
        vert = (0.05, 0.13, 0.105)
        return dict(rive=cl.materiau('av_B_rive', vert, 0.5, 0.06, sale=((0.04, 0.06, 0.05), 0.45), coulures=0.5),
                    sous=cl.materiau('av_B_sous', (0.07, 0.085, 0.08), 0.7, 0.05, sale=((0.04, 0.05, 0.045), 0.4)),
                    acier=cl.materiau('av_B_acier', (0.06, 0.15, 0.12), 0.45, 0.06, sale=((0.04, 0.06, 0.05), 0.35), rouille=((0.12, 0.06, 0.035), 0.06)),
                    boulon=cl.materiau('av_B_rivet', (0.06, 0.15, 0.12), 0.4, 0.06),
                    dalle=cl.materiau('av_dalle', (0.18, 0.18, 0.17), 0.8, 0.3))
    return dict(rive=cl.materiau('av_C_rive', (0.6, 0.61, 0.62), 0.32, 0.65, sale=((0.42, 0.42, 0.41), 0.35), coulures=0.45),
                sous=cl.materiau('av_C_sous', (0.55, 0.56, 0.57), 0.35, 0.7, sale=((0.4, 0.4, 0.4), 0.3)),
                acier=cl.materiau('av_C_alu', (0.72, 0.73, 0.75), 0.28, 0.9, sale=((0.5, 0.5, 0.5), 0.2)),
                boulon=cl.materiau('av_C_inox', (0.8, 0.8, 0.8), 0.2, 1.0),
                dalle=cl.materiau('av_dalle', (0.18, 0.18, 0.17), 0.8, 0.3))

class Geo:
    """Toutes les pièces, rangées par matériau, puis un objet par matériau."""
    def __init__(s): s.bm = {}; s.mat = {}
    def _b(s, m):
        if m.name not in s.bm: s.bm[m.name] = bmesh.new(); s.mat[m.name] = m
        return s.bm[m.name]
    def boite(s, m, x0, x1, y0, y1, z0, z1):
        bm = s._b(m); r = bmesh.ops.create_cube(bm, size=1)
        bmesh.ops.transform(bm, matrix=Matrix.Translation(((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2)) @ Matrix.Diagonal((x1 - x0, y1 - y0, z1 - z0, 1)), verts=r['verts'])
    def barre(s, m, a, b, larg, ep, normale):
        """Un fer plat (ou un tube carré) de a à b : `ep` selon `normale`, `larg` dans l'autre sens."""
        a, b = Vector(a), Vector(b); d = b - a; L = d.length; d.normalize()
        v = Vector(normale); v = (v - d * v.dot(d)).normalized(); u = d.cross(v)
        M = Matrix(((u.x * larg, v.x * ep, d.x * L, 0), (u.y * larg, v.y * ep, d.y * L, 0), (u.z * larg, v.z * ep, d.z * L, 0), (0, 0, 0, 1)))
        bm = s._b(m); r = bmesh.ops.create_cube(bm, size=1)
        bmesh.ops.transform(bm, matrix=Matrix.Translation((a + b) / 2) @ M, verts=r['verts'])
    def cyl(s, m, a, b, r, n=12):
        a, b = Vector(a), Vector(b); d = b - a
        bm = s._b(m); res = bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r, depth=d.length)
        rot = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_matrix().to_4x4()
        bmesh.ops.transform(bm, matrix=Matrix.Translation((a + b) / 2) @ rot, verts=res['verts'])
        for f in {f for v in res['verts'] for f in v.link_faces}:
            if len(f.verts) == 4: f.smooth = True
    def objets(s, coll, prefixe, parent=None, biseau=0.0025):
        out = []
        for nom, bm in s.bm.items():
            me = bpy.data.meshes.new(f'{prefixe}_{nom}'); bm.to_mesh(me); bm.free()
            o = bpy.data.objects.new(f'{prefixe}_{nom}', me); coll.objects.link(o); me.materials.append(s.mat[nom])
            if parent: o.parent = parent
            if biseau:
                b = o.modifiers.new('biseau', 'BEVEL'); b.width = biseau; b.segments = 1
                b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); b.harden_normals = True
            out.append(o)
        s.bm = {}
        return out

# ── le repère d'un bord : P → Q à l'horizontale, n vers l'extérieur ──
class Bord:
    def __init__(s, P, Q, n):
        s.P, s.Q = Vector((*P, 0)), Vector((*Q, 0)); s.t = (s.Q - s.P).normalized(); s.n = Vector((*n, 0)).normalized()
        s.L = (s.Q - s.P).length
    def pt(s, sl, o, z):            # sl le long du bord, o vers l'intérieur (depuis la face extérieure), z la hauteur
        return s.P + s.t * sl - s.n * o + Vector((0, 0, z))

def corniere(G, m, B, z, haut, aile=0.05, ep=0.005, s0=0.0, s1=None, aile_en_haut=False):
    """Une cornière le long du bord : l'aile verticale devant (sur la face), l'aile horizontale vers l'intérieur, en bas ou en haut."""
    s1 = B.L if s1 is None else s1
    G.barre(m, B.pt(s0, ep / 2, z + aile / 2) if not aile_en_haut else B.pt(s0, ep / 2, z - aile / 2),
            B.pt(s1, ep / 2, z + aile / 2) if not aile_en_haut else B.pt(s1, ep / 2, z - aile / 2), aile, ep, B.n)
    zh = z + ep / 2 if not aile_en_haut else z - ep / 2
    G.barre(m, B.pt(s0, aile / 2, zh), B.pt(s1, aile / 2, zh), aile, ep, Vector((0, 0, 1)))

def warren(G, M, B, z0, h=0.345, pas_vise=0.55, poteau_fin=True):
    """A : la poutre en treillis Warren, avec ses montants et ses goussets boulonnés."""
    n = max(2, round(B.L / pas_vise)); p = B.L / n
    corniere(G, M['acier'], B, z0, 0, aile_en_haut=False)                  # la membrure basse (l'aile horizontale posée sur la rive)
    corniere(G, M['acier'], B, z0 + h, 0, aile_en_haut=True)               # la membrure haute
    zb, zt = z0 + 0.05, z0 + h - 0.05                                       # l'âme du treillis, entre les ailes verticales
    oa = 0.005 + 0.004                                                       # derrière les ailes verticales
    for i in range(n + 1):
        s = i * p
        sc = min(max(s, 0.025), B.L - 0.025)
        if i in (0, n) and poteau_fin:                                       # aux deux bouts, un poteau en tube carré
            G.barre(M['acier'], B.pt(sc, 0.03, z0 + 0.005), B.pt(sc, 0.03, z0 + h - 0.005), 0.05, 0.05, B.n)
        else:
            G.barre(M['acier'], B.pt(s, oa, zb - 0.02), B.pt(s, oa, zt + 0.02), 0.05, 0.008, B.n)
        if 0 < i < n:                                                        # les goussets (derrière l'âme) et leurs boulons (sur les ailes)
            for zz, zbl in ((z0 + 0.045, z0 + 0.025), (z0 + h - 0.045, z0 + h - 0.025)):
                G.barre(M['acier'], B.pt(s - 0.065, oa + 0.007, zz), B.pt(s + 0.065, oa + 0.007, zz), 0.075, 0.006, B.n)
                for db in (-0.035, 0.035):
                    G.cyl(M['boulon'], B.pt(s + db, -0.004, zbl), B.pt(s + db, 0.0005, zbl), 0.0085, 6)
        if i < n:                                                            # les diagonales en W (sans entrer dans les poteaux des bouts)
            sa, sb = max(s, 0.06), min(s + p, B.L - 0.06)
            a, b = (B.pt(sa, oa, zb), B.pt(sb, oa, zt)) if i % 2 == 0 else (B.pt(sa, oa, zt), B.pt(sb, oa, zb))
            G.barre(M['acier'], a, b, 0.04, 0.008, B.n)

def croise(G, M, B, z0, h=0.40, pas=0.19, poteaux=2.0):
    """B : le treillis croisé, riveté à chaque croisement, avec des poteaux."""
    corniere(G, M['acier'], B, z0, 0)
    corniere(G, M['acier'], B, z0 + h, 0, aile_en_haut=True)
    zb, zt = z0 + 0.045, z0 + h - 0.045; H = zt - zb; oa = 0.009
    def clip(s_a, s_b, za, zbb):                                            # coupe un segment aux bouts du bord
        lo, hi = 0.035, B.L - 0.035
        if (s_a < lo and s_b < lo) or (s_a > hi and s_b > hi): return None
        def at(sv): k = (sv - s_a) / (s_b - s_a); return za + (zbb - za) * k
        if s_a < lo: za, s_a = at(lo), lo
        if s_b > hi: zbb, s_b = at(hi), hi
        return s_a, s_b, za, zbb
    k0 = -int(H / pas) - 1; k1 = int(B.L / pas) + 1
    montantes, descendantes = [], []
    for k in range(k0, k1 + 1):
        s = k * pas
        for sens, liste in ((1, montantes), (-1, descendantes)):
            sa, sb = (s, s + H) if sens == 1 else (s + H, s)
            seg = clip(min(sa, sb), max(sa, sb), zb if sens == 1 else zt, zt if sens == 1 else zb)
            if seg is None: continue
            s_a, s_b, za, zz = seg
            G.barre(M['acier'], B.pt(s_a, oa + (0 if sens == 1 else 0.007), za), B.pt(s_b, oa + (0 if sens == 1 else 0.007), zz), 0.038, 0.006, B.n)
            liste.append((s_a, za, s_b, zz))
    for (a0, za0, a1, za1) in montantes:                                    # les rivets, aux croisements
        for (b0, zb0, b1, zb1) in descendantes:
            # montante : z = za0 + (s - a0) ; descendante : z = zb0 - (s - b0)... (pentes ±1)
            s = (b0 + a0 + zb0 - za0) / 2
            z = za0 + (s - a0)
            if a0 <= s <= a1 and b0 <= s <= b1 and zb <= z <= zt:
                G.cyl(M['boulon'], B.pt(s, oa + 0.016, z), B.pt(s, oa - 0.006, z), 0.009, 8)
    np_ = max(1, round(B.L / poteaux))
    for i in range(np_ + 1):
        sc = min(max(i * B.L / np_, 0.035), B.L - 0.035)
        G.barre(M['acier'], B.pt(sc, 0.035, z0 + 0.006), B.pt(sc, 0.035, z0 + h - 0.006), 0.06, 0.06, B.n)

def garde_corps(G, M, B, z0, h=1.10, eviter=(), pas_max=1.0, fin=None):
    """C : le garde-corps réglementaire : poteaux, main courante, lisse, plinthe, en aluminium.
    fin : où il s'arrête (sur un retour, avant le mur et ce qui y est fixé)."""
    L = B.L if fin is None else fin
    n = max(1, math.ceil(L / pas_max))
    while True:                                                              # des poteaux réguliers qui évitent les échelles du nom
        xs = [i * L / n for i in range(n + 1)]
        ok = all(not (a - 0.04 <= B.pt(x, 0, 0).x <= b + 0.04) for x in xs for (a, b) in eviter)
        if ok or n > 20: break
        n += 1
    o = 0.025
    for x in xs:
        sc = min(max(x, 0.02), L - 0.02)
        G.barre(M['acier'], B.pt(sc, o, z0 + 0.008), B.pt(sc, o, z0 + h - 0.042), 0.04, 0.04, B.n)
        G.barre(M['acier'], B.pt(sc, o, z0), B.pt(sc, o, z0 + 0.008), 0.1, 0.045, B.n)                      # la platine
    G.cyl(M['acier'], B.pt(0, o, z0 + h - 0.021), B.pt(L, o, z0 + h - 0.021), 0.021, 16)                     # la main courante
    G.cyl(M['acier'], B.pt(0, 0.059, z0 + h * 0.5), B.pt(L, 0.059, z0 + h * 0.5), 0.0135, 12)                # la lisse, derrière les poteaux
    G.barre(M['acier'], B.pt(0, 0.051, z0 + 0.06), B.pt(L, 0.051, z0 + 0.06), 0.1, 0.006, B.n)              # la plinthe, derrière aussi
    return xs

def tirant(G, M, x, y_bord, z_bord, y_mur, z_mur):
    """C : un tirant en inox, de la dalle à la façade, avec sa chape, son ridoir et sa platine murale."""
    a, b = Vector((x, y_bord, z_bord + 0.03)), Vector((x, y_mur - 0.012, z_mur))
    G.boite(M['boulon'], x - 0.06, x + 0.06, y_bord - 0.05, y_bord + 0.05, z_bord, z_bord + 0.012)            # la platine sur la dalle
    for sx in (-1, 1):                                                                                          # la chape
        G.barre(M['boulon'], Vector((x + sx * 0.0135, y_bord, z_bord + 0.012)), Vector((x + sx * 0.0135, y_bord, z_bord + 0.07)), 0.05, 0.008, Vector((1, 0, 0)))
    d = (b - a); m1 = a + d * 0.42; m2 = a + d * 0.58
    G.cyl(M['boulon'], a + Vector((0, 0, 0.02)), m1, 0.009, 10)
    G.cyl(M['boulon'], m1, m2, 0.016, 10)                                                                       # le ridoir
    G.cyl(M['boulon'], m2, b, 0.009, 10)
    G.boite(M['boulon'], x - 0.07, x + 0.07, y_mur - 0.012, y_mur, z_mur - 0.07, z_mur + 0.07)                 # la platine murale
    G.cyl(M['boulon'], Vector((x, y_mur - 0.012, z_mur)), Vector((x, y_mur - 0.045, z_mur)), 0.02, 10)

# ── l'auvent entier ──
def auvent(var, coll, x0=-2.92, x1=3.29, y_face=11.0, y_mur=12.0, z_bas=2.81, z_sous=2.95, z_dalle=3.13,
           eviter=(), tirants_x=(-1.0, 1.62), z_ancrage=4.9, retours=True):
    M = mats(var); G = Geo()
    ep = 0.06; cap = 0.015
    racine = bpy.data.objects.new(f'auvent_{var}', None); coll.objects.link(racine)
    # le bandeau de rive (sa face en y_face), la couvertine, les retours
    G.boite(M['rive'], x0, x1, y_face, y_face + ep, z_bas, z_dalle)
    G.boite(M['rive'], x0 - 0.01, x1 + 0.01, y_face - 0.012, y_face + ep + 0.01, z_dalle, z_dalle + cap)
    G.boite(M['rive'], x0, x1, y_face - 0.006, y_face, z_bas, z_bas + 0.02)                                      # le larmier
    for xa, xb in ((x0, x0 + ep), (x1 - ep, x1)):
        G.boite(M['rive'], xa, xb, y_face + ep, y_mur, z_bas, z_dalle)
        G.boite(M['rive'], xa - (0.01 if xa == x0 else 0), xb + (0.01 if xb == x1 else 0), y_face + ep, y_mur, z_dalle, z_dalle + cap)
    # la dalle et la sous-face (des panneaux, ou des lames pour C)
    G.boite(M['dalle'], x0 + ep, x1 - ep, y_face + ep, y_mur, z_dalle - 0.03, z_dalle)
    if var == 'C':
        y = y_face + ep
        while y < y_mur - 0.02:
            G.boite(M['sous'], x0 + ep, x1 - ep, y, min(y + 0.1, y_mur), z_sous - 0.02, z_sous); y += 0.112
    else:
        nx = max(1, round((x1 - x0 - 2 * ep) / 0.62)); w = (x1 - x0 - 2 * ep) / nx
        for i in range(nx):
            G.boite(M['sous'], x0 + ep + i * w + 0.004, x0 + ep + (i + 1) * w - 0.004, y_face + ep, y_mur, z_sous - 0.02, z_sous)
    # le bord
    zr = z_dalle + cap
    bords = [Bord((x0, y_face - 0.012), (x1, y_face - 0.012), (0, -1))]
    if retours:
        bords += [Bord((x0 - 0.01, y_face + 0.06), (x0 - 0.01, y_mur), (-1, 0)), Bord((x1 + 0.01, y_face + 0.06), (x1 + 0.01, y_mur), (1, 0))]
    for k, B in enumerate(bords):
        if var == 'A': warren(G, M, B, zr)
        elif var == 'B': croise(G, M, B, zr)
        else: garde_corps(G, M, B, zr, eviter=eviter if k == 0 else (), fin=None if k == 0 else B.L - 0.09)
    if var == 'C':
        for x in tirants_x: tirant(G, M, x, y_face + 0.12, z_dalle, y_mur, z_ancrage)
    return racine, G.objets(coll, f'auvent_{var}', racine)
