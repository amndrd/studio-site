# Les murs de l'entrée du métro : la peau des façades et des murs de l'entrée, avec ses joints modelés.
#
# Ce qu'elle couvre :
#   - l'immeuble de gauche : sa façade, de x = −16 à l'angle (x = −2,92), et le mur gauche de l'entrée, jusqu'au bas de l'escalier ;
#   - le bloc du métro au-dessus de l'auvent, et le haut du pilier ;
#   - l'immeuble de droite, de x = 4,52 à 18 ;
#   - le mur droit de l'entrée, derrière le retour du pilier.
# La peau a 3 cm d'épaisseur, derrière le plan des façades (y = 12) et des murs de l'entrée. recule() pousse les volumes d'autant :
# tout ce qui est posé sur le mur reste où il est.
#
# Relevés sur la référence (le plan de la façade à 51,1 px/m) :
#   - le mur de gauche est en panneaux verticaux lisses d'environ 79 cm ; des joints à x = −4,955 et −4,165 ;
#   - un joint horizontal à 3,41 m, sous la bande des enseignes ;
#   - un soubassement jusqu'à 0,65 m.
#
# Les variantes :
#   A  comme la référence :
#      - des panneaux de ciment gris clair, verticaux, de 79 cm, à joints de mastic de 14 mm, sur un soubassement de mortier ;
#      - le bloc du métro en panneaux de béton cellulaire (ALC) beiges, posés à l'horizontale ;
#      - l'immeuble de droite : un enduit blanc au rez-de-chaussée, de l'ALC crème au-dessus de la poutre.
#   B  le carrelage :
#      - les carreaux des façades japonaises, 227 × 60 mm (les « nichōgake »), posés à joints décalés ;
#      - sable à gauche et sur le bloc du métro, gris-blanc à droite ;
#      - un soubassement de granit noir poli.
#   C  le béton brut :
#      - le béton banché : les traces des banches de 90 × 180 cm, les cônes des tiges de coffrage (six par banche) ;
#      - les joints de reprise à chaque étage ;
#      - l'immeuble de droite en tôle à côtes peinte au-dessus de la poutre.
# Retenu le 09/12 : A, comme la référence (le défaut de la scène) ; B et C restent dans le kit.
#
# Les joints sont peu profonds : leur fond est à la profondeur du chanfrein des pièces. Sans flanc droit, le dessin animé ne les
# trace pas d'un trait d'encre (de biais, ce trait sortait en pointillés) : ils se lisent par leur couleur, que le rendu lisse.
# TROUS : des ouvertures où la peau est coupée (un plan encastré dans le mur).
#
# usage : import murs ; murs.recule() ; murs.murs('A', coll)
import bpy, bmesh, math, random
from mathutils import Vector

Y, EP, Z0 = 12.0, 0.03, 0.15                  # le plan des façades, l'épaisseur de la peau, le trottoir
XG, XD = -2.92, 3.29                         # le mur gauche et le mur droit de l'entrée
YR_D = 12.25                                 # le bout du retour du pilier dans l'entrée
Y_MARCHES, MARCHE_P, MARCHE_H = 16.0, 0.30, 0.17
PENTE = 0.17 / 0.30
Z_PLAFOND = 3.0                              # le plafond de l'entrée
ETAGES = (3.41, 6.61, 9.81, 13.01)            # les joints d'étage (le premier relevé sur la référence)
Z_SOCLE = 0.645                              # le haut du soubassement (relevé)
Z_POUTRE = 3.15                              # le haut de la poutre du rideau de fer de droite

# ── les plans : u le long du mur, z la hauteur, d la profondeur derrière la face (0 = la face) ──
class Plan:
    def __init__(s, sorte, k):
        s.sorte, s.k = sorte, k
        s.n = {'F': Vector((0, -1, 0)), 'G': Vector((1, 0, 0)), 'D': Vector((-1, 0, 0))}[sorte]       # vers l'extérieur
        s.uv = Vector((1, 0, 0)) if sorte == 'F' else Vector((0, 1, 0))
    def pt(s, u, z, d):
        if s.sorte == 'F': return Vector((u, s.k + d, z))
        if s.sorte == 'G': return Vector((s.k - d, u, z))
        return Vector((s.k + d, u, z))

FACE, MUR_G, MUR_D = Plan('F', Y), Plan('G', XG), Plan('D', XD)

