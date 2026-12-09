# La ville, le kit : la descente derrière les portiques (scène 1), du palier après les portiques (y = 16) jusqu'au bas, où un
# couloir tourne à droite vers les quais. Ce que montre la référence : un espace sombre, bleuté, où des bandes de lumière en
# travers du plafond descendent avec lui ; la demande du 09/12 : « une légère descente où tu peux voir les lumières au
# plafond descendre suivant la descente du couloir ». Recherche : ville/scenes/1-entree-du-metro/recherche/22-descente.
#
# Les variantes :
#   A  comme la référence : un large escalier en deux volées (16 × 32 cm, 26,6°) et un palier ; le plafond sombre suit la pente,
#      des réglettes en travers tous les 1,40 m ; des panneaux émaillés bleu nuit, un soubassement de granit noir ; la main
#      courante double le long des murs, une main courante au milieu (la montée et la descente).
#   B  la pente douce : un couloir en rampe (1/10, 14 m) qui descend lentement, puis un court escalier ; le carrelage blanc
#      des passages de Tokyo, une frise vert ligne qui suit la pente en escalier, deux lignes de réglettes dans la longueur ;
#      la bande de guidage jaune au milieu, les dalles d'éveil en haut et en bas de l'escalier.
#   C  les paliers : trois volées douces (15 × 34 cm) et deux paliers ; le plafond descend par marches, chaque ressaut porte une
#      ligne de lumière (les bandes horizontales de la référence) et un diffuseur dessous ; des panneaux de pierre claire, un sol
#      de granito, des nez de marche sombres ; les dalles d'éveil jaunes en haut et en bas de chaque volée.
#   D  le mélange (demandé le 09/12) : la pente douce de B, courte (5 m à 8 %), puis le large escalier de A et ses matières
#      (deux volées de 14 marches, 4,88 m plus bas en tout, 19,7 m de long) ;
#      le plafond suit la rampe puis descend doucement (14°, la moitié de la pente de l'escalier) : le bas devient un hall plus
#      haut ; une réglette en travers tous les 2,40 m, plus forte. Par la caméra de la référence, les réglettes tombent aux
#      hauteurs des siennes (v ≈ 124, 137, 155, 171, 183, 194 contre 134, 152, 169, 185, 197) : la référence a une pente douce.
# Dans les quatre : les marches et leurs nez à fleur (sans débord : vu d'en bas, son dessous sortait en tirets), les mains
# courantes à deux hauteurs (0,85 et 0,65 m) et leurs consoles, le panneau des quais sur le mur du fond, le panneau « Exit 4 »
# pour qui remonte, trois affiches lumineuses (ville/outils/descente_faces.py → ville/textures/descente/A), et le couloir des
# quais à droite, en bas. Sous un plafond haut (D), les panneaux restent à hauteur d'yeux.
# L'intérieur est marqué « abri » (une propriété des objets) et ses lampes sont écrites dans la scène (sc['lampes_abri']) :
# le rendu animé (rendu_2d.py) l'assombrit et l'éclaire par ses lampes, au lieu du ciel.
#
# usage : import descente ; descente.descente('A', coll)  → Y_FIN (le mur du fond)
import bpy, bmesh, json, math, os, random
from mathutils import Vector
import murs, panneaux

XG, XD = murs.XG, murs.XD
XC = (XG + XD) / 2
Y0, Z0, Z_HAUT = 16.0, 0.15, 2.995                 # le palier après les portiques, le trottoir, le plafond de l'entrée (5 mm dessous)
TEXTURES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'descente'))
LAMPES = []                                        # les lampes de l'abri : (a, b, n, intensité, couleur), pour le rendu animé

# ── le profil du sol le long de y : des plats, des rampes, des volées (n contremarches de h, giron g) ──
class Profil:
    def __init__(s, y0, z0): s.seg, s.y, s.z = [], y0, z0
    def plat(s, L): s.seg.append(('plat', s.y, s.y + L, s.z, s.z)); s.y += L
    def rampe(s, L, dz): s.seg.append(('rampe', s.y, s.y + L, s.z, s.z - dz)); s.y += L; s.z -= dz
    def volee(s, n, h, g):
        s.seg.append(('volee', s.y, s.y + (n - 1) * g, s.z, s.z - n * h, n, h, g)); s.y += (n - 1) * g; s.z -= n * h
    def morceaux(s):
        """Les morceaux du sol entre les contremarches : (ya, yb, za, zb) ; un plat et une marche sont horizontaux."""
        out = []
        for sg in s.seg:
            if sg[0] != 'volee': out.append(sg[1:5]); continue
            _, ya, yb, zt, zb, n, h, g = sg
            for k in range(1, n): out.append((ya + (k - 1) * g, ya + k * g, zt - k * h, zt - k * h))
        return out
    def sol(s, y):
        for ya, yb, za, zb in s.morceaux():
            if ya - 1e-6 <= y < yb + 1e-6: return za + (zb - za) * (y - ya) / max(yb - ya, 1e-6)
        return s.z
    def nez(s):
        """La ligne des nez de marche (la main courante en suit la pente), en points (y, z) : sur une volée, du premier nez à un
        giron après le dernier (la main courante file encore d'une marche avant de redevenir horizontale)."""
        pts = [(s.seg[0][1], s.seg[0][3])]
        for sg in s.seg:
            if sg[0] == 'volee':
                _, ya, yb, zt, zb, n, h, g = sg
                if abs(ya - pts[-1][0]) > 1e-6: pts.append((ya, zt))
                pts.append((yb + g, zb))
            else:
                if sg[2] > pts[-1][0] + 1e-6: pts.append((sg[2], sg[4]))
        return pts

def interp(pts, y):
    if y <= pts[0][0]: return pts[0][1]
    for (ya, za), (yb, zb) in zip(pts, pts[1:]):
        if ya <= y <= yb: return za + (zb - za) * (y - ya) / max(yb - ya, 1e-9)
    return pts[-1][1]

def decale(pts, dz): return [(y, z + dz) for y, z in pts]

