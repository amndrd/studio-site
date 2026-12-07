# La ville, le kit : les portiques d'accès au métro (les « tourniquets »), en trois variantes.
#   A  Japon : des caissons longs, une tête en résine colorée, un lecteur de carte sur le pan incliné ; les portillons sont
#      rangés dans les flancs (au Japon, le passage est ouvert par défaut ; il ne se ferme qu'en cas de refus).
#   B  Ailes rouges (Taipei, Hong Kong) : des caissons en inox, un lecteur jaune, des ailes triangulaires rouges fermées.
#   C  Vantaux de verre (Hong Kong récent, Singapour) : des caissons fins bleu nuit, des vantaux de verre plus hauts qu'eux.
#   M  Le mélange demandé (07/12) : la forme de A ou de B, les couleurs de C (bleu nuit, inox, liseré orange) et ses vantaux de verre.
#      M1 la tête de A sur un corps laqué (RETENU le 07/12, le défaut de la scène) ; M2 le bloc de B, laqué ;
#      M3 la tête de A laquée sur un corps en inox. Les autres variantes restent dans le kit.
# Une rangée = des unités de deux caissons accolés (comme dans la référence 02). Le passager entre vers +y.
# Chaque caisson sert l'allée de son côté extérieur : le lecteur d'entrée est à droite du passager qui entre
# (caisson de droite de l'allée, à l'avant), celui de sortie à droite du passager qui sort (caisson de gauche, à l'arrière).
# Mesures : caisson de 1,0 m de haut, 1,25 à 1,55 m de long, allées de 0,55 à 1,0 m (0,9 m pour un fauteuil).
# usage : import portiques ; portiques.rangee('A', centres=(...), y0=..., z0=..., mur_g=..., mur_d=..., coll=...)
import bpy, bmesh, math
from functools import partial
from mathutils import Vector, Matrix

M = {}
def materiau(nom, couleur, rough=0.5, metal=0.0, emit=0.0, transmission=0.0, coat=0.0, brosse=False, ior=1.45):
    if nom in M: return M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*couleur, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['IOR'].default_value = ior
    if emit:
        b.inputs['Emission Color'].default_value = (*couleur, 1); b.inputs['Emission Strength'].default_value = emit
    if transmission:
        b.inputs['Transmission Weight'].default_value = transmission
        try: m.use_raytrace_refraction = True; m.thickness_mode = 'SLAB'   # EEVEE : la vraie réfraction d'une plaque mince
        except AttributeError: pass
    if coat: b.inputs['Coat Weight'].default_value = coat
    if brosse:                                   # l'inox brossé : des stries le long du caisson (y), par la rugosité
        tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
        mp.inputs['Scale'].default_value = (600, 2.5, 600)
        nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0; nz.inputs['Detail'].default_value = 6
        cr = nt.nodes.new('ShaderNodeMapRange')
        cr.inputs['From Min'].default_value = 0.35; cr.inputs['From Max'].default_value = 0.65
        cr.inputs['To Min'].default_value = rough * 0.8; cr.inputs['To Max'].default_value = rough * 1.25
        nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
        nt.links.new(nz.outputs['Fac'], cr.inputs['Value']); nt.links.new(cr.outputs['Result'], b.inputs['Roughness'])
        try: b.inputs['Anisotropic'].default_value = 0.5
        except KeyError: pass
    M[nom] = m; return m

def mats():
    return dict(
        inox=materiau('pq_inox', (0.80, 0.80, 0.81), rough=0.26, metal=1.0, brosse=True),
        noir=materiau('pq_socle', (0.035, 0.036, 0.04), rough=0.55),
        joint=materiau('pq_joint', (0.02, 0.02, 0.022), rough=0.7),
        ecran=materiau('pq_ecran', (0.004, 0.005, 0.007), rough=0.06),
        vert=materiau('pq_fleche_verte', (0.12, 1.0, 0.38), emit=3.0),
        rouge=materiau('pq_sens_interdit', (1.0, 0.08, 0.06), emit=3.5),
        blanc=materiau('pq_blanc_lumineux', (1.0, 1.0, 1.0), emit=2.5),
        bleu=materiau('pq_lecteur_bleu', (0.12, 0.45, 1.0), emit=2.2),
        lampe=materiau('pq_lampe', (0.85, 1.0, 0.9), emit=3.0),
        gris=materiau('pq_gris', (0.16, 0.17, 0.18), rough=0.45),
        jaune=materiau('pq_jaune', (0.95, 0.66, 0.03), rough=0.38),
        caoutchouc=materiau('pq_caoutchouc', (0.10, 0.11, 0.12), rough=0.75),
        # A : la tête en résine, d'un bleu-gris (celui des lignes anciennes de Tokyo), et ses portillons gris translucides
        resine=materiau('pq_resine', (0.075, 0.2, 0.25), rough=0.3, coat=0.4),
        portillon=materiau('pq_portillon', (0.32, 0.36, 0.40), rough=0.4, transmission=0.35),
        # B : les ailes en polycarbonate rouge translucide
        aile=materiau('pq_aile_rouge', (0.78, 0.035, 0.03), rough=0.3, transmission=0.55, ior=1.58),
        # C : le caisson laqué bleu nuit, le verre, la bande sablée, le liseré lumineux de la ligne
        laque=materiau('pq_laque', (0.025, 0.04, 0.075), rough=0.3, coat=0.6),
        verre=materiau('pq_verre', (0.90, 0.96, 0.97), rough=0.02, transmission=1.0, ior=1.5),
        sable=materiau('pq_verre_sable', (0.92, 0.95, 0.96), rough=0.45, transmission=0.7, ior=1.5),
        liseré=materiau('pq_liseré', (0.95, 0.42, 0.08), emit=7.0),
    )