TROUS = []      # des ouvertures dans la peau : (plan, u0, u1, z0, z1) ; les pièces sont coupées autour (le plan du quartier encastré)
FIN_ENTREE = [22.0]   # où s'arrête la peau des murs de l'entrée le long de l'escalier ; la descente (descente.py) prend la suite à y = 16

class Peau:
    """Les pièces, rangées par matériau (un objet par matériau), avec une teinte par pièce (l'attribut « teinte »).
    GROUPES : des matériaux qui partagent un même objet (les carreaux et leur mortier) : le dessin animé ne trace alors que les plis,
    qui s'effacent avec la distance, et pas le bord de chaque objet (de loin, des milliers de carreaux faisaient du moiré)."""
    GROUPES = {'mu_B_mortier': 'mu_B_carreau', 'mu_B_mortier_d': 'mu_B_carreau_d'}
    def __init__(s): s.bm, s.mat, s.idx = {}, {}, 0
    def _b(s, m):
        cle = s.GROUPES.get(m.name, m.name)
        if cle not in s.bm:
            bm = bmesh.new(); bm.loops.layers.float_color.new('teinte'); s.bm[cle] = bm; s.mat[cle] = []
        if m not in s.mat[cle]: s.mat[cle].append(m)
        s.idx = s.mat[cle].index(m)
        return s.bm[cle]
    def _face(s, bm, vs, attendu, t, fs):
        f = bm.faces.new(vs); f.normal_update(); f.material_index = s.idx
        if f.normal.dot(attendu) < 0: f.normal_flip()
        lay = bm.loops.layers.float_color['teinte']
        for l in f.loops: l[lay] = (t[0], t[1], t[2], 1.0)
        fs.append(f)
    def bloc(s, m, P, u0, u1, z0, z1, d0, d1, ch=0.0, t=(1, 1, 1), dos=False):
        """Un bloc sur le plan P : de u0 à u1, de z0 à z1, de la profondeur d0 (le devant) à d1 ; le devant chanfreiné de ch."""
        for Pt, a, b, c, d in TROUS:                                    # coupé autour d'une ouverture
            if Pt is P and u0 < b and u1 > a and z0 < d and z1 > c:
                for r in ((u0, min(u1, a), z0, z1), (max(u0, b), u1, z0, z1),
                          (max(u0, a), min(u1, b), z0, min(z1, c)), (max(u0, a), min(u1, b), max(z0, d), z1)):
                    if r[1] - r[0] > 0.003 and r[3] - r[2] > 0.003:
                        s.bloc(m, P, *r, d0, d1, ch=ch if min(r[1] - r[0], r[3] - r[2]) > 4 * ch else 0.0, t=t, dos=dos)
                return
        bm = s._b(m); n, uv, zz = P.n, P.uv, Vector((0, 0, 1)); fs = []
        def V(u, z, d): return bm.verts.new(P.pt(u, z, d))
        B = [V(u0, z0, d1), V(u1, z0, d1), V(u1, z1, d1), V(u0, z1, d1)]
        if ch:
            Mi = [V(u0, z0, d0 + ch), V(u1, z0, d0 + ch), V(u1, z1, d0 + ch), V(u0, z1, d0 + ch)]
            Fr = [V(u0 + ch, z0 + ch, d0), V(u1 - ch, z0 + ch, d0), V(u1 - ch, z1 - ch, d0), V(u0 + ch, z1 - ch, d0)]
        else:
            Mi = Fr = [V(u0, z0, d0), V(u1, z0, d0), V(u1, z1, d0), V(u0, z1, d0)]
        cotes = (-zz, uv, zz, -uv)
        if dos: s._face(bm, B, -n, t, fs)
        for i in range(4):
            j = (i + 1) % 4
            s._face(bm, (B[i], B[j], Mi[j], Mi[i]), cotes[i], t, fs)
            if ch: s._face(bm, (Mi[i], Mi[j], Fr[j], Fr[i]), cotes[i] + n, t, fs)
        s._face(bm, Fr, n, t, fs)
    def disque(s, m, P, u, z, r, d0, d1, k=12, t=(1, 1, 1)):
        """Un disque (le cône d'une tige de coffrage) : de la profondeur d0 à d1, sans dos."""
        if any(Pt is P and a - r < u < b + r and c - r < z < d + r for Pt, a, b, c, d in TROUS): return
        bm = s._b(m); fs = []
        av = [bm.verts.new(P.pt(u + r * math.cos(2 * math.pi * i / k), z + r * math.sin(2 * math.pi * i / k), d0)) for i in range(k)]
        ar = [bm.verts.new(P.pt(u + r * math.cos(2 * math.pi * i / k), z + r * math.sin(2 * math.pi * i / k), d1)) for i in range(k)]
        for i in range(k):
            j = (i + 1) % k; a = 2 * math.pi * (i + 0.5) / k
            s._face(bm, (ar[i], ar[j], av[j], av[i]), P.uv * math.cos(a) + Vector((0, 0, math.sin(a))), t, fs)
        s._face(bm, av, P.n, t, fs)
    def prisme(s, m, P, pts, z0, z1, t=(1, 1, 1)):
        """Un prisme vertical : le contour pts en (u, d), de z0 à z1 (les côtes de la tôle)."""
        bm = s._b(m)
        bas = [bm.verts.new(P.pt(u, z0, d)) for u, d in pts]; haut = [bm.verts.new(P.pt(u, z1, d)) for u, d in pts]
        fs = [bm.faces.new(bas[::-1]), bm.faces.new(haut)]
        for i in range(len(pts)):
            j = (i + 1) % len(pts); fs.append(bm.faces.new((bas[i], bas[j], haut[j], haut[i])))
        for f in fs: f.material_index = s.idx
        bmesh.ops.recalc_face_normals(bm, faces=fs)
        lay = bm.loops.layers.float_color['teinte']
        for f in fs:
            for l in f.loops: l[lay] = (t[0], t[1], t[2], 1.0)
    def objets(s, coll, prefixe):
        out = []
        for nom, bm in s.bm.items():
            me = bpy.data.meshes.new(f'{prefixe}_{nom}'); bm.to_mesh(me); bm.free()
            for m in s.mat[nom]: me.materials.append(m)
            o = bpy.data.objects.new(f'{prefixe}_{nom}', me); coll.objects.link(o); out.append(o)
        s.bm = {}
        return out