# ── la géométrie : un maillage par matériau ; chaque face garde sa teinte (l'attribut « teinte » de murs.materiau) ──
class Lot:
    def __init__(s): s.bm = {}
    def _b(s, m):
        if m.name not in s.bm:
            bm = bmesh.new(); bm.loops.layers.float_color.new('teinte'); s.bm[m.name] = (bm, m)
        return s.bm[m.name][0]
    def _t(s, bm, fs, t, lisse=False):
        lay = bm.loops.layers.float_color['teinte']
        for f in fs:
            f.smooth = lisse
            for l in f.loops: l[lay] = (t[0], t[1], t[2], 1.0)
    def face(s, m, pts, attendu, t=(1, 1, 1)):
        q = []
        for p in pts:
            if not q or (Vector(p) - q[-1]).length > 1e-5: q.append(Vector(p))
        if len(q) > 2 and (q[0] - q[-1]).length < 1e-5: q.pop()
        if len(q) < 3: return
        bm = s._b(m); vs = [bm.verts.new(p) for p in q]
        try: f = bm.faces.new(vs)
        except ValueError: return
        f.normal_update()
        if f.normal.dot(Vector(attendu)) < 0: f.normal_flip()
        s._t(bm, [f], t)
    def prisme(s, m, pts, v, t=(1, 1, 1)):
        """Le polygone pts (plan, convexe ou non) extrudé du vecteur v : une pièce fermée."""
        bm = s._b(m); v = Vector(v)
        a = [bm.verts.new(Vector(p)) for p in pts]; b = [bm.verts.new(Vector(p) + v) for p in pts]
        fs = [bm.faces.new(a), bm.faces.new(b[::-1])]
        for i in range(len(pts)):
            j = (i + 1) % len(pts); fs.append(bm.faces.new((a[i], a[j], b[j], b[i])))
        bmesh.ops.recalc_face_normals(bm, faces=fs); s._t(bm, fs, t)
    def boite(s, m, x0, x1, y0, y1, z0, z1, t=(1, 1, 1)):
        s.prisme(m, [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], (0, 0, z1 - z0), t)
    def tube(s, m, pts, r, k=10, t=(1, 1, 1), haut=(0, 0, 1)):
        """Un tube le long d'une ligne brisée (une main courante, une console) : un anneau à chaque point, dans le plan bissecteur."""
        bm = s._b(m); P = [Vector(p) for p in pts]; anneaux = []
        for i, p in enumerate(P):
            d0 = (P[i] - P[i - 1]).normalized() if i else None
            d1 = (P[i + 1] - P[i]).normalized() if i < len(P) - 1 else None
            tg = ((d0 or Vector()) + (d1 or Vector())).normalized()
            h = Vector(haut); u = (h - h.dot(tg) * tg)
            if u.length < 1e-4: u = Vector((1, 0, 0)) - Vector((1, 0, 0)).dot(tg) * tg
            u.normalize(); w = tg.cross(u)
            anneaux.append([bm.verts.new(p + r * (math.cos(2 * math.pi * j / k) * u + math.sin(2 * math.pi * j / k) * w)) for j in range(k)])
        fs = []
        for A, B in zip(anneaux, anneaux[1:]):
            for j in range(k):
                jj = (j + 1) % k; fs.append(bm.faces.new((A[j], A[jj], B[jj], B[j])))
        s._t(bm, fs, t, lisse=True)
        bouts = [bm.faces.new(anneaux[0][::-1]), bm.faces.new(anneaux[-1])]
        s._t(bm, bouts, t)
        bmesh.ops.recalc_face_normals(bm, faces=fs + bouts)
    def objets(s, coll, prefixe):
        out = []
        for nom, (bm, m) in s.bm.items():
            me = bpy.data.meshes.new(f'{prefixe}_{nom}'); bm.to_mesh(me); bm.free(); me.materials.append(m)
            o = bpy.data.objects.new(f'{prefixe}_{nom}', me); coll.objects.link(o); out.append(o)
        s.bm = {}
        return out

# ── les plans des parois : u le long de la paroi, z la hauteur, d la profondeur derrière la face ──
class Plan:
    def __init__(s, sorte, k): s.sorte, s.k = sorte, k
    def pt(s, u, z, d=0.0):
        if s.sorte == 'G': return (s.k - d, u, z)          # le mur de gauche, tourné vers +x
        if s.sorte == 'D': return (s.k + d, u, z)          # le mur de droite, tourné vers −x
        if s.sorte == 'F': return (u, s.k + d, z)          # un mur de fond, tourné vers −y
        return (u, s.k - d, z)                             # 'R' : tourné vers +y
    @property
    def n(s): return {'G': (1, 0, 0), 'D': (-1, 0, 0), 'F': (0, -1, 0), 'R': (0, 1, 0)}[s.sorte]

def _coupe(fn_pts, r, a, b):
    """Les u où la ligne brisée fn_pts croise la hauteur r, entre a et b."""
    out = []
    for (ua, za), (ub, zb) in zip(fn_pts, fn_pts[1:]):
        if (za - r) * (zb - r) < 0:
            u = ua + (r - za) * (ub - ua) / (zb - za)
            if a < u < b: out.append(u)
    return out