# ── la géométrie ──
RACINE = [None]
def _objet(nom, bm, mat, coll, biseau=0.0, seg=3, lisse=True):
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nom, me); coll.objects.link(o)
    if isinstance(mat, (list, tuple)):
        for m in mat: me.materials.append(m)
    else: me.materials.append(mat)
    if RACINE[0]: o.parent = RACINE[0]
    if biseau:
        for p in me.polygons: p.use_smooth = True
        b = o.modifiers.new('biseau', 'BEVEL'); b.width = biseau; b.segments = seg
        b.limit_method = 'ANGLE'; b.angle_limit = math.radians(35); b.harden_normals = True
    return o

def _p3(axe, u, v, w):
    return {'x': (w, u, v), 'y': (u, w, v), 'z': (u, v, w)}[axe]

def prisme(nom, pts, axe, a0, a1, mat, coll, biseau=0.0, seg=3):
    """Un profil 2D (dans le plan perpendiculaire à l'axe) extrudé de a0 à a1 le long de l'axe.
    axe 'x' : pts = (y, z) ; axe 'y' : pts = (x, z) ; axe 'z' : pts = (x, y)."""
    bm = bmesh.new()
    v0 = [bm.verts.new(_p3(axe, u, v, a0)) for u, v in pts]
    v1 = [bm.verts.new(_p3(axe, u, v, a1)) for u, v in pts]
    n = len(pts)
    bm.faces.new(v0); bm.faces.new(v1[::-1])
    for i in range(n): bm.faces.new((v0[i], v0[(i + 1) % n], v1[(i + 1) % n], v1[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _objet(nom, bm, mat, coll, biseau, seg)

def rect_arrondi(u0, u1, v0, v1, r, n=6):
    r = min(r, (u1 - u0) / 2 - 1e-4, (v1 - v0) / 2 - 1e-4); pts = []
    for cu, cv, a0 in ((u1 - r, v0 + r, -90), (u1 - r, v1 - r, 0), (u0 + r, v1 - r, 90), (u0 + r, v0 + r, 180)):
        for k in range(n + 1):
            a = math.radians(a0 + 90 * k / n); pts.append((cu + r * math.cos(a), cv + r * math.sin(a)))
    return pts

def boite(nom, x0, x1, y0, y1, z0, z1, mat, coll, biseau=0.0):
    return prisme(nom, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 'z', z0, z1, mat, coll, biseau, 2)

def plaque(nom, pts, origine, u, v, ep, mat, coll, biseau=0.0):
    """Une forme plate : les points 2D (a, b) donnent origine + a·u + b·v ; épaisseur ep, centrée, le long de u×v."""
    o_, u, v = Vector(origine), Vector(u).normalized(), Vector(v).normalized(); n = u.cross(v).normalized()
    bm = bmesh.new()
    v0 = [bm.verts.new(o_ + a * u + b * v - n * ep / 2) for a, b in pts]
    v1 = [bm.verts.new(o_ + a * u + b * v + n * ep / 2) for a, b in pts]
    k = len(pts)
    bm.faces.new(v0); bm.faces.new(v1[::-1])
    for i in range(k): bm.faces.new((v0[i], v0[(i + 1) % k], v1[(i + 1) % k], v1[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _objet(nom, bm, mat, coll, biseau, 2)

def disque_sur(nom, centre, normale, r, ep, mat, coll, n=40):
    nrm = Vector(normale).normalized(); u = nrm.orthogonal().normalized(); v = nrm.cross(u)
    pts = [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]
    return plaque(nom, pts, Vector(centre) + nrm * ep / 2, u, v, ep, mat, coll)

def cylindre(nom, centre, axe, r, long, mat, coll, n=24):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r, depth=long)
    rot = Vector((0, 0, 1)).rotation_difference(Vector(axe).normalized()).to_matrix().to_4x4()
    bmesh.ops.transform(bm, matrix=Matrix.Translation(Vector(centre)) @ rot, verts=bm.verts)
    o = _objet(nom, bm, mat, coll)
    for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o

# ── les symboles des écrans ──
def fleche(h):          # une flèche vers le haut, de hauteur h, centrée sur (0, 0)
    w, t = h * 0.62, h * 0.24
    return [(-t / 2, -h / 2), (t / 2, -h / 2), (t / 2, h * 0.08), (w / 2, h * 0.08), (0, h / 2), (-w / 2, h * 0.08), (-t / 2, h * 0.08)]
def cercle(r, n=32): return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]

def ecran(nom, cx, y, zc, larg, haut, symbole, m, coll, normale=(0, -1, 0), incl=0.0):
    """Un écran sombre sur une face avant (normale −y, éventuellement penchée de incl rad vers l'arrière) et son symbole lumineux."""
    nrm = Vector(normale); u = Vector((1, 0, 0)); v = Vector((0, math.sin(incl), math.cos(incl)))
    c = Vector((cx, y, zc))
    plaque(f'{nom}_ecran', rect_arrondi(-larg / 2, larg / 2, -haut / 2, haut / 2, 0.012, 3), c + nrm * 0.003, u, v, 0.006, m['ecran'], coll)
    s = haut * 0.62; c2 = c + nrm * 0.0068
    if symbole == 'fleche':
        plaque(f'{nom}_fleche', fleche(s), c2, u, v, 0.001, m['vert'], coll)
    elif symbole == 'interdit':
        plaque(f'{nom}_interdit', cercle(s / 2), c2, u, v, 0.001, m['rouge'], coll)
        plaque(f'{nom}_interdit_barre', rect_arrondi(-s * 0.34, s * 0.34, -s * 0.08, s * 0.08, 0.004, 2), c2 + nrm * 0.0008, u, v, 0.001, m['blanc'], coll)
    elif symbole == 'ic':                                     # un pictogramme de carte : un rectangle bleu à coin coupé
        plaque(f'{nom}_carte', [(-s * 0.45, -s * 0.3), (s * 0.45, -s * 0.3), (s * 0.45, s * 0.18), (s * 0.33, s * 0.3), (-s * 0.45, s * 0.3)],
               c2, u, v, 0.001, m['bleu'], coll)

def lecteur(nom, cx, cy, cz, pente, larg, prof, couleur, anneau, m, coll):
    """Le lecteur de carte, posé sur un pan incliné de « pente » rad (montant vers +y) : un socle, et sa cible."""
    nrm = Vector((0, -math.sin(pente), math.cos(pente))); v = Vector((0, math.cos(pente), math.sin(pente))); u = Vector((1, 0, 0))
    c = Vector((cx, cy, cz))
    plaque(f'{nom}_socle', rect_arrondi(-larg / 2, larg / 2, -prof / 2, prof / 2, 0.018, 4), c + nrm * 0.009, u, v, 0.018, couleur, coll, 0.004)
    disque_sur(f'{nom}_cible', c + nrm * 0.018, nrm, min(larg, prof) * 0.34, 0.0015, anneau, coll)
    disque_sur(f'{nom}_coeur', c + nrm * 0.0196, nrm, min(larg, prof) * 0.24, 0.0012, m['ecran'], coll)

def capteurs(nom, x, cote, ys, zs, m, coll):
    for i, y in enumerate(ys):
        for j, z in enumerate(zs):
            xa, xb = sorted((x - cote * 0.0015, x + cote * 0.003))
            boite(f'{nom}_{i}{j}', xa, xb, y - 0.018, y + 0.018, z - 0.011, z + 0.011, m['ecran'], coll)

def vantail(nom, xs, cote, yv, ext, ferme, m, coll, fente=(0.12, 1.0)):
    """Le vantail de verre (celui de C) : le verre sort d'une fente du flanc, tenu par une pince en inox ; l'axe reste dans le caisson.
    Il monte à 1,30 m, plus haut que le caisson, avec une bande sablée pour qu'on le voie. Ouvert, il est rentré : seule la fente se voit."""
    boite(f'{nom}_vantail_fente', min(xs, xs + cote * 0.004), max(xs, xs + cote * 0.004), yv - 0.03, yv + 0.03, fente[0], fente[1], m['joint'], coll)
    if not ferme: return
    lg = ext - 0.006
    plaque(f'{nom}_vantail_pince', rect_arrondi(-0.01, 0.05, 0.16, 1.3, 0.008, 2), (xs, yv, 0), (cote, 0, 0), (0, 0, 1), 0.026, m['inox'], coll, 0.003)
    pts = [(0.0, 0.16), (lg, 0.16), (lg, 1.18)] + [(lg - 0.12 + 0.12 * math.cos(math.pi / 2 * k / 6), 1.18 + 0.12 * math.sin(math.pi / 2 * k / 6)) for k in range(7)][1:] + [(0.0, 1.3)]
    plaque(f'{nom}_vantail', pts, (xs, yv, 0), (cote, 0, 0), (0, 0, 1), 0.012, m['verre'], coll, 0.003)
    plaque(f'{nom}_vantail_bande', [(0.04, 0.86), (lg - 0.01, 0.86), (lg - 0.01, 0.94), (0.04, 0.94)], (xs, yv, 0), (cote, 0, 0), (0, 0, 1), 0.0135, m['sable'], coll)

# ── les caissons ──
def caisson_A(nom, x0, x1, cote, lect_av, lect_ar, symb_av, ext, ferme, m, coll):
    L = 1.45
    prisme(f'{nom}_socle', rect_arrondi(x0 + 0.015, x1 - 0.015, 0.02, L - 0.02, 0.03), 'z', 0, 0.07, m['noir'], coll)
    prisme(f'{nom}_corps', rect_arrondi(x0, x1, 0, L, 0.035), 'z', 0.07, 0.636, m['inox'], coll, 0.004)
    prisme(f'{nom}_joint', rect_arrondi(x0 + 0.004, x1 - 0.004, 0.004, L - 0.004, 0.03), 'z', 0.636, 0.648, m['joint'], coll)
    # la tête : un profil (y, z) extrudé sur la largeur ; pan incliné à l'avant, arrondi à l'arrière
    tete = [(-0.006, 0.648), (-0.006, 0.855), (0.02, 0.868), (0.235, 0.968), (0.27, 0.975), (L - 0.12, 0.975), (L - 0.05, 0.965),
            (L - 0.012, 0.94), (L + 0.006, 0.9), (L + 0.006, 0.648)]
    prisme(f'{nom}_tete', tete, 'x', x0 - 0.004, x1 + 0.004, m['resine'], coll, 0.012)
    xc = (x0 + x1) / 2
    # la grille d'aération du socle avant, et le numéro du caisson (une petite plaque)
    boite(f'{nom}_grille', xc - 0.08, xc + 0.08, -0.004, 0.0, 0.11, 0.21, m['noir'], coll)
    for k in range(5):
        boite(f'{nom}_grille_{k}', xc - 0.075, xc + 0.075, -0.008, -0.004, 0.118 + k * 0.02, 0.126 + k * 0.02, m['inox'], coll)
    # l'écran de l'avant, sur la face verticale de la tête
    ecran(f'{nom}_av', xc, -0.006, 0.752, 0.17, 0.13, symb_av, m, coll)
    ecran(f'{nom}_ar', xc, L + 0.006, 0.79, 0.14, 0.09, 'ic', m, coll, normale=(0, 1, 0))
    # le lecteur et la fente à billets sur le pan incliné (côté allée pour le lecteur)
    pente = math.atan2(0.968 - 0.868, 0.235 - 0.02)
    if cote:
        xl = xc + cote * 0.068; xf = xc - cote * 0.07
        if lect_av:
            lecteur(f'{nom}_lecteur', xl, 0.125, 0.918, pente, 0.12, 0.15, m['gris'], m['bleu'], m, coll)
            plaque(f'{nom}_fente_cadre', rect_arrondi(-0.055, 0.055, -0.022, 0.022, 0.008, 3), Vector((xf, 0.125, 0.918)) + Vector((0, -math.sin(pente), math.cos(pente))) * 0.003,
                   (1, 0, 0), (0, math.cos(pente), math.sin(pente)), 0.006, m['jaune'], coll)
            plaque(f'{nom}_fente', rect_arrondi(-0.042, 0.042, -0.005, 0.005, 0.003, 2), Vector((xf, 0.125, 0.918)) + Vector((0, -math.sin(pente), math.cos(pente))) * 0.0062,
                   (1, 0, 0), (0, math.cos(pente), math.sin(pente)), 0.001, m['ecran'], coll)
        if lect_ar:
            lecteur(f'{nom}_lecteur_sortie', xl, L - 0.26, 0.975, -0.22, 0.12, 0.15, m['gris'], m['bleu'], m, coll)
            plaque(f'{nom}_fente_sortie', rect_arrondi(-0.042, 0.042, -0.005, 0.005, 0.003, 2), (xf, L - 0.3, 0.9758), (1, 0, 0), (0, 1, 0), 0.001, m['ecran'], coll)
        # la lampe d'état sur le dessus, et les capteurs de passage sur le flanc de l'allée
        cylindre(f'{nom}_lampe_pied', (xc, 0.36, 0.985), (0, 0, 1), 0.018, 0.02, m['gris'], coll)
        cylindre(f'{nom}_lampe', (xc, 0.36, 1.002), (0, 0, 1), 0.014, 0.014, m['lampe'], coll)
        xs = x1 if cote > 0 else x0
        capteurs(f'{nom}_capteur', xs, cote, (0.2, 0.42, 1.08, 1.3), (0.5, 0.8), m, coll)
        # le portillon : une fente sur le flanc, et le battant (rentré, ou sorti en travers de l'allée)
        boite(f'{nom}_portillon_fente', xs - 0.002 if cote > 0 else xs - 0.003, xs + 0.003 if cote > 0 else xs + 0.002, 0.62, 0.92, 0.42, 0.8, m['joint'], coll)
        sortie = (ext - 0.004) if ferme else 0.035               # fermé : jusqu'au milieu de l'allée ; rentré : 3,5 cm dépassent
        cx = sortie - 0.17; a0 = min(-0.04, cx)
        pts = [(a0, 0.44)] + [(cx + 0.17 * math.sin(math.pi * k / 12), 0.61 - 0.17 * math.cos(math.pi * k / 12)) for k in range(13)] + [(a0, 0.78)]
        plaque(f'{nom}_portillon', pts, (xs, 0.77, 0), (cote, 0, 0), (0, 0, 1), 0.022, m['portillon'], coll, 0.005)
    else:                                       # le caisson de bout de rangée : pas d'allée, un écran « sens interdit »
        cylindre(f'{nom}_lampe_pied', (xc, 0.36, 0.985), (0, 0, 1), 0.018, 0.02, m['gris'], coll)
    return L

def caisson_B(nom, x0, x1, cote, lect_av, lect_ar, symb_av, ext, ferme, m, coll):
    L = 1.25
    prisme(f'{nom}_socle', rect_arrondi(x0 + 0.012, x1 - 0.012, 0.015, L - 0.015, 0.03), 'z', 0, 0.035, m['noir'], coll)
    corps = [(0, 0.035), (0, 0.8), (0.17, 0.995), (L - 0.06, 0.995), (L, 0.94), (L, 0.035)]
    prisme(f'{nom}_corps', corps, 'x', x0, x1, m['inox'], coll, 0.014)
    xc = (x0 + x1) / 2
    boite(f'{nom}_dessus', x0 + 0.025, x1 - 0.025, 0.24, L - 0.08, 0.995, 1.001, m['caoutchouc'], coll)
    ecran(f'{nom}_av', xc, 0.0, 0.66, 0.15, 0.15, symb_av, m, coll)
    # sous l'écran, la plaque des consignes (jaune, un pictogramme sombre)
    plaque(f'{nom}_consignes', rect_arrondi(-0.06, 0.06, -0.09, 0.09, 0.01, 3), (xc, -0.003, 0.38), (1, 0, 0), (0, 0, 1), 0.003, m['jaune'], coll)
    plaque(f'{nom}_consignes_picto', cercle(0.035, 24), (xc, -0.0052, 0.41), (1, 0, 0), (0, 0, 1), 0.0008, m['ecran'], coll)
    plaque(f'{nom}_consignes_trait', rect_arrondi(-0.04, 0.04, -0.006, 0.006, 0.002, 2), (xc, -0.0052, 0.33), (1, 0, 0), (0, 0, 1), 0.0008, m['ecran'], coll)
    pente = math.atan2(0.995 - 0.8, 0.17)
    nrm = Vector((0, -math.sin(pente), math.cos(pente))); vv = (0, math.cos(pente), math.sin(pente))
    if cote:
        xl = xc + cote * 0.06
        if lect_av:
            lecteur(f'{nom}_lecteur', xl, 0.085, 0.8975, pente, 0.13, 0.14, m['jaune'], m['blanc'], m, coll)
            plaque(f'{nom}_fente', rect_arrondi(-0.04, 0.04, -0.005, 0.005, 0.003, 2), Vector((xc - cote * 0.075, 0.085, 0.8975)) + nrm * 0.001,
                   (1, 0, 0), vv, 0.002, m['ecran'], coll)
        if lect_ar:
            lecteur(f'{nom}_lecteur_sortie', xl, L - 0.2, 0.995, -0.18, 0.13, 0.14, m['jaune'], m['blanc'], m, coll)
        xs = x1 if cote > 0 else x0
        # l'aile : un triangle vertical, charnière sur le flanc ; fermée, elle va jusqu'au milieu de l'allée
        boite(f'{nom}_aile_logement', min(xs, xs + cote * 0.004), max(xs, xs + cote * 0.004), 0.5, 0.72, 0.5, 0.99, m['joint'], coll)
        lg = (ext - 0.006) if ferme else 0.05
        pts = [(0, 0.98)] + [(lg - 0.03 + 0.03 * math.sin(math.pi / 2 * k / 4), 0.95 + 0.03 * math.cos(math.pi / 2 * k / 4)) for k in range(5)] + \
              [(min(0.08, lg * 0.3), 0.52), (0, 0.52)]
        plaque(f'{nom}_aile', pts, (xs, 0.61, 0), (cote, 0, 0), (0, 0, 1), 0.016, m['aile'], coll, 0.004)
        cylindre(f'{nom}_aile_axe', (xs + cote * 0.01, 0.61, 0.75), (0, 0, 1), 0.012, 0.48, m['inox'], coll)
        capteurs(f'{nom}_capteur', xs, cote, (0.25, 0.95), (0.45, 0.7), m, coll)
    return L

def caisson_C(nom, x0, x1, cote, lect_av, lect_ar, symb_av, ext, ferme, m, coll):
    L = 1.55
    prisme(f'{nom}_socle', rect_arrondi(x0 + 0.01, x1 - 0.01, 0.06, L - 0.015, 0.02), 'z', 0, 0.03, m['inox'], coll)
    corps = [(0.06, 0.03), (0.0, 0.34), (0.16, 1.02), (L - 0.04, 1.02), (L, 0.98), (L, 0.03)]
    prisme(f'{nom}_corps', corps, 'x', x0, x1, m['laque'], coll, 0.01)
    boite(f'{nom}_chapeau', x0 + 0.004, x1 - 0.004, 0.2, L - 0.05, 1.02, 1.03, m['inox'], coll, 0.003)
    xc = (x0 + x1) / 2
    incl = math.atan2(0.16, 1.02 - 0.34)                        # la face avant penche vers l'arrière
    ecran(f'{nom}_av', xc, 0.08, 0.68, 0.13, 0.2, symb_av, m, coll, normale=(0, -math.cos(incl), math.sin(incl)), incl=incl)
    if cote:
        xs = x1 if cote > 0 else x0
        if lect_av:
            plaque(f'{nom}_lecteur', rect_arrondi(-0.07, 0.07, -0.07, 0.07, 0.015, 4), (xc, 0.3, 1.036), (1, 0, 0), (0, 1, 0), 0.012, m['ecran'], coll, 0.003)
            disque_sur(f'{nom}_lecteur_cible', (xc, 0.3, 1.0425), (0, 0, 1), 0.045, 0.0012, m['bleu'], coll)
        if lect_ar:
            plaque(f'{nom}_lecteur_sortie', rect_arrondi(-0.07, 0.07, -0.07, 0.07, 0.015, 4), (xc, L - 0.25, 1.036), (1, 0, 0), (0, 1, 0), 0.012, m['ecran'], coll, 0.003)
            disque_sur(f'{nom}_lecteur_sortie_cible', (xc, L - 0.25, 1.0425), (0, 0, 1), 0.045, 0.0012, m['bleu'], coll)
        # le liseré lumineux, couleur de la ligne, le long du haut du flanc de l'allée
        boite(f'{nom}_liseré', min(xs, xs + cote * 0.003), max(xs, xs + cote * 0.003), 0.3, L - 0.1, 0.97, 0.985, m['liseré'], coll)
        vantail(nom, xs, cote, 0.85, ext, ferme, m, coll)
        capteurs(f'{nom}_capteur', xs, cote, (0.35, 1.3), (0.5, 0.78), m, coll)
    return L

def caisson_M(nom, x0, x1, cote, lect_av, lect_ar, symb_av, ext, ferme, m, coll, forme='A', corps='laque'):
    """Le mélange : la forme de A (une tête sur un corps, séparés par une bande) ou le bloc de B, aux couleurs de C
    (bleu nuit, inox, liseré orange), avec ses vantaux de verre. Le lecteur est celui de C (sombre, une cible bleue), posé sur le pan."""
    xc = (x0 + x1) / 2; inox = m['inox']; mc = m[corps]
    bande = inox if corps == 'laque' else m['joint']
    if forme == 'A':
        L, yv, haut, yl, zl = 1.45, 0.78, 0.975, 0.125, 0.918
        prisme(f'{nom}_socle', rect_arrondi(x0 + 0.015, x1 - 0.015, 0.02, L - 0.02, 0.03), 'z', 0, 0.07, inox, coll, 0.003)
        prisme(f'{nom}_corps', rect_arrondi(x0, x1, 0, L, 0.035), 'z', 0.07, 0.632, mc, coll, 0.004)
        if corps == 'laque':     # entre le corps et la tête, une bande d'inox à peine en saillie
            prisme(f'{nom}_bande', rect_arrondi(x0 - 0.002, x1 + 0.002, -0.002, L + 0.002, 0.037), 'z', 0.632, 0.648, bande, coll, 0.0015)
        else:                    # le corps en inox : un joint noir en retrait, comme A
            prisme(f'{nom}_joint', rect_arrondi(x0 + 0.004, x1 - 0.004, 0.004, L - 0.004, 0.03), 'z', 0.632, 0.648, bande, coll)
        tete = [(-0.006, 0.648), (-0.006, 0.855), (0.02, 0.868), (0.235, 0.968), (0.27, haut), (L - 0.12, haut), (L - 0.05, 0.965),
                (L - 0.012, 0.94), (L + 0.006, 0.9), (L + 0.006, 0.648)]
        prisme(f'{nom}_tete', tete, 'x', x0, x1, m['laque'], coll, 0.012)
        pente = math.atan2(0.968 - 0.868, 0.235 - 0.02)
        ecran(f'{nom}_av', xc, -0.006, 0.752, 0.17, 0.13, symb_av, m, coll)
        ecran(f'{nom}_ar', xc, L + 0.006, 0.79, 0.14, 0.09, 'ic', m, coll, normale=(0, 1, 0))
        # la grille d'aération de A, en bas de la face avant
        boite(f'{nom}_grille', xc - 0.08, xc + 0.08, -0.004, 0.0, 0.11, 0.21, m['noir'], coll)
        for k in range(5):
            boite(f'{nom}_grille_{k}', xc - 0.075, xc + 0.075, -0.008, -0.004, 0.118 + k * 0.02, 0.126 + k * 0.02, inox, coll)
        y_cons, z_cons, y_chap = 0.0, 0.4, (0.29, L - 0.13)
        ys_capt, zs_capt = (0.22, 0.45, 1.1, 1.3), (0.5, 0.8)
    else:
        L, yv, haut, yl, zl = 1.35, 0.72, 0.995, 0.085, 0.8975
        prisme(f'{nom}_socle', rect_arrondi(x0 + 0.012, x1 - 0.012, 0.015, L - 0.015, 0.03), 'z', 0, 0.04, inox, coll, 0.003)
        prisme(f'{nom}_corps', [(0, 0.04), (0, 0.8), (0.17, haut), (L - 0.06, haut), (L, 0.94), (L, 0.04)], 'x', x0, x1, mc, coll, 0.014)
        # le joint de A devient une bande d'inox qui fait le tour du bloc
        prisme(f'{nom}_bande', rect_arrondi(x0 - 0.002, x1 + 0.002, -0.002, L + 0.002, 0.016), 'z', 0.585, 0.6, bande, coll, 0.0015)
        pente = math.atan2(haut - 0.8, 0.17)
        ecran(f'{nom}_av', xc, 0.0, 0.69, 0.15, 0.13, symb_av, m, coll)
        ecran(f'{nom}_ar', xc, L, 0.8, 0.14, 0.09, 'ic', m, coll, normale=(0, 1, 0))
        y_cons, z_cons, y_chap = 0.0, 0.38, (0.2, L - 0.08)
        ys_capt, zs_capt = (0.25, 0.45, 1.0, 1.2), (0.45, 0.72)
    # la plaque des consignes de B, en inox, avec son pictogramme sombre
    plaque(f'{nom}_consignes', rect_arrondi(-0.06, 0.06, -0.08, 0.08, 0.01, 3), (xc, y_cons - 0.0015, z_cons), (1, 0, 0), (0, 0, 1), 0.003, inox, coll)
    q = 0.05                     # le pictogramme : une carte à coin coupé (« passez la carte ») et un trait
    plaque(f'{nom}_consignes_picto', [(-q * 0.6, -q * 0.38), (q * 0.6, -q * 0.38), (q * 0.6, q * 0.22), (q * 0.44, q * 0.38), (-q * 0.6, q * 0.38)],
           (xc, y_cons - 0.0034, z_cons + 0.025), (1, 0, 0), (0, 0, 1), 0.0008, m['ecran'], coll)
    plaque(f'{nom}_consignes_trait', rect_arrondi(-0.04, 0.04, -0.006, 0.006, 0.002, 2), (xc, y_cons - 0.0034, z_cons - 0.045), (1, 0, 0), (0, 0, 1), 0.0008, m['ecran'], coll)
    # le chapeau d'inox de C sur le dessus
    boite(f'{nom}_chapeau', x0 + 0.004, x1 - 0.004, y_chap[0], y_chap[1], haut, haut + 0.008, inox, coll, 0.002)
    dessus = haut + 0.008
    if not cote: return L
    xs = x1 if cote > 0 else x0
    xl = xc + cote * 0.06; xf = xc - cote * 0.07
    nrm = Vector((0, -math.sin(pente), math.cos(pente))); vv = (0, math.cos(pente), math.sin(pente))
    if lect_av:
        lecteur(f'{nom}_lecteur', xl, yl, zl, pente, 0.12, 0.14, m['ecran'], m['bleu'], m, coll)
        plaque(f'{nom}_fente_cadre', rect_arrondi(-0.05, 0.05, -0.022, 0.022, 0.008, 3), Vector((xf, yl, zl)) + nrm * 0.003, (1, 0, 0), vv, 0.006, inox, coll)
        plaque(f'{nom}_fente', rect_arrondi(-0.038, 0.038, -0.005, 0.005, 0.003, 2), Vector((xf, yl, zl)) + nrm * 0.0062, (1, 0, 0), vv, 0.001, m['ecran'], coll)
    if lect_ar:
        lecteur(f'{nom}_lecteur_sortie', xl, L - 0.26, dessus, -0.2, 0.12, 0.14, m['ecran'], m['bleu'], m, coll)
    if forme == 'A':             # la lampe d'état de A
        cylindre(f'{nom}_lampe_pied', (xc, 0.36, dessus + 0.01), (0, 0, 1), 0.018, 0.02, m['gris'], coll)
        cylindre(f'{nom}_lampe', (xc, 0.36, dessus + 0.027), (0, 0, 1), 0.014, 0.014, m['lampe'], coll)
    # le liseré de C, couleur de la ligne, en haut du flanc de l'allée ; il s'arrête de part et d'autre du vantail
    za, zb = haut - 0.04, haut - 0.025
    for k, (ya, yb) in enumerate(((0.3, yv - 0.045), (yv + 0.045, L - 0.15))):
        boite(f'{nom}_liseré_{k}', min(xs, xs + cote * 0.003), max(xs, xs + cote * 0.003), ya, yb, za, zb, m['liseré'], coll)
    vantail(nom, xs, cote, yv, ext, ferme, m, coll, fente=(0.12, haut - 0.03))
    capteurs(f'{nom}_capteur', xs, cote, ys_capt, zs_capt, m, coll)
    return L

CAISSONS = {'A': (caisson_A, 0.30, 0.04), 'B': (caisson_B, 0.28, 0.04), 'C': (caisson_C, 0.24, 0.04),
            'M1': (partial(caisson_M, forme='A'), 0.28, 0.04), 'M2': (partial(caisson_M, forme='B'), 0.28, 0.04),
            'M3': (partial(caisson_M, forme='A', corps='inox'), 0.28, 0.04)}

def rangee(variante, centres, y0, z0, coll, mur_g=None, mur_d=None, ferme=True, sortie_seule=(), nom='portiques'):
    """Une rangée d'unités de deux caissons. centres : les x des unités. mur_g, mur_d : les murs (None : pas d'allée au-delà).
    ferme : portillons, ailes et vantaux fermés (au repos) ; pour A, False les laisse rentrés (le Japon, au repos).
    sortie_seule : les numéros d'allée (0 = à gauche de la première unité) dont l'entrée est interdite (écran rouge)."""
    m = mats(); f, w, g = CAISSONS[variante]
    racine = bpy.data.objects.new(nom, None); coll.objects.link(racine); racine.location = (0, y0, z0); RACINE[0] = racine
    cais = []
    for i, xc in enumerate(centres):
        cais.append([f'{nom}_{i}_g', xc - g / 2 - w, xc - g / 2, -1, i])       # caisson de gauche : son allée est à gauche
        cais.append([f'{nom}_{i}_d', xc + g / 2, xc + g / 2 + w, +1, i + 1])   # caisson de droite : allée à droite
    for k, (n_, x0, x1, cote, allee) in enumerate(cais):
        if cote < 0:
            voisin = cais[k - 1][2] if k > 0 else mur_g
            a = (x0 - voisin) if voisin is not None else 0
        else:
            voisin = cais[k + 1][1] if k + 1 < len(cais) else mur_d
            a = (voisin - x1) if voisin is not None else 0
        seul = (k == 0 and cote < 0) or (k == len(cais) - 1 and cote > 0)   # l'allée longe un mur : un seul battant
        if a < 0.45:
            f(n_, x0, x1, 0, False, False, 'interdit', 0, False, m, coll); continue
        ext = (a - 0.01) if seul else a / 2
        lect_av, lect_ar = cote < 0, cote > 0 and not seul
        symb = ('interdit' if allee in sortie_seule else 'fleche') if lect_av else 'ic'
        f(n_, x0, x1, cote, lect_av, lect_ar, symb, ext, ferme, m, coll)
    RACINE[0] = None
    return racine