# ── les matériaux : la couleur × la teinte de la pièce, la crasse du pied (dessinée), puis les taches, les coulures et le grain
# (des bruits : le rendu animé les adoucit) ──
M = {}
def materiau(nom, couleur, rough=0.8, pied=None, sale=None, coulures=None, grain=None, base=None):
    """pied : (hauteur, force, couleur), la crasse qui monte du trottoir ; sale : (couleur, force) ; coulures : (couleur, force),
    des traînées verticales ; grain : (échelle, force, couleur) ; base : le sol d'où monte la crasse (le trottoir par défaut)."""
    if nom in M: return M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = rough
    tc = nt.nodes.new('ShaderNodeTexCoord')
    at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'teinte'
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.0
    mx.inputs[6].default_value = (*couleur, 1); nt.links.new(at.outputs['Color'], mx.inputs[7]); src = mx.outputs[2]
    def melange(fac, c):
        nonlocal src
        mm = nt.nodes.new('ShaderNodeMix'); mm.data_type = 'RGBA'; nt.links.new(fac, mm.inputs['Factor'])
        nt.links.new(src, mm.inputs[6]); mm.inputs[7].default_value = (*c, 1); src = mm.outputs[2]
    def bruit(echelle, etire, a, b_, force, detail=4):
        mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = etire
        nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = echelle; nz.inputs['Detail'].default_value = detail
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = a; mr.inputs['From Max'].default_value = b_
        mr.inputs['To Max'].default_value = force; nt.links.new(nz.outputs['Fac'], mr.inputs['Value'])
        return mr.outputs['Result']
    if pied:
        h, f, c = pied
        sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs['Vector'])
        mr = nt.nodes.new('ShaderNodeMapRange'); z_ = Z0 if base is None else base
        mr.inputs['From Min'].default_value = z_; mr.inputs['From Max'].default_value = z_ + h
        mr.inputs['To Min'].default_value = f; mr.inputs['To Max'].default_value = 0.0; nt.links.new(sp.outputs['Z'], mr.inputs['Value'])
        melange(mr.outputs['Result'], c)
    if sale: melange(bruit(2.2, (1, 1, 1), 0.45, 0.75, sale[1], 5), sale[0])
    if coulures: melange(bruit(4.0, (1, 1, 0.07), 0.54, 0.70, coulures[1], 3), coulures[0])
    if grain: melange(bruit(grain[0], (1, 1, 1), 0.56, 0.63, grain[1], 2), grain[2])
    nt.links.new(src, b.inputs['Base Color'])
    M[nom] = m; return m