def paroi(L, P, u0, u1, bas, haut, m, m_joint, W, H, j, uo, zo, rng, k=0.04, couleur=None):
    """Une paroi en panneaux (ou en carreaux) de W × H, joints de j, entre la ligne bas et la ligne haut (des lignes brisées
    (u, z)) : chaque panneau est coupé en biais où les lignes passent. Le fond des joints est 3 mm derrière (des joints peu
    profonds : le dessin animé les lit à leur couleur, sans trait). couleur(u, z) → un autre matériau (une frise)."""
    # le fond des joints, d'un tenant
    us = sorted({u0, u1} | {u for u, _ in bas + haut if u0 < u < u1})
    for a, b in zip(us, us[1:]):
        L.face(m_joint, [P.pt(a, interp(bas, a), 0.003), P.pt(b, interp(bas, b), 0.003), P.pt(b, interp(haut, b), 0.003),
                         P.pt(a, interp(haut, a), 0.003)], P.n)
    zmin = min(z for _, z in bas); zmax = max(z for _, z in haut)
    c0 = math.floor((u0 - uo) / W); r0 = math.floor((zmin - zo) / H)
    for ci in range(c0, c0 + int((u1 - u0) / W) + 3):
        a = max(u0, uo + ci * W + j / 2); b = min(u1, uo + (ci + 1) * W - j / 2)
        if b - a < 0.004: continue
        for ri in range(r0, r0 + int((zmax - zmin) / H) + 3):
            za_, zb_ = zo + ri * H + j / 2, zo + (ri + 1) * H - j / 2
            if zb_ < zmin or za_ > zmax: continue
            cut = sorted({a, b} | {u for u, _ in bas + haut if a < u < b} | set(_coupe(bas, za_, a, b)) | set(_coupe(bas, zb_, a, b))
                         | set(_coupe(haut, za_, a, b)) | set(_coupe(haut, zb_, a, b)))
            t = murs._teinte(rng, k); mm = m
            if couleur:
                mm = couleur((a + b) / 2, (za_ + zb_) / 2) or m
            for ua, ub in zip(cut, cut[1:]):
                la, lb = max(za_, interp(bas, ua)), max(za_, interp(bas, ub))
                ha, hb = min(zb_, interp(haut, ua)), min(zb_, interp(haut, ub))
                if ha - la < 1e-4 and hb - lb < 1e-4: continue
                L.face(mm, [P.pt(ua, la), P.pt(ub, lb), P.pt(ub, max(hb, lb)), P.pt(ua, max(ha, la))], P.n, t)

def dallage(L, m, m_joint, x0, x1, ya, yb, za, zb, pas, j, rng, k=0.04, ox=None, oy=Y0):
    """Un sol en dalles de pas × pas (posé sur un plan qui peut pencher en y, de za à zb) et ses joints 2 mm dessous."""
    def z(y): return za + (zb - za) * (y - ya) / max(yb - ya, 1e-9)
    L.face(m_joint, [(x0, ya, za - 0.002), (x1, ya, za - 0.002), (x1, yb, zb - 0.002), (x0, yb, zb - 0.002)], (0, 0, 1))
    ox = XG if ox is None else ox
    for i in range(math.floor((x0 - ox) / pas), math.ceil((x1 - ox) / pas)):
        a, b = max(x0, ox + i * pas + j / 2), min(x1, ox + (i + 1) * pas - j / 2)
        if b - a < 0.004: continue
        for q in range(math.floor((ya - oy) / pas), math.ceil((yb - oy) / pas)):
            c, d = max(ya, oy + q * pas + j / 2), min(yb, oy + (q + 1) * pas - j / 2)
            if d - c < 0.004: continue
            L.face(m, [(a, c, z(c)), (b, c, z(c)), (b, d, z(d)), (a, d, z(d))], (0, 0, 1), murs._teinte(rng, k))

def podo(L, m, x0, y0, zf, type_, sens='y'):
    """Une dalle podotactile 30 × 30 posée sur le sol (zf(y) : il peut pencher) : ses 4 barrettes ou ses 25 plots, 5 mm."""
    L.face(m, [(x0 + 0.002, y0 + 0.002, zf(y0 + 0.002) + 0.001), (x0 + 0.298, y0 + 0.002, zf(y0 + 0.002) + 0.001),
               (x0 + 0.298, y0 + 0.298, zf(y0 + 0.298) + 0.001), (x0 + 0.002, y0 + 0.298, zf(y0 + 0.298) + 0.001)], (0, 0, 1))
    if type_ == 'plots':
        for i in range(5):
            for jj in range(5):
                cx, cy = x0 + 0.03 + 0.06 * i, y0 + 0.03 + 0.06 * jj; z = zf(cy)
                L.prisme(m, [(cx + 0.0115 * math.cos(a), cy + 0.0115 * math.sin(a), z) for a in
                             (2 * math.pi * q / 8 for q in range(8))], (0, 0, 0.005))
    else:
        for i in range(4):
            c = 0.0375 + 0.075 * i
            if sens == 'y':
                a, b = (x0 + c - 0.0085, x0 + c + 0.0085), (y0 + 0.02, y0 + 0.28)
                L.prisme(m, [(a[0], b[0], zf(b[0])), (a[1], b[0], zf(b[0])), (a[1], b[1], zf(b[1])), (a[0], b[1], zf(b[1]))], (0, 0, 0.005))
            else:
                a, b = (x0 + 0.02, x0 + 0.28), (y0 + c - 0.0085, y0 + c + 0.0085)
                L.prisme(m, [(a[0], b[0], zf(b[0])), (a[1], b[0], zf(b[0])), (a[1], b[1], zf(b[1])), (a[0], b[1], zf(b[1]))], (0, 0, 0.005))

# ── les matériaux ──
def emission(nom, couleur, force):
    if nom in murs.M: return murs.M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*couleur, 1); b.inputs['Emission Color'].default_value = (*couleur, 1)
    b.inputs['Emission Strength'].default_value = force; murs.M[nom] = m; return m

def mats(var):
    mt = murs.materiau
    M = dict(inox=mt('de_inox', (0.70, 0.71, 0.72), 0.3), console=mt('de_console', (0.55, 0.56, 0.57), 0.35),
             boitier=mt('de_boitier', (0.20, 0.21, 0.22), 0.5), lampe=emission('de_lampe', (1.0, 0.98, 0.93), 8.0),
             coque=mt('de_coque', (0.18, 0.18, 0.19), 0.9), jaune=mt('de_jaune', (0.86, 0.64, 0.06), 0.5, sale=((0.5, 0.38, 0.1), 0.3)),
             vert=mt('de_vert', (0.16, 0.50, 0.38), 0.4))
    if var in ('A', 'D'):                                             # (D : les matières de A)
        M.update(panneau=mt('de_A_panneau', (0.21, 0.26, 0.37), 0.35, sale=((0.17, 0.20, 0.27), 0.2)),
                 joint=mt('de_A_joint', (0.05, 0.055, 0.065), 0.7), plinthe=murs.granit('de_A_granit'),
                 plafond=mt('de_A_plafond', (0.12, 0.13, 0.16), 0.8), plafond_joint=mt('de_A_plafond_joint', (0.04, 0.04, 0.05), 0.9),
                 dalle=mt('de_A_dalle', (0.29, 0.29, 0.30), 0.4, sale=((0.2, 0.2, 0.2), 0.3)),
                 dalle_joint=mt('de_A_dalle_joint', (0.10, 0.10, 0.10), 0.9),
                 marche=mt('de_A_marche', (0.34, 0.34, 0.35), 0.45, sale=((0.22, 0.22, 0.22), 0.3)),
                 nez=mt('de_A_nez', (0.66, 0.65, 0.61), 0.5, sale=((0.4, 0.39, 0.36), 0.3)))
    elif var == 'B':
        M.update(panneau=mt('de_B_carreau', (0.80, 0.79, 0.74), 0.25, sale=((0.62, 0.60, 0.55), 0.2)),
                 joint=mt('de_B_joint', (0.46, 0.46, 0.44), 0.8), plinthe=mt('de_B_plinthe', (0.40, 0.40, 0.40), 0.5),
                 plafond=mt('de_B_alu', (0.70, 0.71, 0.72), 0.35), plafond_joint=mt('de_B_alu_joint', (0.10, 0.10, 0.11), 0.9),
                 dalle=mt('de_B_dalle', (0.55, 0.55, 0.54), 0.5, sale=((0.36, 0.35, 0.33), 0.35)),
                 dalle_joint=mt('de_B_dalle_joint', (0.24, 0.24, 0.24), 0.9),
                 marche=mt('de_B_marche', (0.52, 0.52, 0.51), 0.5, sale=((0.34, 0.33, 0.31), 0.35)),
                 nez=M['jaune'], frise=mt('de_B_frise', (0.16, 0.52, 0.40), 0.25))
    else:
        M.update(panneau=mt('de_C_pierre', (0.60, 0.57, 0.52), 0.4, sale=((0.47, 0.44, 0.40), 0.25)),
                 joint=mt('de_C_joint', (0.24, 0.23, 0.21), 0.8), plinthe=M['inox'],
                 plafond=mt('de_C_plafond', (0.64, 0.65, 0.66), 0.5), plafond_joint=mt('de_C_plafond_joint', (0.16, 0.16, 0.17), 0.9),
                 ressaut=mt('de_C_ressaut', (0.72, 0.72, 0.71), 0.5),
                 dalle=mt('de_C_terrazzo', (0.50, 0.48, 0.45), 0.4),
                 dalle_joint=mt('de_C_dalle_joint', (0.22, 0.21, 0.2), 0.9),
                 marche=mt('de_C_marche', (0.48, 0.46, 0.43), 0.45), nez=mt('de_C_nez', (0.26, 0.25, 0.24), 0.5))
    return M

# ── les variantes : le profil du sol, le plafond, les lumières ──
def config(var):
    P = Profil(Y0, Z0)
    if var == 'A':
        P.plat(1.2); P.volee(16, 0.16, 0.32); P.plat(1.8); P.volee(16, 0.16, 0.32); P.plat(3.0)
        y_bas = P.seg[3][2]
        plafond = [(Y0, Z_HAUT), (Y0 + 1.2, Z_HAUT), (y_bas, P.z + 2.85), (P.y, P.z + 2.85)]
        return dict(P=P, plafond=plafond, centre=True, W=0.90, H=0.60, j=0.012, pas=0.30, plinthe=0.13)
    if var == 'D':
        P.plat(0.6); P.rampe(5.0, 0.40); P.plat(1.0); P.volee(14, 0.16, 0.32); P.plat(1.8); P.volee(14, 0.16, 0.32); P.plat(3.0)
        y_r = P.seg[1][2]; z_r = Z_HAUT - 0.40                         # le plafond suit la rampe (2,85 m au-dessus)
        y_c = P.seg[-2][2] + 0.32; z_c = z_r - 0.25 * (y_c - y_r)       # puis descend à 25 % (14°) jusqu'au bas de l'escalier
        plafond = [(Y0, Z_HAUT), (Y0 + 0.6, Z_HAUT), (y_r, z_r), (y_c, z_c), (P.y, z_c)]
        return dict(P=P, plafond=plafond, centre=True, W=0.90, H=0.60, j=0.012, pas=0.30, plinthe=0.13, reglettes=(Y0 + 1.2, 2.40, 1.5))      # (plus espacées, plus hautes : plus fortes)
    if var == 'B':
        P.plat(0.6); P.rampe(14.0, 1.4); P.plat(2.0); P.volee(10, 0.16, 0.32); P.plat(2.4)
        y_e = P.seg[3][1]; y_b = P.seg[3][2]; z_e = P.seg[3][3]
        plafond = [(Y0, Z_HAUT), (Y0 + 0.6, Z_HAUT), (Y0 + 14.6, Z_HAUT - 1.4), (y_e + 0.05, z_e + 2.845),
                   (y_b + 0.32, P.z + 2.75), (P.y, P.z + 2.75)]
        return dict(P=P, plafond=plafond, centre=False, W=0.20, H=0.20, j=0.006, pas=0.30, plinthe=0.10)
    P.plat(1.0)
    for i in range(3):
        P.volee(11, 0.15, 0.34); P.plat(1.5 if i < 2 else 2.8)
    # le plafond par marches : un plateau tous les trois girons, 2,75 m au-dessus du nez le plus haut qu'il couvre
    nez = P.nez(); plateaux = []; y = Y0
    bornes = [Y0]
    for sg in P.seg:
        if sg[0] == 'volee':
            _, ya, yb, zt, zb, n, h, g = sg
            yy = ya + g
            while yy < yb + g - 1e-6: bornes.append(yy); yy += 3 * g
            bornes.append(yb + g)
    bornes = sorted(set(round(b, 4) for b in bornes)) + [P.y]
    for a, b in zip(bornes, bornes[1:]):
        z = min(Z_HAUT, interp(nez, a) + 2.75)
        if plateaux and abs(plateaux[-1][2] - z) < 1e-4: plateaux[-1] = (plateaux[-1][0], b, z)
        else: plateaux.append((a, b, z))
    return dict(P=P, plateaux=plateaux, centre=True, W=1.20, H=0.60, j=0.010, pas=0.60, plinthe=0.10)

def plafond_de(cf):
    """Le dessous du plafond en ligne brisée (y, z) ; par marches pour C (des sauts verticaux aux ressauts)."""
    if 'plafond' in cf: return cf['plafond']
    pts = []
    for a, b, z in cf['plateaux']: pts += [(a, z), (b, z)]
    return pts