def granit(nom):
    """Le granit noir poli du soubassement (celui du pilier)."""
    import pilier
    return pilier.granit(nom)

def mats(var):
    joint = materiau(f'mu_{var}_joint', (0.085, 0.085, 0.09), 0.6)
    if var == 'A':
        return dict(joint=joint,
            panneau=materiau('mu_A_panneau', (0.47, 0.46, 0.44), 0.75, pied=(1.1, 0.35, (0.27, 0.26, 0.25)),
                             sale=((0.36, 0.35, 0.33), 0.25), coulures=((0.30, 0.29, 0.28), 0.4)),
            socle=materiau('mu_A_socle', (0.33, 0.32, 0.31), 0.9, pied=(0.5, 0.45, (0.2, 0.19, 0.18)), sale=((0.24, 0.23, 0.22), 0.4),
                           grain=(60, 0.5, (0.18, 0.18, 0.18))),
            alc=materiau('mu_A_alc', (0.55, 0.50, 0.42), 0.8, sale=((0.42, 0.38, 0.32), 0.25), coulures=((0.36, 0.33, 0.28), 0.45)),
            enduit=materiau('mu_A_enduit', (0.68, 0.67, 0.64), 0.85, pied=(0.9, 0.3, (0.42, 0.41, 0.39)), sale=((0.5, 0.49, 0.46), 0.25),
                            coulures=((0.45, 0.44, 0.42), 0.35)),
            socle_d=materiau('mu_A_socle_d', (0.52, 0.51, 0.49), 0.9, pied=(0.3, 0.4, (0.3, 0.29, 0.28)), sale=((0.38, 0.37, 0.35), 0.3)),
            alc_d=materiau('mu_A_alc_d', (0.62, 0.57, 0.48), 0.8, sale=((0.48, 0.44, 0.37), 0.25), coulures=((0.4, 0.37, 0.31), 0.45)))
    if var == 'B':
        return dict(joint=joint,
            carreau=materiau('mu_B_carreau', (0.56, 0.49, 0.39), 0.35, pied=(0.8, 0.25, (0.33, 0.29, 0.24)), sale=((0.42, 0.37, 0.3), 0.2),
                             coulures=((0.36, 0.32, 0.27), 0.3)),
            mortier=materiau('mu_B_mortier', (0.40, 0.39, 0.37), 0.9, pied=(0.8, 0.3, (0.24, 0.23, 0.22))),
            carreau_d=materiau('mu_B_carreau_d', (0.66, 0.66, 0.64), 0.35, pied=(0.8, 0.25, (0.4, 0.4, 0.39)), sale=((0.5, 0.5, 0.48), 0.2),
                               coulures=((0.44, 0.44, 0.43), 0.35)),
            mortier_d=materiau('mu_B_mortier_d', (0.46, 0.46, 0.45), 0.9),
            granit=granit('mu_B_granit'))
    return dict(joint=joint,
        beton=materiau('mu_C_beton', (0.43, 0.43, 0.42), 0.85, pied=(1.0, 0.35, (0.24, 0.24, 0.23)), sale=((0.32, 0.32, 0.31), 0.35),
                       coulures=((0.24, 0.24, 0.235), 0.6), grain=(90, 0.35, (0.2, 0.2, 0.2))),
        couture=materiau('mu_C_couture', (0.25, 0.25, 0.245), 0.9),
        cone=materiau('mu_C_cone', (0.17, 0.17, 0.165), 0.9),
        tole=materiau('mu_C_tole', (0.40, 0.46, 0.42), 0.5, sale=((0.3, 0.33, 0.3), 0.25), coulures=((0.26, 0.28, 0.25), 0.5)),
        bavette=materiau('mu_C_bavette', (0.30, 0.34, 0.31), 0.45))

# ── les zones : (plan, u0, u1, z0, z1, coupe) ; coupe(ua, ub) → (z bas, z haut) le long de l'escalier ──
def _marche(y):
    """Le dessus de la marche sous y (le palier avant l'escalier)."""
    if y <= Y_MARCHES: return Z0
    return Z0 - (math.floor((y - Y_MARCHES) / MARCHE_P) + 1) * MARCHE_H

def _plafond(y):
    """Le dessous du plafond en pente au-dessus de l'escalier (le plat de l'entrée avant)."""
    return min(Z_PLAFOND, 2.98 - max(0.0, y - Y_MARCHES) * PENTE)

def coupe_escalier(ua, ub):
    return (max(-3.9, _marche(ub) - 0.03), Z_PLAFOND)

def zones():
    return dict(
        gauche=[(FACE, -16.0, XG, Z0, 14.0, None)],
        entree=[zn for zn in ((MUR_G, Y + EP, Y_MARCHES, Z0, Z_PLAFOND, None), (MUR_G, Y_MARCHES, FIN_ENTREE[0], -3.9, Z_PLAFOND, coupe_escalier),
                              (MUR_D, YR_D, Y_MARCHES, Z0, Z_PLAFOND, None), (MUR_D, Y_MARCHES, FIN_ENTREE[0], -3.9, Z_PLAFOND, coupe_escalier))
                if zn[2] > zn[1]],
        metro=[(FACE, XG, XD, Z_PLAFOND, 14.0, None), (FACE, XD, 4.52, 6.0, 14.0, None)],
        droite_bas=[(FACE, 4.52, 18.0, Z0, Z_POUTRE, None)],
        droite_haut=[(FACE, 4.52, 18.0, Z_POUTRE, 14.0, None)])

# ── les découpes ──
def rangs(z0, z1, coupures, joint):
    """Les rangs entre z0 et z1, coupés aux hauteurs données par des joints : [(za, zb), …]."""
    cs = [c for c in coupures if z0 + 0.05 < c < z1 - 0.05]; bornes = [z0] + cs + [z1]; out = []
    for i in range(len(bornes) - 1):
        out.append((bornes[i] + (joint / 2 if i else 0), bornes[i + 1] - (joint / 2 if i < len(bornes) - 2 else 0)))
    return out

def trame(origine, pas, u0, u1):
    """Les joints d'une trame régulière entre u0 et u1."""
    k0 = math.floor((u0 - origine) / pas); out = []
    for k in range(k0, k0 + int((u1 - u0) / pas) + 3):
        u = origine + k * pas
        if u0 + 0.05 < u < u1 - 0.05: out.append(u)
    return out

def cellules(u0, u1, joints_u, rangs_z, joint, coupe=None):
    cols = [u0] + list(joints_u) + [u1]
    for i in range(len(cols) - 1):
        a = cols[i] + (joint / 2 if i else 0); b = cols[i + 1] - (joint / 2 if i < len(cols) - 2 else 0)
        lo, hi = coupe(a, b) if coupe else (-99, 99)
        for za, zb in rangs_z:
            za2, zb2 = max(za, lo), min(zb, hi)
            if b - a > 0.02 and zb2 - za2 > 0.02: yield a, b, za2, zb2

def _teinte(rng, k):
    v = 1 + rng.uniform(-k, k); h = rng.uniform(-k, k) * 0.3
    return (v * (1 + h), v, v * (1 - h))

# ── les systèmes ──
def panneaux(G, Mt, m, zone, joints_u, coupures, rng, k=0.04, joint=0.014, socle=None):
    """Des panneaux à joints de mastic ; socle : (matériau, z haut) un soubassement en retrait. Le fond des joints est à la
    profondeur du chanfrein (4 mm) : sans flanc droit, le dessin animé ne les trace pas d'un trait d'encre (qui, de biais, sortait
    en pointillés) ; ils se lisent par leur couleur."""
    P, u0, u1, z0, z1, coupe = zone
    zb = zj = z0
    if socle and coupe is None:
        G.bloc(socle[0], P, u0, u1, z0, socle[1] - 0.005, 0.008, EP - 0.002, ch=0.002, t=_teinte(rng, 0.02))
        zb, zj = socle[1] + 0.005, socle[1] - 0.005
    G.bloc(Mt['joint'], P, u0, u1, zj, z1, 0.004, EP)
    for a, b, za, zbb in cellules(u0, u1, joints_u, rangs(zb, z1, coupures, joint), joint, coupe):
        G.bloc(m, P, a, b, za, zbb, 0.0, EP - 0.005, ch=0.004, t=_teinte(rng, k))