# ── l'ensemble ──
def descente(var, coll, graine=11, ouvert=False):
    """ouvert : le bas s'ouvre sur le quai (quai.py) ; ni mur du fond, ni couloir à droite, ni panneau des quais."""
    rng = random.Random(graine); M = mats(var); cf = config(var); P = cf['P']; L = Lot()
    LAMPES.clear()
    Y_FIN = P.y; Z_BAS = P.z
    nez = P.nez(); pl = plafond_de(cf)
    # les deux murs le long de la descente : le soubassement, puis les panneaux jusqu'au plafond
    plinthe = decale(nez, cf['plinthe'])
    haut_mur = [(y, interp(pl, y) if 'plafond' in cf else z) for y, z in pl]          # (C : les sauts du plafond par marches)
    ouv = None if ouvert else (Y_FIN - 2.6, Y_FIN - 0.4, Z_BAS, Z_BAS + 2.5)          # le couloir des quais, à droite en bas
    frise = None
    if var == 'B':
        def frise(u, z):
            n0 = interp(nez, u)
            return M['frise'] if n0 + 1.36 <= z <= n0 + 1.56 else None
    for P_ in (Plan('G', XG), Plan('D', XD)):
        morceaux = [(Y0, Y_FIN)] if P_.sorte == 'G' or not ouv else [(Y0, ouv[0]), (ouv[0], ouv[1]), (ouv[1], Y_FIN)]
        for a, b in morceaux:
            trou = bool(ouv) and P_.sorte == 'D' and a == ouv[0]
            bas = [(a, ouv[3])] + [(b, ouv[3])] if trou else [p for p in plinthe if a < p[0] < b]
            if not trou:
                bas = [(a, interp(plinthe, a))] + bas + [(b, interp(plinthe, b))]
            haut = [(a, interp(haut_mur, a))] + [p for p in haut_mur if a < p[0] < b] + [(b, interp(haut_mur, b))]
            if 'plateaux' in cf:                                         # C : le mur monte jusqu'au plateau qui le couvre
                haut = [(a, max(z for y0_, y1_, z in cf['plateaux'] if y0_ <= a + 1e-6 and a < y1_ + 1e-6))]
                for y0_, y1_, z in cf['plateaux']:
                    if a < y1_ and y0_ < b: haut += [(max(a, y0_) + 1e-4, z), (min(b, y1_), z)]
                haut = sorted(haut)
            paroi(L, P_, a, b, bas, haut, M['panneau'], M['joint'], cf['W'], cf['H'], cf['j'], Y0, -10.0, rng, couleur=frise)
        # le soubassement (sur la longueur, sauf l'ouverture) : entre le sol (marche par marche) et la ligne de la plinthe
        for ya, yb, za, zb in P.morceaux():
            if ouv and P_.sorte == 'D' and ya < ouv[1] and yb > ouv[0]:
                for c, d in ((ya, min(yb, ouv[0])), (max(ya, ouv[1]), yb)):
                    if d - c > 0.004:
                        zc = za + (zb - za) * (c - ya) / (yb - ya); zd = za + (zb - za) * (d - ya) / (yb - ya)
                        L.prisme(M['plinthe'], [P_.pt(c, zc, 0.0), P_.pt(d, zd, 0.0), P_.pt(d, interp(plinthe, d), 0.0),
                                                P_.pt(c, interp(plinthe, c), 0.0)], Vector(P_.n) * 0.010)
                continue
            L.prisme(M['plinthe'], [P_.pt(ya, za, 0.0), P_.pt(yb, zb, 0.0), P_.pt(yb, interp(plinthe, yb), 0.0),
                                    P_.pt(ya, interp(plinthe, ya), 0.0)], Vector(P_.n) * 0.010)
        # la coque derrière (elle ferme le volume)
        x0, x1 = (XG - 0.40, XG - 0.006) if P_.sorte == 'G' else (XD + 0.006, XD + 0.40)
        for a, b, z0_, z1_ in ([(Y0, Y_FIN + (0.4 if P_.sorte == 'G' else 0.0), Z_BAS - 0.6, 3.2)] if P_.sorte == 'G' or not ouv else
                               [(Y0, ouv[0], Z_BAS - 0.6, 3.2), (ouv[0], ouv[1], ouv[3], 3.2), (ouv[1], Y_FIN + 0.4, Z_BAS - 0.6, 3.2)]):
            L.boite(M['coque'], x0, x1, a, b, z0_, z1_)
    # le mur du fond (sauf quand le bas s'ouvre sur le quai)
    F = Plan('F', Y_FIN); zf = interp(pl, Y_FIN - 0.01)
    if not ouvert: paroi(L, F, XG, XD, [(XG, Z_BAS + cf['plinthe']), (XD, Z_BAS + cf['plinthe'])], [(XG, zf), (XD, zf)], M['panneau'], M['joint'],
          cf['W'], cf['H'], cf['j'], XG, -10.0, rng)
    if not ouvert:
        L.prisme(M['plinthe'], [F.pt(XG, Z_BAS), F.pt(XD, Z_BAS), F.pt(XD, Z_BAS + cf['plinthe']), F.pt(XG, Z_BAS + cf['plinthe'])], (0, -0.010, 0))
        L.boite(M['coque'], XG - 0.4, XD + 0.4, Y_FIN + 0.006, Y_FIN + 0.4, Z_BAS - 0.6, 3.2)
    # le sol : les plats et les rampes en dalles, les marches (le giron, son nez antidérapant, la masse dessous)
    for i_, sg in enumerate(P.seg):
        if sg[0] in ('plat', 'rampe'):
            _, ya, yb, za, zb = sg
            yd = yb - 0.04 if i_ + 1 < len(P.seg) and P.seg[i_ + 1][0] == 'volee' else yb    # (le nez du palier prend les 4 derniers cm)
            dallage(L, M['dalle'], M['dalle_joint'], XG, XD, ya, yd, za, za + (zb - za) * (yd - ya) / (yb - ya), cf['pas'], 0.004, rng)
            L.prisme(M['marche'], [(XG - 0.4, ya, za - 0.004), (XG - 0.4, yb, zb - 0.004), (XG - 0.4, yb, zb - 0.6), (XG - 0.4, ya, za - 0.6)],
                     (XD - XG + 0.8, 0, 0))
        else:
            _, ya, yb, zt, zb, n, h, g = sg
            for k in range(1, n):
                y_a, y_b, z = ya + (k - 1) * g, ya + k * g, zt - k * h
                L.boite(M['marche'], XG, XD, y_a, y_b - 0.04, z - 0.05, z, murs._teinte(rng, 0.03))
                L.boite(M['nez'], XG, XD, y_b - 0.04, y_b, z - 0.05, z)          # le nez, à fleur du giron et de la contremarche
                                                                                 # (un débord : son dessous, vu d'en bas, en tirets)
                L.boite(M['marche'], XG - 0.4, XD + 0.4, y_a, y_b, z - 0.40, z - 0.05)      # la masse (et la contremarche)
            # le nez du palier du haut, au premier giron
            L.boite(M['nez'], XG, XD, ya - 0.04, ya, zt - 0.05, zt)
    # le plafond
    if 'plafond' in cf:
        _plafond_pente(L, M, pl, var, rng, cf.get('reglettes', (Y0 + 0.75, 1.40, 1.0)))
    else:
        _plafond_marches(L, M, cf['plateaux'], rng)
    # les mains courantes
    _mains_courantes(L, M, P, nez, cf, Y_FIN, ouv)
    # le jaune : B la bande de guidage et les dalles d'éveil ; C les dalles d'éveil en haut et en bas
    if var == 'B':
        sg = P.seg[3]; y_e, y_b = sg[1], sg[2]
        y = Y0
        while y + 0.3 <= y_e - 0.6 + 1e-6:
            podo(L, M['jaune'], XC - 0.15, y, P.sol, 'barres'); y += 0.3
        for x in _rangee():
            podo(L, M['jaune'], x, y_e - 0.6, P.sol, 'plots'); podo(L, M['jaune'], x, y_b + 0.3, P.sol, 'plots')
    if var == 'C':
        for sg in P.seg:
            if sg[0] == 'volee':
                for x in _rangee(): podo(L, M['jaune'], x, sg[1] - 0.6, P.sol, 'plots'); podo(L, M['jaune'], x, sg[2] + 0.3, P.sol, 'plots')
    # le couloir des quais, à droite en bas
    if ouv: _couloir(L, M, ouv, rng)
    objs = L.objets(coll, f'descente_{var}')
    _panneaux(var, coll, P, nez, pl, Y_FIN, Z_BAS, cf, quais=not ouvert)
    for o in coll.all_objects: o['abri'] = 1.0
    sc = bpy.context.scene
    sc['lampes_abri'] = json.dumps(LAMPES); sc['abri_rampe'] = [Y0, Y0 + 1.6]
    return Y_FIN

def _rangee():
    """Les dalles d'éveil en travers de l'escalier : de 30 cm du mur à 30 cm du mur, au pas de 30 cm."""
    n = int((XD - XG - 0.6) / 0.3); x0 = XC - n * 0.15
    return [x0 + 0.3 * i for i in range(n)]

def _plafond_pente(L, M, pl, var, rng, reglettes=(Y0 + 0.75, 1.40, 1.0)):
    # la longueur le long du plafond, pour poser les panneaux en rangs réguliers
    s_ = [0.0]
    for (ya, za), (yb, zb) in zip(pl, pl[1:]): s_.append(s_[-1] + math.hypot(yb - ya, zb - za))
    def pt_s(s):
        for i in range(len(pl) - 1):
            if s_[i] - 1e-9 <= s <= s_[i + 1] + 1e-9:
                t = (s - s_[i]) / max(s_[i + 1] - s_[i], 1e-9)
                return (pl[i][0] + t * (pl[i + 1][0] - pl[i][0]), pl[i][1] + t * (pl[i + 1][1] - pl[i][1]))
        return pl[-1]
    S = s_[-1]
    # le fond des joints et la dalle au-dessus
    for (ya, za), (yb, zb) in zip(pl, pl[1:]):
        L.face(M['plafond_joint'], [(XG, ya, za + 0.003), (XD, ya, za + 0.003), (XD, yb, zb + 0.003), (XG, yb, zb + 0.003)], (0, 0, -1))
        L.prisme(M['coque'], [(XG - 0.4, ya, za + 0.006), (XG - 0.4, yb, zb + 0.006), (XG - 0.4, yb, zb + 0.35), (XG - 0.4, ya, za + 0.35)],
                 (XD - XG + 0.8, 0, 0))
    if var == 'B':                                                     # B : un plafond à lames d'aluminium, dans la longueur
        Wl, Hl, jl = 0.10, S, 0.012
    else:
        Wl, Hl, jl = 1.20, 0.60, 0.010
    nx = int(round((XD - XG) / Wl)); Wl = (XD - XG) / nx
    for i in range(nx):
        a, b = XG + i * Wl + jl / 2, XG + (i + 1) * Wl - jl / 2
        r = 0.0
        while r < S - 1e-6:
            c, d = r + (jl / 2 if r > 0 else 0), min(S, r + Hl) - (jl / 2 if r + Hl < S else 0)
            cuts = sorted({c, d} | {x for x in s_ if c < x < d})
            t = murs._teinte(rng, 0.03)
            for sa, sb in zip(cuts, cuts[1:]):
                (ya, za), (yb, zb) = pt_s(sa), pt_s(sb)
                L.face(M['plafond'], [(a, ya, za), (b, ya, za), (b, yb, zb), (a, yb, zb)], (0, 0, -1), t)
            r += Hl
    # les lumières
    if var in ('A', 'D'):                                              # des réglettes en travers (A : tous les 1,40 m ; D : 2,40 m)
        y, pas, force = reglettes
        while y < pl[-1][0] - 0.5:
            _reglette(L, M, pl, y, travers=True, force=force); y += pas
    else:                                                              # B : deux lignes de réglettes dans la longueur
        for x in (XC - 1.30, XC + 1.30):
            s = 0.35
            while s + 1.2 < S - 0.3:
                _reglette(L, M, pl, None, travers=False, s=(s, s + 1.2), pt_s=pt_s, x=x); s += 1.45