def alc(G, Mt, m, zone, rng, zo, uo, h=0.60, longueur=2.5, k=0.035, joint=0.014):
    """Des panneaux de béton cellulaire posés à l'horizontale : des rangs de 60 cm depuis zo, des joints verticaux décalés d'un
    rang à l'autre depuis uo (deux zones voisines gardent la même trame). Le fond des joints à la profondeur du chanfrein."""
    P, u0, u1, z0, z1, coupe = zone
    G.bloc(Mt['joint'], P, u0, u1, z0, z1, 0.003, EP)
    r = math.floor((z0 - zo) / h + 1e-6)
    while zo + r * h < z1 - 0.02:
        za = max(z0, zo + r * h + joint / 2); zb = min(z1, zo + (r + 1) * h - joint / 2)
        if zo + r * h <= z0 + 1e-6: za = z0
        if zo + (r + 1) * h >= z1 - 1e-6: zb = z1
        js = trame(uo + (longueur / 2 if r % 2 else 0), longueur, u0, u1)
        for a, b, _, _ in cellules(u0, u1, js, [(za, zb)], joint):
            G.bloc(m, P, a, b, za, zb, 0.0, EP - 0.005, ch=0.003, t=_teinte(rng, k))
        r += 1

def enduit(G, m, zone, coupures, rng, joints_u=(), joint=0.012):
    """Un enduit lisse, des joints de fractionnement aux hauteurs et aux abscisses données."""
    P, u0, u1, z0, z1, coupe = zone
    for a, b, za, zb in cellules(u0, u1, joints_u, rangs(z0, z1, coupures, joint), joint):
        G.bloc(m, P, a, b, za, zb, 0.0, EP - 0.005, ch=0.002, t=_teinte(rng, 0.015))

def carreaux(G, m, m_mortier, zone, rng, L=0.227, H=0.060, J=0.008, tons=None, z_origine=Z_SOCLE):
    """Les carreaux à joints décalés, alignés sur une trame commune (les rangs passent d'un mur à l'autre) ; le mortier en retrait."""
    P, u0, u1, z0, z1, coupe = zone
    G.bloc(m_mortier, P, u0, u1, z0, z1, 0.003, EP)
    tons = tons or ((1, 1, 1),)
    pu, pz = L + J, H + J
    r0 = math.floor((z0 - z_origine) / pz)
    for r in range(r0, r0 + int((z1 - z0) / pz) + 2):
        za = z_origine + r * pz + J / 2; zb = za + H
        za2, zb2 = max(za, z0), min(zb, z1)
        if zb2 - za2 < 0.01: continue
        dec = (pu / 2) if r % 2 else 0.0
        k0 = math.floor((u0 - dec) / pu)
        for k in range(k0, k0 + int((u1 - u0) / pu) + 2):
            a = dec + k * pu + J / 2; b = a + L
            a2, b2 = max(a, u0), min(b, u1)
            if b2 - a2 < 0.01: continue
            if coupe:
                lo, hi = coupe(a2, b2)
                if zb2 < lo or za2 > hi: continue
            t = rng.choice(tons); v = _teinte(rng, 0.025)
            G.bloc(m, P, a2, b2, za2, zb2, 0.0, 0.012, ch=0.003, t=(t[0] * v[0], t[1] * v[1], t[2] * v[2]))   # chanfreiné jusqu'au mortier

RIDEAUX = ((-9.10, -6.15), (5.12, 8.95))     # les rideaux de fer (coulisses et seuils compris) : pas de granit en saillie derrière

def socle_granit(G, m, m_mortier, zone, z_haut, rng, pas=0.60):
    """Le soubassement de granit : des dalles de 60 cm, 6 mm en saillie, joints de 3 mm ; à l'angle de l'entrée, la dalle de la
    façade couvre le chant de celle du mur. Derrière les rideaux de fer, un mortier au nu du mur."""
    P, u0, u1, z0, z1, coupe = zone
    if P is FACE and abs(u1 - XG) < 1e-6: u1 = XG + 0.006
    js = trame(0.0, pas, u0, u1)
    for a, b, za, zb in cellules(u0, u1, js, [(z0, z_haut)], 0.003):
        morceaux = [(a, b)]
        if P is FACE:
            for r0, r1 in RIDEAUX:
                suite = []
                for x0, x1 in morceaux:
                    if r1 <= x0 or r0 >= x1: suite.append((x0, x1)); continue
                    if r0 > x0: suite.append((x0, r0))
                    if r1 < x1: suite.append((r1, x1))
                    G.bloc(m_mortier, P, max(x0, r0), min(x1, r1), za, zb, 0.003, EP)
                morceaux = suite
        for x0, x1 in morceaux:
            if x1 - x0 > 0.01: G.bloc(m, P, x0, x1, za, zb, -0.006, EP - 0.002, ch=0.0015, t=_teinte(rng, 0.03))

def banche(G, Mt, zone, rng, origine, base=True):
    """Le béton banché : des banches de 90 × 180 cm (coutures de 7 mm), six cônes par banche, un joint de reprise de 20 mm
    à chaque étage ; base : le soubassement coulé à part, en retrait de 6 mm, sous un joint de 20 mm."""
    P, u0, u1, z0, z1, coupe = zone
    G.bloc(Mt['joint'], P, u0, u1, z0, z1, 0.015, EP)                     # le fond des joints de reprise (20 mm, profonds)
    zb = z0
    if base and coupe is None and z0 <= Z0 + 0.01:
        G.bloc(Mt['beton'], P, u0, u1, z0, Z_SOCLE - 0.01, 0.006, EP - 0.002, ch=0.002, t=_teinte(rng, 0.04)); zb = Z_SOCLE + 0.01
    js = trame(origine, 0.90, u0, u1)
    for ea, eb in rangs(zb, z1, list(ETAGES), 0.020):
        G.bloc(Mt['couture'], P, u0, u1, ea, eb, 0.0015, 0.015)              # le fond des coutures (7 mm, à la profondeur du chanfrein)
        rz = rangs(ea, eb, [ea + 1.8 * i for i in range(1, 6)], 0.007)
        for a, b, za, zbb in cellules(u0, u1, js, rz, 0.007, coupe):
            G.bloc(Mt['beton'], P, a, b, za, zbb, 0.0, EP - 0.006, ch=0.0015, t=_teinte(rng, 0.07))
            s0 = origine + math.floor((a - origine + 0.01) / 0.9) * 0.9               # le début de la banche
            r0 = ea + math.floor((za - ea + 0.01) / 1.8) * 1.8
            for cu in (0.225, 0.675):                                     # les cônes, sur la trame de la banche
                for cz in (0.3, 0.9, 1.5):
                    uu, zc = s0 + cu, r0 + cz
                    if a + 0.06 < uu < b - 0.06 and za + 0.06 < zc < zbb - 0.06:
                        G.disque(Mt['cone'], P, uu, zc, 0.016, -0.0008, 0.004, t=_teinte(rng, 0.05))

def tole(G, Mt, zone, rng, pas=0.125, haut=0.015, feuille=2.8):
    """La tôle à côtes (le « kakunami ») : des côtes trapézoïdales tous les 12,5 cm, des feuilles de 2,80 m, une bavette à chaque
    recouvrement."""
    P, u0, u1, z0, z1, coupe = zone
    G.bloc(Mt['tole'], P, u0, u1, z0, z1, haut, EP, t=(0.92, 0.92, 0.92))
    for za, zb in rangs(z0, z1, [z0 + feuille * i for i in range(1, 6)], 0.03):
        t = _teinte(rng, 0.03)
        u = u0
        while u < u1 - 0.02:
            a, b = u + 0.02, min(u + pas - 0.02, u1)
            if b - a > 0.03:
                G.prisme(Mt['tole'], P, [(a, haut), (a + 0.015, 0.0), (b - 0.015, 0.0), (b, haut)], za, zb, t=t)
            u += pas
    for c in [z0 + feuille * i for i in range(1, 6)]:
        if z0 < c < z1: G.bloc(Mt['bavette'], P, u0, u1, c - 0.02, c + 0.02, -0.012, EP, ch=0.003)