def _reglette(L, M, pl, y, travers=True, s=None, pt_s=None, x=XC, force=1.0):
    """Une réglette sous le plafond : le boîtier, puis le diffuseur (la lumière), 1 cm sous lui."""
    if travers:
        z = interp(pl, y); z2 = interp(pl, y + 0.05); d = Vector((0, 0.05, z2 - z)).normalized(); nrm = Vector((0, -d.z, d.y))
        if nrm.z > 0: nrm = -nrm                                       # vers le bas
        c = Vector((XC, y, z)); ex = Vector((1, 0, 0)); ey = d; lg, lp = 3.70, 0.16
    else:
        (ya, za), (yb, zb) = pt_s(s[0]), pt_s(s[1])
        a, b = Vector((x, ya, za)), Vector((x, yb, zb)); ey = (b - a).normalized(); c = (a + b) / 2
        nrm = Vector((0, -ey.z, ey.y))
        if nrm.z > 0: nrm = -nrm
        ex = Vector((1, 0, 0)); lg, lp = 0.14, (b - a).length
    def rect(cc, l1, l2):
        return [cc + ex * (sx * l1 / 2) + ey * (sy * l2 / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    L.prisme(M['boitier'], rect(c + nrm * 0.001, lg, lp), nrm * 0.05)
    L.prisme(M['lampe'], rect(c + nrm * 0.051, lg - 0.06, lp - (0.06 if travers else 0.04)), nrm * 0.012)
    p = c + nrm * 0.063
    if travers: a_, b_ = p - ex * (lg / 2 - 0.05), p + ex * (lg / 2 - 0.05)
    else: a_, b_ = p - ey * (lp / 2 - 0.05), p + ey * (lp / 2 - 0.05)
    LAMPES.append((list(a_), list(b_), list(nrm), force if travers else 0.55, (1.0, 0.97, 0.90)))

def _plafond_marches(L, M, plateaux, rng):
    prec = 3.0                                                         # (le plafond de l'entrée, avant le premier ressaut)
    for a, b, z in plateaux:
        L.face(M['plafond_joint'], [(XG, a, z + 0.003), (XD, a, z + 0.003), (XD, b, z + 0.003), (XG, b, z + 0.003)], (0, 0, -1))
        L.boite(M['coque'], XG - 0.4, XD + 0.4, a, b, z + 0.006, z + 0.35)
        dallage_plafond(L, M, a, b, z, rng)
        if prec is not None and prec > z + 1e-4:                      # le ressaut : face à qui descend, sa ligne de lumière en bas
            L.face(M['ressaut'], [(XG, a, z), (XD, a, z), (XD, a, prec), (XG, a, prec)], (0, -1, 0))
            L.boite(M['boitier'], XG + 0.25, XD - 0.25, a - 0.05, a, z - 0.005, z + 0.07)
            L.boite(M['lampe'], XG + 0.28, XD - 0.28, a - 0.062, a - 0.05, z + 0.004, z + 0.06)
            L.boite(M['lampe'], XG + 0.28, XD - 0.28, a - 0.045, a - 0.008, z - 0.017, z - 0.005)        # (dessous)
            n = Vector((0, -0.6, -0.8)).normalized()
            LAMPES.append(([XG + 0.3, a - 0.07, z + 0.03], [XD - 0.3, a - 0.07, z + 0.03], list(n), 1.0, (1.0, 0.97, 0.9)))
        prec = z

def dallage_plafond(L, M, a, b, z, rng, pas=0.60, j=0.010):
    nx = int(round((XD - XG) / pas)); w = (XD - XG) / nx
    for i in range(nx):
        x0, x1 = XG + i * w + j / 2, XG + (i + 1) * w - j / 2
        q = math.floor((a - Y0) / pas)
        while Y0 + q * pas < b - 1e-6:
            c, d = max(a, Y0 + q * pas + j / 2), min(b, Y0 + (q + 1) * pas - j / 2)
            if d - c > 0.004: L.face(M['plafond'], [(x0, c, z), (x1, c, z), (x1, d, z), (x0, d, z)], (0, 0, -1), murs._teinte(rng, 0.03))
            q += 1

def _mains_courantes(L, M, P, nez, cf, Y_FIN, ouv):
    r = 0.019
    for cote, x in (('G', XG + 0.065), ('D', XD - 0.065)):
        xm = XG if cote == 'G' else XD
        ys, ye = Y0 + 0.45, (Y_FIN - 0.45 if cote == 'G' or not ouv else ouv[0] - 0.25)
        for hh in (0.85, 0.65):
            pts = [(xm, ys, interp(nez, ys) + hh)] + [(x, ys + 0.06, interp(nez, ys) + hh)]
            pts += [(x, y, z + hh) for y, z in nez if ys + 0.06 < y < ye - 0.06]
            pts += [(x, ye - 0.06, interp(nez, ye) + hh), (xm, ye, interp(nez, ye) + hh)]
            L.tube(M['inox'], pts, r)
            y = ys + 0.5
            while y < ye - 0.3:                                        # les consoles, tous les mètres
                z = interp(nez, y) + hh
                L.tube(M['console'], [(xm, y, z - 0.07), (x, y, z - 0.07), (x, y, z - r)], 0.007, 8)
                y += 1.0
    if not cf['centre']: return
    vol = [sg for sg in P.seg if sg[0] == 'volee']
    ys, ye = vol[0][1] - 0.30, vol[-1][2] + 0.62
    for hh in (0.85, 0.65):
        pts = [(XC, ys, interp(nez, ys) + hh - 0.12), (XC, ys, interp(nez, ys) + hh)] + \
              [(XC, y, z + hh) for y, z in nez if ys < y < ye] + [(XC, ye, interp(nez, ye) + hh), (XC, ye, interp(nez, ye) + hh - 0.12)]
        L.tube(M['inox'], pts, 0.021)
    y = ys
    while y <= ye + 1e-6:                                              # les poteaux, sur les girons
        zs = P.sol(y + 0.001); zt = interp(nez, y) + 0.85
        L.tube(M['inox'], [(XC, y, zs), (XC, y, zt)], 0.022, 10, haut=(1, 0, 0))
        L.prisme(M['console'], [(XC - 0.05, y - 0.05, zs), (XC + 0.05, y - 0.05, zs), (XC + 0.05, y + 0.05, zs), (XC - 0.05, y + 0.05, zs)],
                 (0, 0, 0.008))
        y += 1.6 if (ye - y) > 2.0 else (ye - y if ye - y > 0.2 else 99)

def _couloir(L, M, ouv, rng):
    """Le couloir des quais, à droite en bas : 4 m, sa lumière, le cadre en inox de l'ouverture."""
    ya, yb, z0, z1 = ouv; x0, x1 = XD, XD + 4.0
    dallage(L, M['dalle'], M['dalle_joint'], x0, x1, ya, yb, z0, z0, 0.30, 0.004, rng, ox=XD)
    L.boite(M['coque'], x0, x1 + 0.4, ya - 0.4, yb + 0.4, z0 - 0.6, z0 - 0.004)
    for P_, a, b in ((Plan('R', ya), x0, x1), (Plan('F', yb), x0, x1)):
        paroi(L, P_, a, b, [(a, z0), (b, z0)], [(a, z1), (b, z1)], M['panneau'], M['joint'], 0.9, 0.6, 0.012, XD, -10.0, rng)
    L.boite(M['coque'], x0 + 0.006, x1 + 0.4, ya - 0.4, ya - 0.006, z0 - 0.6, z1 + 0.4)       # (derrière le plan du mur de droite)
    L.boite(M['coque'], x0 + 0.006, x1 + 0.4, yb + 0.006, yb + 0.4, z0 - 0.6, z1 + 0.4)
    paroi(L, Plan('D', x1), ya, yb, [(ya, z0), (yb, z0)], [(ya, z1), (yb, z1)], M['panneau'], M['joint'], 0.9, 0.6, 0.012, ya, -10.0, rng)
    L.boite(M['coque'], x1 + 0.006, x1 + 0.4, ya - 0.4, yb + 0.4, z0 - 0.6, z1 + 0.4)
    L.face(M['plafond'], [(x0, ya, z1), (x1, ya, z1), (x1, yb, z1), (x0, yb, z1)], (0, 0, -1))
    L.boite(M['coque'], x0 + 0.006, x1 + 0.4, ya - 0.4, yb + 0.4, z1 + 0.003, z1 + 0.4)
    L.boite(M['boitier'], x0 + 0.4, x1 - 0.4, (ya + yb) / 2 - 0.08, (ya + yb) / 2 + 0.08, z1 - 0.05, z1)
    L.boite(M['lampe'], x0 + 0.43, x1 - 0.43, (ya + yb) / 2 - 0.05, (ya + yb) / 2 + 0.05, z1 - 0.062, z1 - 0.05)
    LAMPES.append(([x0 + 0.5, (ya + yb) / 2, z1 - 0.07], [x1 - 0.5, (ya + yb) / 2, z1 - 0.07], [0, 0, -1], 1.0, (1.0, 0.97, 0.9)))
    for a, b, c, d in ((ya - 0.05, ya, z0, z1), (yb, yb + 0.05, z0, z1), (ya - 0.05, yb + 0.05, z1, z1 + 0.05)):   # le cadre
        L.boite(M['inox'], XD - 0.012, XD - 0.001, a, b, c, d)                                 # (posé devant le mur)

def _panneaux(var, coll, P, nez, pl, Y_FIN, Z_BAS, cf, quais=True):
    """Les caissons lumineux (panneaux.py, les faces de ville/textures/descente/A)."""
    ancien = panneaux.TEXTURES; panneaux.TEXTURES = TEXTURES
    m = panneaux.mats('A')
    # le panneau des quais, sur le mur du fond, du côté du couloir de droite (sa flèche y mène)
    z1 = min(interp(pl, Y_FIN - 0.01) - 0.20, Z_BAS + 3.10); z0 = z1 - 0.62      # (sous un plafond haut : à hauteur d'yeux)
    if quais: panneaux.caisson('A', 'quais', XD - 2.75, XD - 0.35, Y_FIN - 0.09, z0, z1, coll, m, ep=0.085, c=0.03, eclat=1.0)
    # « Exit 4 » pour qui remonte : suspendu au-dessus de la dernière marche, sur la moitié gauche, tourné vers le bas (+y)
    vol = [sg for sg in P.seg if sg[0] == 'volee'] or [None]
    y_s = (vol[-1][2] + 0.35) if vol[-1] else Y_FIN - 2.0
    xs = XG + 1.30                                                     # (le milieu du panneau)
    pivot = bpy.data.objects.new(f'descente_{var}_remonter', None); coll.objects.link(pivot)
    pivot.location = (0, y_s, 0); pivot.rotation_euler = (0, 0, math.pi)
    panneaux.RACINE[0] = pivot
    zp = interp(pl, y_s); zb = min(zp - 0.72, P.sol(y_s) + 2.40)
    panneaux.caisson('A', 'remonter', -(xs + 1.0), -(xs - 1.0), 0, zb, zb + 0.42, coll, m, ep=0.09, c=0.03, eclat=1.0)
    panneaux.tiges('remonter', (-(xs + 0.7), -(xs - 0.7)), 0.05, zb + 0.45, interp(pl, y_s) + 0.01, m, coll)
    # les trois affiches lumineuses, sur le mur de gauche (un caisson de 7 cm)
    places = dict(A=(19.0, 20.1, 22.9), B=(21.0, 22.2, 23.4), C=(18.6, 21.15, 26.05), D=(18.4, 19.6, 20.8))[var]
    for k, yc in enumerate(places):
        pv = bpy.data.objects.new(f'descente_{var}_affiche_{k + 1}', None); coll.objects.link(pv)
        pv.location = (XG + 0.012, 0, 0); pv.rotation_euler = (0, 0, math.pi / 2)
        panneaux.RACINE[0] = pv
        z0 = max(interp(nez, yc - 0.4), interp(nez, yc + 0.4)) + 0.95                # (au-dessus des mains courantes)
        panneaux.caisson('A', f'affiche_{k + 1}', yc - 0.364, yc + 0.364, -0.072, z0, z0 + 1.03, coll, m, ep=0.06, c=0.025, eclat=0.6)
    panneaux.RACINE[0] = None; panneaux.TEXTURES = ancien