# ── la peau, variante par variante ──
def murs(var, coll, graine=5):
    rng = random.Random(graine); Mt = mats(var); G = Peau(); Z = zones()
    if var == 'A':
        jg = trame(-4.165, 0.79, -16.0, XG)                                  # les joints relevés sur la référence
        cs = list(ETAGES)
        for zn in Z['gauche']:
            panneaux(G, Mt, Mt['panneau'], zn, jg, cs, rng, socle=(Mt['socle'], Z_SOCLE))
        for zn in Z['entree']:
            P, u0 = zn[0], zn[1]
            js = trame((Y + EP + 0.455) if P is MUR_G else (YR_D + 0.60), 0.79, u0, zn[2])
            panneaux(G, Mt, Mt['panneau'], zn, js, [Z_SOCLE, -1.76], rng, socle=(Mt['socle'], Z_SOCLE))
        for zn in Z['metro']: alc(G, Mt, Mt['alc'], zn, rng, Z_PLAFOND, XG, longueur=2.48)
        for zn in Z['droite_bas']:
            P, u0, u1, z0, z1, c = zn
            G.bloc(Mt['joint'], P, u0, u1, z0, z1, 0.012, EP)
            G.bloc(Mt['socle_d'], P, u0, u1, z0, 0.32, 0.006, EP - 0.002, ch=0.002)
            enduit(G, Mt['enduit'], (P, u0, u1, 0.33, z1, c), [], rng, joints_u=(5.25, 8.83))   # coupé aux coulisses du rideau
        for zn in Z['droite_haut']: alc(G, Mt, Mt['alc_d'], zn, rng, Z_POUTRE, 4.52, longueur=3.0)
    elif var == 'B':
        sable = ((1, 1, 1), (0.93, 0.92, 0.9), (1.05, 1.03, 1.0), (0.88, 0.85, 0.82), (1.0, 0.97, 0.93))
        blanc = ((1, 1, 1), (0.95, 0.95, 0.96), (1.03, 1.03, 1.02), (0.92, 0.93, 0.94))
        for zn in Z['gauche'] + Z['entree'] + Z['metro']:
            P, u0, u1, z0, z1, c = zn
            if c is None and z0 <= Z0 + 0.01:
                socle_granit(G, Mt['granit'], Mt['mortier'], zn, Z_SOCLE - 0.004, rng)
                zn = (P, u0, u1, Z_SOCLE, z1, c)
            carreaux(G, Mt['carreau'], Mt['mortier'], zn, rng, tons=sable)
        P, u0, u1, z0, _, c = Z['droite_bas'][0]; zn = (P, u0, u1, z0, Z['droite_haut'][0][4], c)    # toute la hauteur, d'un tenant
        socle_granit(G, Mt['granit'], Mt['mortier_d'], zn, 0.45, rng)
        carreaux(G, Mt['carreau_d'], Mt['mortier_d'], (P, u0, u1, 0.455, zn[4], c), rng, tons=blanc, z_origine=0.455)
    else:
        for zn in Z['gauche']: banche(G, Mt, zn, rng, XG)
        for zn in Z['entree']: banche(G, Mt, zn, rng, zn[1])
        for zn in Z['metro']: banche(G, Mt, zn, rng, XG)
        for zn in Z['droite_bas']: banche(G, Mt, zn, rng, 4.52)
        for zn in Z['droite_haut']: tole(G, Mt, zn, rng)
    return G.objets(coll, f'murs_{var}')

# ── les volumes reculent derrière la peau ──
RECULS = {'gauche_immeuble': (('y', Y, EP), ('x', XG, -EP)), 'droite_immeuble': (('y', Y, EP),),
          'metro_bloc_haut': (('y', Y, EP),), 'metro_bloc_haut_pilier': (('y', Y, EP),),
          'metro_cage_gauche': (('x', XG, -EP),), 'metro_cage_droite': (('x', XD, EP),), 'metro_pilier_droit': (('x', XD, EP),)}

def recule(objets=None):
    """Pousse de 3 cm, vers l'intérieur, les faces des volumes posées sur les plans de la peau."""
    for nom, regles in RECULS.items():
        o = (objets or bpy.data.objects).get(nom)
        if o is None: continue
        mw = o.matrix_world; inv = mw.inverted()
        for v in o.data.vertices:
            w = mw @ v.co
            for ax, val, dv in regles:
                i = 'xyz'.index(ax)
                if abs(w[i] - val) < 1e-4: w[i] += dv
            v.co = inv @ w
        o.data.update()
