# La ville, le kit : le mobilier du quai du métro (scène 5, élément 4 ; recherche : ville/scenes/5-quai-du-metro/recherche/4-le-mobilier).
# Dans l'ordre de la référence 16, depuis sa caméra (17 m avant le mur du fond) : deux téléphones au mur (1,9 et 2,7 m), le
# panneau « sol glissant », le distributeur de boissons (4,6 m), un panneau d'affichage vide (6,5 m), le nom de la station suspendu
# (7,5 m), un long banc (8,3 m), le tableau des départs suspendu (10 m), un second banc (12,7 m), l'horloge (13,2 m). Une poubelle
# s'ajoute (une station en service en a). Le panneau vert de sortie va avec le mur du fond (élément 5).
#   A  comme la référence, dans notre ville : deux téléphones muraux Namitel, leurs gaines qui montent à la corniche ; le
#      distributeur rouge à vitrine des sodas Hibana, son affiche rétroéclairée ; un cadre d'aluminium vide ; le panneau sombre de
#      la station ; des bancs à lattes de bois sombre sur des pieds de fonte ; le tableau à diodes vertes ; l'horloge ronde ; une
#      poubelle ronde en tôle ;
#   B  Tokyo : une tablette d'inox, ses cloisons, le téléphone vert et le téléphone gris, l'enseigne TELEPHONE ; le distributeur
#      Sorakaze (celui du kit de la rue) et sa poubelle ; un caisson lumineux vide ; le caisson blanc de la station (H 07) ; des
#      sièges coques bleus sur une poutre ; le tableau à diodes orange sous son bandeau ; l'horloge blanche ; trois poubelles de tri ;
#   C  Hong Kong : deux auvents d'inox, le téléphone Portline sous chacun ; un distributeur sombre à écran tactile ; un cadre
#      d'inox ; le panneau noir de la station ; des bancs d'inox perforé ; deux écrans des départs ; l'horloge numérique ; une
#      poubelle d'inox à volet.
# Les faces imprimées viennent de ville/textures/quai_mobilier/<variante>/ (ville/outils/quai_mobilier_faces.py). Chaque meuble est
# construit dans son repère : au mur, x le long du mur, la face vers −y, z depuis le quai ; suspendu, la face vers −y (vers la caméra).
# RETENU le 11/12 : le mobilier A, comme la référence (« je choisis A comme la référence ») ; B et C restent dans le kit.
# Le 11/12 au soir, à la demande : en A, les téléphones, le distributeur, le panneau « sol glissant » et les bancs sont remplacés
# par quatre modèles de Sketchfab, adaptés (quai_modeles.py) ; les meubles modélisés ici restent, si les modèles manquent.
# Le 12/12, le quai raccourci à 33,4 m : trois bancs de plus le long du mur, entre le pied de l'escalier et les téléphones.
# usage : import quai_mobilier ; quai_mobilier.mobilier('A', coll, g, dessous, yr)
import bpy, bmesh, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl
import armoire as ar
from armoire import G4
from pilier import arc

MOBILIERS = ('A', 'B', 'C')
TEXTURES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'quai_mobilier'))
HEURE, MINUTE = 17, 42                                              # l'heure de la rue (la fin d'après-midi)
SKETCHFAB = True                                                    # A : les modèles de Sketchfab choisis le 11/12 (quai_modeles.py)

def mt(nom, couleur, rough=0.5, metal=0.0, emit=0.0, sale=None, coulures=0.0, rouille=None):
    return cl.materiau('qm_' + nom, couleur, rough, metal, emit, sale=sale, coulures=coulures, rouille=rouille)

def imp(nom, var, face, couleur, rough=0.45, metal=0.0, sale=None, emit=0.0):
    """Une face imprimée (l'image de ville/textures/quai_mobilier/<var>/<face>.png, sur la peinture) ; emit : rétroéclairée."""
    avant, ar.TEXTURES = ar.TEXTURES, TEXTURES
    try: return ar.imprime(f'qm_{var}_{face}', var, face, couleur, rough, metal, sale=sale, emit=emit)
    finally: ar.TEXTURES = avant

def perfore(nom, couleur, pas=0.012, r=0.28):
    """L'inox perforé : une grille de trous ronds (des cellules de Voronoï régulières), sombres, sur le métal."""
    nom = 'qm_' + nom
    if nom in cl.M: return cl.M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree; b = cl._bsdf(m)
    tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 1 / pas
    vo.inputs['Randomness'].default_value = 0.0; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    st = nt.nodes.new('ShaderNodeMath'); st.operation = 'LESS_THAN'; st.inputs[1].default_value = r
    nt.links.new(vo.outputs['Distance'], st.inputs[0])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(st.outputs[0], mx.inputs['Factor'])
    mx.inputs[6].default_value = (*couleur, 1); mx.inputs[7].default_value = (0.03, 0.03, 0.03, 1)
    nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    me = nt.nodes.new('ShaderNodeMapRange'); me.inputs['To Min'].default_value = 0.85; me.inputs['To Max'].default_value = 0.0
    nt.links.new(st.outputs[0], me.inputs['Value']); nt.links.new(me.outputs['Result'], b.inputs['Metallic'])
    b.inputs['Roughness'].default_value = 0.35
    cl.M[nom] = m; return m

# ── les faces imprimées : un quadrilatère (ou un disque) porte toute l'image ──
class Faces:
    def __init__(s): s.bm = {}; s.mat = {}
    def _b(s, m):
        if m.name not in s.bm:
            b = bmesh.new(); b.loops.layers.uv.new('UVMap'); s.bm[m.name] = b; s.mat[m.name] = m
        return s.bm[m.name]
    def quad(s, m, pts, uv=((0, 0), (1, 0), (1, 1), (0, 1))):
        bm = s._b(m); lay = bm.loops.layers.uv.active
        f = bm.faces.new([bm.verts.new(p) for p in pts])
        for l, t in zip(f.loops, uv): l[lay].uv = t
    def avant(s, m, x0, x1, z0, z1, y):
        """Une face tournée vers −y, de x0 à x1 (de gauche à droite pour qui la regarde), de z0 à z1."""
        s.quad(m, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)])
    def arriere(s, m, x0, x1, z0, z1, y):
        """La même, tournée vers +y (lue depuis l'arrière : la gauche est en x1)."""
        s.quad(m, [(x1, y, z0), (x0, y, z0), (x0, y, z1), (x1, y, z1)])
    def disque(s, m, c, r, sens=-1, n=48):
        """Un disque vertical dans le plan (x, z), tourné vers sens·y ; l'image carrée lui est inscrite."""
        bm = s._b(m); lay = bm.loops.layers.uv.active; cx, cy, cz = c
        pts = [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]
        if sens > 0: pts = pts[::-1]
        f = bm.faces.new([bm.verts.new((cx + r * u, cy, cz + r * v)) for u, v in pts])
        for l, (u, v) in zip(f.loops, pts): l[lay].uv = (0.5 + 0.5 * (u if sens < 0 else -u), 0.5 + 0.5 * v)
    def objets(s, coll, prefixe, parent=None):
        out = []
        for nom, bm in s.bm.items():
            me = bpy.data.meshes.new(f'{prefixe}_{nom}'); bm.to_mesh(me); bm.free()
            o = bpy.data.objects.new(f'{prefixe}_{nom}', me); coll.objects.link(o); me.materials.append(s.mat[nom])
            if parent: o.parent = parent
            out.append(o)
        s.bm = {}
        return out

# ── un meuble : ses pièces (par matériau, biseautées), ses petites pièces, ses faces, ses tubes, dans son repère ──
class Meuble:
    def __init__(s, coll, nom, loc, rz=0.0):
        s.coll, s.nom = coll, nom
        s.racine = bpy.data.objects.new(nom, None); coll.objects.link(s.racine)
        s.racine.location = loc; s.racine.rotation_euler = (0, 0, rz)
        s.G, s.P, s.F = G4(), G4(), Faces()
    def tube(s, m, pts, r, lisse=True):
        o = cl.tube(f'{s.nom}_tube_{len(s.coll.objects)}', pts, r, m, s.coll, lisse=lisse); o.parent = s.racine
    def lampe(s, loc, rx, taille, puissance, couleur):
        """Une vraie lampe (le rendu animé lit sa lumière) : rectangulaire, tournée par rx autour de x (−90° : vers −y)."""
        d = bpy.data.lights.new(f'{s.nom}_lampe', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = taille
        d.energy = puissance; d.color = couleur
        try: d.use_shadow = False
        except Exception: pass
        o = bpy.data.objects.new(d.name, d); s.coll.objects.link(o); o.parent = s.racine
        o.location = loc; o.rotation_euler = (math.radians(rx), 0, 0)
    def fin(s):
        s.G.objets(s.coll, s.nom, parent=s.racine, biseau=0.002)
        s.P.objets(s.coll, s.nom + '_fin', parent=s.racine, biseau=0.0006)
        s.F.objets(s.coll, s.nom + '_face', parent=s.racine)
        return s.racine

def au_mur(coll, nom, g, y):
    """Le repère d'un meuble au mur de gauche (x = XG) : son x le long du quai (vers le fond), sa face vers le quai."""
    return Meuble(coll, nom, (g['XG'], y, g['Z']), math.pi / 2)

def bande(points, ep):
    """Un profil (y, z) d'épaisseur ep autour d'une ligne brisée : la coque d'un siège, une tôle pliée."""
    def n_(i):
        a = Vector(points[max(i - 1, 0)]); b = Vector(points[min(i + 1, len(points) - 1)]); d = (b - a).normalized()
        return Vector((-d.y, d.x))
    haut = [tuple(Vector(p) + n_(i) * ep / 2) for i, p in enumerate(points)]
    bas = [tuple(Vector(p) - n_(i) * ep / 2) for i, p in enumerate(points)]
    return haut + bas[::-1]

def z_de(points, y):
    for (ya, za), (yb, zb) in zip(points, points[1:]):
        if min(ya, yb) <= y <= max(ya, yb) and ya != yb: return za + (y - ya) * (zb - za) / (yb - ya)
    return points[0][1]

# ── les téléphones ──
def telephones(var, coll, g, ys):
    if var == 'A':                                                # deux téléphones muraux, leurs gaines jusqu'à la corniche
        M = dict(acier=mt('A_tel_acier', (0.16, 0.17, 0.18), 0.45, 0.6, sale=((0.10, 0.10, 0.10), 0.4)),
                 corps=mt('A_tel_corps', (0.17, 0.185, 0.19), 0.5, 0.3, sale=((0.10, 0.10, 0.10), 0.3)),
                 combine=mt('A_tel_combine', (0.05, 0.05, 0.055), 0.4), cordon=mt('A_tel_cordon', (0.55, 0.56, 0.58), 0.35, 0.8),
                 gaine=mt('A_tel_gaine', (0.32, 0.33, 0.33), 0.55, 0.4, sale=((0.2, 0.2, 0.2), 0.3)),
                 face=imp('telephone', 'A', 'telephone', (0.17, 0.185, 0.19), 0.5, 0.2))
        for k, y in enumerate(ys):
            m = au_mur(coll, f'quai_tel_A{k}', g, y); G, P, F = m.G, m.P, m.F
            G.boite(M['acier'], -0.16, 0.16, -0.012, -0.002, 0.95, 1.72)                                        # la plaque du mur
            G.prisme(M['corps'], [(-0.012, 1.00), (-0.15, 1.00), (-0.17, 1.04), (-0.17, 1.54), (-0.11, 1.60), (-0.012, 1.60)], -0.11, 0.11, axe='x')
            F.avant(M['face'], -0.11, 0.11, 1.04, 1.54, -0.1705)
            P.boite(M['acier'], -0.118, -0.11, -0.15, -0.09, 1.36, 1.44)                                         # la fourche
            G.cyl(M['combine'], (-0.142, -0.12, 1.15), (-0.142, -0.12, 1.37), 0.017, 16)                         # le combiné
            for z0, z1 in ((1.10, 1.16), (1.36, 1.42)):
                G.boite(M['combine'], -0.168, -0.118, -0.15, -0.09, z0, z1)
            m.tube(M['cordon'], [(-0.143, -0.12, 1.10), (-0.15, -0.13, 1.00), (-0.12, -0.12, 0.93), (-0.08, -0.10, 0.97), (-0.07, -0.09, 1.0)], 0.007)
            m.tube(M['gaine'], [(0.06, -0.03, 1.60), (0.06, -0.03, 2.749)], 0.016, lisse=False)                  # jusqu'à la corniche
            for z in (1.95, 2.35, 2.65):                                                                         # ses colliers
                P.boite(M['acier'], 0.038, 0.082, -0.052, -0.047, z - 0.008, z + 0.008)
                for x0 in (0.034, 0.078):
                    P.boite(M['acier'], x0, x0 + 0.008, -0.047, -0.002, z - 0.008, z + 0.008)
            m.fin()
    elif var == 'B':                                              # une tablette d'inox, ses cloisons, le téléphone vert et le gris
        M = dict(inox=mt('B_tel_inox', (0.66, 0.67, 0.68), 0.3, 0.85, sale=((0.45, 0.45, 0.45), 0.25)),
                 cloison=mt('B_tel_cloison', (0.80, 0.79, 0.75), 0.5, sale=((0.62, 0.61, 0.58), 0.3)),
                 vert=mt('B_tel_vert', (0.10, 0.42, 0.22), 0.4), gris=mt('B_tel_gris', (0.55, 0.57, 0.58), 0.45),
                 combine_vert=mt('B_tel_combine_vert', (0.09, 0.36, 0.19), 0.35), combine_gris=mt('B_tel_combine_gris', (0.48, 0.5, 0.51), 0.4),
                 cordon=mt('B_tel_cordon', (0.07, 0.07, 0.07), 0.4), caisson=mt('B_tel_caisson', (0.70, 0.71, 0.72), 0.35, 0.7),
                 enseigne=imp('tel_enseigne', 'B', 'tel_enseigne', (0.95, 0.95, 0.92), 0.4, emit=2.5))
        yc = (ys[0] + ys[1]) / 2; d = (ys[1] - ys[0]) / 2
        m = au_mur(coll, 'quai_tel_B', g, yc); G, P, F = m.G, m.P, m.F
        G.boite(M['inox'], -0.85, 0.85, -0.42, -0.002, 0.84, 0.87)                                               # la tablette
        G.boite(M['inox'], -0.85, 0.85, -0.425, -0.42, 0.80, 0.87)                                               # son nez
        for x in (-0.70, 0.70):                                                                                  # ses consoles
            G.prisme(M['inox'], [(-0.002, 0.84), (-0.34, 0.84), (-0.002, 0.50)], x - 0.004, x + 0.004, axe='x')
        G.boite(M['cloison'], -0.85, 0.85, -0.012, -0.002, 0.87, 1.55)                                           # le fond
        for x in (-0.85, 0.0, 0.85):                                                                             # les cloisons
            a, b = (x, x + 0.014) if x < 0 else ((x - 0.007, x + 0.007) if x == 0 else (x - 0.014, x))
            G.prisme(M['cloison'], [(-0.012, 0.87), (-0.40, 0.87), (-0.40, 1.20), (-0.26, 1.45), (-0.012, 1.45)], a, b, axe='x')
        G.boite(M['caisson'], -0.36, 0.36, -0.10, -0.002, 1.74, 1.92)                                            # l'enseigne
        F.avant(M['enseigne'], -0.35, 0.35, 1.75, 1.91, -0.1005)
        for x, sorte in ((-d, 'vert'), (d, 'gris')):
            face = imp(f'tel_{sorte}', 'B', f'tel_{sorte}', (0.10, 0.42, 0.22) if sorte == 'vert' else (0.55, 0.57, 0.58), 0.4)
            G.prisme(M[sorte], [(-0.06, 0.87), (-0.36, 0.87), (-0.36, 0.95), (-0.12, 1.17), (-0.06, 1.17)], x - 0.14, x + 0.14, axe='x')
            n = Vector((0.0, 0.22, -0.24)).normalized() * 0.0006                                                  # (la normale de la pente, vers −y et le haut)
            p0, p1 = Vector((0, -0.36, 0.95)), Vector((0, -0.12, 1.17))
            F.quad(face, [(x - 0.13, (p0 - n).y, (p0 - n).z), (x + 0.13, (p0 - n).y, (p0 - n).z), (x + 0.13, (p1 - n).y, (p1 - n).z),
                          (x - 0.13, (p1 - n).y, (p1 - n).z)])
            cm = M[f'combine_{sorte}']
            G.cyl(cm, (x - 0.09, -0.09, 1.19), (x + 0.09, -0.09, 1.19), 0.017, 16)                                # le combiné, couché
            for x0 in (x - 0.135, x + 0.085):
                G.boite(cm, x0, x0 + 0.05, -0.12, -0.06, 1.17, 1.215)
            m.tube(M['cordon'], [(x + 0.135, -0.09, 1.19), (x + 0.16, -0.10, 1.10), (x + 0.15, -0.12, 0.98), (x + 0.13, -0.15, 0.95)], 0.005)
        m.fin()
    else:                                                         # deux auvents d'inox, le téléphone Portline sous chacun
        M = dict(inox=mt('C_tel_inox', (0.68, 0.69, 0.70), 0.28, 0.9, sale=((0.5, 0.5, 0.5), 0.2)),
                 bleu=mt('C_tel_bleu', (0.05, 0.14, 0.33), 0.4), corps=mt('C_tel_corps', (0.55, 0.58, 0.61), 0.35, 0.6),
                 combine=mt('C_tel_combine', (0.06, 0.06, 0.065), 0.4), cordon=mt('C_tel_cordon', (0.62, 0.63, 0.65), 0.3, 0.85),
                 face=imp('telephone', 'C', 'telephone', (0.55, 0.58, 0.61), 0.35),
                 enseigne=imp('tel_enseigne', 'C', 'tel_enseigne', (0.05, 0.14, 0.33), 0.4, emit=1.5))
        for k, y in enumerate(ys):
            m = au_mur(coll, f'quai_tel_C{k}', g, y); G, P, F = m.G, m.P, m.F
            G.boite(M['inox'], -0.36, 0.36, -0.02, -0.002, 0.70, 2.05)                                           # le dos
            for a, b in ((-0.36, -0.348), (0.348, 0.36)):                                                        # les joues
                G.prisme(M['inox'], [(-0.02, 0.80), (-0.40, 0.95), (-0.45, 1.95), (-0.45, 2.05), (-0.02, 2.05)], a, b, axe='x')
            G.boite(M['inox'], -0.36, 0.36, -0.47, -0.002, 2.05, 2.09)                                           # le toit
            G.boite(M['bleu'], -0.36, 0.36, -0.47, -0.44, 2.09, 2.23)                                            # l'enseigne
            F.avant(M['enseigne'], -0.35, 0.35, 2.10, 2.22, -0.4705)
            G.boite(M['inox'], -0.30, 0.30, -0.30, -0.02, 0.92, 0.95)                                            # la tablette
            G.boite(M['corps'], -0.13, 0.13, -0.20, -0.02, 1.00, 1.56)                                           # le téléphone
            F.avant(M['face'], -0.13, 0.13, 1.00, 1.56, -0.2005)
            G.cyl(M['combine'], (0.165, -0.12, 1.16), (0.165, -0.12, 1.38), 0.017, 16)
            for z0, z1 in ((1.11, 1.17), (1.37, 1.43)):
                G.boite(M['combine'], 0.14, 0.19, -0.15, -0.09, z0, z1)
            P.boite(M['corps'], 0.13, 0.138, -0.15, -0.09, 1.38, 1.46)
            m.tube(M['cordon'], [(0.166, -0.12, 1.11), (0.17, -0.13, 1.03), (0.14, -0.12, 0.99), (0.10, -0.11, 1.0)], 0.007)
            m.fin()

# ── le panneau « sol glissant », debout sur le quai, tourné vers la caméra ──
def sol_glissant(var, coll, g, x, y):
    jaune = mt(f'{var}_sol_jaune', (0.85, 0.62, 0.03), 0.45, sale=((0.6, 0.45, 0.05), 0.2))
    face = imp('sol', var, 'sol', (0.85, 0.62, 0.03), 0.45)
    m = Meuble(coll, f'quai_sol_{var}', (x, y, g['Z'])); G, F = m.G, m.F
    for s in (-1, 1):                                             # deux panneaux en A, 12 mm, ouverts de 32 cm au pied
        G.prisme(jaune, [(s * 0.16, 0.0), (s * 0.148, 0.0), (s * 0.008, 0.64), (s * 0.02, 0.64)], -0.15, 0.15, axe='x')
    G.boite(jaune, -0.07, 0.07, -0.022, 0.022, 0.64, 0.70)                                                        # la poignée
    d = Vector((0.14, 0.64)).normalized(); n = Vector((-d.y, d.x)) * 0.0006                                       # (vers −y et le haut)
    a, b = Vector((-0.16, 0.0)) + n, Vector((-0.02, 0.64)) + n
    F.quad(face, [(-0.15, a.x, a.y), (0.15, a.x, a.y), (0.15, b.x, b.y), (-0.15, b.x, b.y)])
    m.fin()

# ── le distributeur de boissons ──
def distributeur(var, coll, g, y):
    if var == 'B':                                                # le Sorakaze du kit de la rue, sa poubelle à côté
        import distributeur as dist
        r = dist.distributeur('B', coll, x0=-0.415, x1=0.415, y_mur=0.0, z_sol=0.0)
        r.location = (g['XG'], y, g['Z']); r.rotation_euler = (0, 0, math.pi / 2)
        d = bpy.data.lights.new('quai_distrib_B_lampe', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = 0.7, 0.7
        d.energy = 10.0; d.color = (0.92, 0.97, 1.0)
        o = bpy.data.objects.new(d.name, d); coll.objects.link(o); o.parent = r; o.location = (0, -0.64, 1.33); o.rotation_euler = (math.radians(-90), 0, 0)
        return
    m = au_mur(coll, f'quai_distrib_{var}', g, y); G, P, F = m.G, m.P, m.F
    noir = mt('distrib_noir', (0.03, 0.03, 0.03), 0.6); verre = ar.verre('qm_distrib_verre')
    fume = mt('distrib_fume', (0.08, 0.08, 0.09), 0.15)
    if var == 'A':                                                # la vitrine rouge des sodas Hibana
        rouge = mt('A_distrib_rouge', (0.55, 0.05, 0.035), 0.4, sale=((0.35, 0.04, 0.03), 0.3))
        inox = mt('A_distrib_inox', (0.62, 0.63, 0.64), 0.3, 0.85)
        affiche = imp('affiche', 'A', 'affiche', (0.55, 0.05, 0.035), 0.4, emit=3.0)
        boutons = imp('boutons', 'A', 'boutons', (0.55, 0.05, 0.035), 0.4, emit=0.6)
        entete = imp('entete', 'A', 'entete', (0.95, 0.93, 0.88), 0.4, emit=2.0)
        x0, x1, yf = -0.475, 0.475, -0.80
        G.boite(noir, x0 + 0.03, x1 - 0.03, yf + 0.05, -0.04, 0.0, 0.06)                                            # le socle
        G.boite(rouge, x0, x1, -0.72, -0.002, 0.06, 1.83)                                                            # la caisse
        # la porte vitrée : son cadre autour de l'affiche, la vitre devant, l'affiche 4 cm derrière
        for a, b, c, d_ in ((x0, 0.17, 1.70, 1.83), (x0, 0.17, 0.06, 0.12), (x0, -0.40, 0.12, 0.32), (0.05, 0.17, 0.12, 0.32),
                            (x0, 0.17, 0.28, 0.32), (x0, -0.42, 0.32, 1.70), (0.12, 0.17, 0.32, 1.70)):
            G.boite(rouge, a, b, yf, -0.72, c, d_)
        G.boite(verre, -0.42, 0.12, -0.787, -0.783, 0.32, 1.70)
        F.avant(affiche, -0.42, 0.12, 0.32, 1.70, -0.7605)
        G.boite(noir, -0.42, 0.12, -0.76, -0.72, 0.32, 1.70)                                                         # (le fond de la vitrine)
        G.boite(noir, -0.40, 0.05, -0.74, -0.72, 0.12, 0.28)                                                         # la trappe : son fond
        G.prisme(fume, [(-0.778, 0.275), (-0.772, 0.275), (-0.752, 0.14), (-0.758, 0.14)], -0.395, 0.045, axe='x')    # son volet
        F.avant(entete, x0 + 0.01, x1 - 0.01, 1.71, 1.82, yf - 0.0005)
        # la colonne des boutons ; la fente à pièces, le retour de monnaie, la serrure
        G.boite(rouge, 0.17, x1, yf, -0.72, 0.06, 1.70)
        F.avant(boutons, 0.19, 0.45, 0.95, 1.65, yf - 0.0005)
        P.boite(inox, 0.30, 0.38, yf - 0.012, yf, 0.80, 0.90); P.boite(noir, 0.338, 0.342, yf - 0.0125, yf - 0.012, 0.82, 0.88)
        P.boite(inox, 0.26, 0.42, yf - 0.03, yf, 0.42, 0.52); P.boite(noir, 0.27, 0.41, yf - 0.031, yf - 0.03, 0.43, 0.48)
        G.tour(inox, (0.40, yf, 1.80 - 1.05), (0, -1, 0), [(0.02, 0), (0.02, 0.012), (0.0, 0.012)], n=20)
        m.lampe((-0.15, -0.95, 1.0), -90, (0.6, 1.2), 12.0, (1.0, 0.55, 0.45))                                       # la lueur de la vitrine
    else:                                                         # C : sombre, un écran tactile
        corps = mt('C_distrib_corps', (0.09, 0.095, 0.10), 0.35, 0.5, sale=((0.06, 0.06, 0.06), 0.2))
        ecran = imp('ecran', 'C', 'ecran', (0.02, 0.03, 0.05), 0.2, emit=2.5)
        led = mt('C_distrib_led', (0.35, 0.8, 1.0), 0.3, emit=6.0)
        x0, x1, yf = -0.45, 0.45, -0.75
        G.boite(noir, x0 + 0.03, x1 - 0.03, yf + 0.05, -0.04, 0.0, 0.05)
        G.boite(corps, x0, x1, -0.70, -0.002, 0.05, 1.83)
        for a, b, c, d_ in ((x0, x1, 0.40, 1.83), (x0, x1, 0.05, 0.15), (x0, -0.30, 0.15, 0.40), (0.30, x1, 0.15, 0.40)):
            G.boite(corps, a, b, yf, -0.70, c, d_)
        G.boite(noir, -0.30, 0.30, -0.72, -0.70, 0.15, 0.40)                                                         # la trappe
        G.prisme(fume, [(-0.745, 0.395), (-0.739, 0.395), (-0.719, 0.17), (-0.725, 0.17)], -0.295, 0.295, axe='x')
        G.boite(noir, -0.31, 0.31, yf - 0.015, yf, 0.77, 1.79)                                                       # l'écran dans son cadre
        F.avant(ecran, -0.28, 0.28, 0.80, 1.76, yf - 0.0155)
        G.boite(noir, -0.10, 0.10, yf - 0.02, yf, 0.60, 0.72)                                                        # le lecteur de cartes
        P.boite(led, x0, x1, yf - 0.004, yf, 1.805, 1.815)                                                           # le filet lumineux
        m.lampe((0.0, -0.92, 1.25), -90, (0.6, 1.0), 9.0, (0.75, 0.88, 1.0))
    m.fin()

# ── la poubelle ──
def poubelles(var, coll, g, y_a, y_bc):
    if var == 'A':                                                # ronde, en tôle, son sac dans la gorge
        tole = mt('A_poub_tole', (0.30, 0.31, 0.30), 0.5, 0.5, sale=((0.18, 0.18, 0.17), 0.4))
        sac = mt('A_poub_sac', (0.02, 0.02, 0.02), 0.6)
        m = au_mur(coll, 'quai_poub_A', g, y_a); G = m.G
        G.tour(tole, (0, -0.25, 0), (0, 0, 1), [(0.0, 0.0), (0.20, 0.0), (0.20, 0.78), (0.19, 0.78), (0.19, 0.70), (0.0, 0.70)], n=40)
        G.tour(sac, (0, -0.25, 0), (0, 0, 1), [(0.0, 0.7005), (0.189, 0.7005)], n=40)
        G.anneau(tole, (0, -0.25, 0), (0, 0, 1), 0.20, 0.205, 0.02, 0.05, n=40)
        G.anneau(tole, (0, -0.25, 0), (0, 0, 1), 0.20, 0.205, 0.72, 0.75, n=40)
        m.fin(); return
    if var == 'B':                                                # trois poubelles de tri, leurs fenêtres, leurs bouches
        inox = mt('B_poub_inox', (0.64, 0.65, 0.66), 0.3, 0.85, sale=((0.45, 0.45, 0.45), 0.2))
        fenetre = mt('B_poub_fenetre', (0.12, 0.13, 0.14), 0.1)
        bouche = mt('B_poub_bouche', (0.015, 0.015, 0.015), 0.7)
        m = au_mur(coll, 'quai_poub_B', g, y_bc); G, P, F = m.G, m.P, m.F
        for k, nom in enumerate(('tri_canettes', 'tri_papier', 'tri_autres')):
            x = (k - 1) * 0.41; a, b = x - 0.20, x + 0.20
            G.prisme(inox, [(-0.002, 0.0), (-0.40, 0.0), (-0.40, 0.98), (-0.36, 1.02), (-0.002, 1.02)], a, b, axe='x')
            G.boite(fenetre, x - 0.13, x + 0.13, -0.403, -0.40, 0.20, 0.70)                                         # la fenêtre
            F.avant(imp(nom, 'B', nom, (0.64, 0.65, 0.66), 0.4), x - 0.18, x + 0.18, 0.75, 0.95, -0.4005)
            if k == 0:                                            # les bouches, sur le dessus : deux trous ronds, une fente, un carré
                for cx in (x - 0.08, x + 0.08):
                    G.tour(bouche, (cx, -0.20, 1.0205), (0, 0, 1), [(0.0, 0.0), (0.05, 0.0)], n=28)
            elif k == 1: P.boite(bouche, x - 0.15, x + 0.15, -0.23, -0.17, 1.02, 1.0205)
            else: P.boite(bouche, x - 0.10, x + 0.10, -0.30, -0.10, 1.02, 1.0205)
        m.fin(); return
    inox = mt('C_poub_inox', (0.68, 0.69, 0.70), 0.28, 0.9, sale=((0.5, 0.5, 0.5), 0.2))                         # C : l'inox, son volet
    noir = mt('C_poub_noir', (0.015, 0.015, 0.015), 0.7)
    m = au_mur(coll, 'quai_poub_C', g, y_bc); G, P, F = m.G, m.P, m.F
    G.boite(inox, -0.21, 0.21, -0.36, -0.002, 0.0, 0.70)
    for a, b in ((-0.21, -0.15), (0.15, 0.21)): G.boite(inox, a, b, -0.36, -0.002, 0.70, 0.90)
    G.boite(noir, -0.15, 0.15, -0.30, -0.002, 0.70, 0.90)                                                          # la bouche
    P.boite(inox, -0.148, 0.148, -0.362, -0.356, 0.72, 0.88)                                                       # le volet
    G.prisme(inox, [(-0.002, 0.90), (-0.38, 0.90), (-0.38, 0.94), (-0.30, 1.00), (-0.002, 1.00)], -0.22, 0.22, axe='x')
    F.avant(imp('poubelle', 'C', 'poubelle', (0.68, 0.69, 0.70), 0.35), -0.15, 0.15, 0.40, 0.56, -0.3605)
    m.fin()

# ── le panneau d'affichage ──
def affichage(var, coll, g, y):
    m = au_mur(coll, f'quai_affichage_{var}', g, y); G, P, F = m.G, m.P, m.F
    if var == 'A':                                                # un cadre d'aluminium, le fond gris vide, quatre pinces
        alu = mt('A_aff_alu', (0.55, 0.56, 0.57), 0.35, 0.8, sale=((0.35, 0.35, 0.35), 0.3))
        fond = mt('A_aff_fond', (0.50, 0.51, 0.50), 0.8, sale=((0.36, 0.36, 0.35), 0.5))
        G.boite(fond, -0.86, 0.86, -0.012, -0.002, 1.24, 2.26)
        for a, b, c, d in ((-0.90, 0.90, 1.20, 1.24), (-0.90, 0.90, 2.26, 2.30), (-0.90, -0.86, 1.24, 2.26), (0.86, 0.90, 1.24, 2.26)):
            G.boite(alu, a, b, -0.032, -0.002, c, d)
        for x in (-0.82, 0.82):
            for z in (1.30, 2.20): P.boite(alu, x - 0.02, x + 0.02, -0.018, -0.012, z - 0.015, z + 0.015)
    elif var == 'B':                                              # un caisson lumineux vide (le format B0), blanc
        alu = mt('B_aff_alu', (0.70, 0.71, 0.72), 0.3, 0.8)
        blanc = mt('B_aff_blanc', (0.93, 0.94, 0.93), 0.4, emit=1.4)
        G.boite(alu, -0.80, 0.80, -0.10, -0.002, 1.05, 2.25)
        P.boite(blanc, -0.74, 0.74, -0.1012, -0.10, 1.11, 2.19)
    else:                                                         # un cadre d'inox, le fond bleu nuit vide
        inox = mt('C_aff_inox', (0.68, 0.69, 0.70), 0.28, 0.9)
        fond = mt('C_aff_fond', (0.05, 0.08, 0.14), 0.6, sale=((0.04, 0.05, 0.08), 0.3))
        G.boite(fond, -0.90, 0.90, -0.016, -0.002, 1.14, 2.26)
        for a, b, c, d in ((-0.95, 0.95, 1.10, 1.14), (-0.95, 0.95, 2.26, 2.30), (-0.95, -0.90, 1.14, 2.26), (0.90, 0.95, 1.14, 2.26)):
            G.boite(inox, a, b, -0.04, -0.002, c, d)
    m.fin()

# ── le nom de la station, suspendu ──
def station(var, coll, g, dessous, x, y):
    Z = g['Z']; m = Meuble(coll, f'quai_station_{var}', (x, y, Z)); G, P, F = m.G, m.P, m.F
    fer = mt('station_fer', (0.12, 0.12, 0.12), 0.5, 0.6)
    if var == 'A':
        w, z0, z1, e = 0.90, 2.80, 3.25, 0.04
        G.boite(mt('A_station_caisse', (0.06, 0.055, 0.05), 0.6), -w, w, -e, e, z0, z1)
        face = imp('station', 'A', 'station', (0.06, 0.055, 0.05), 0.5)
    elif var == 'B':
        w, z0, z1, e = 0.90, 2.75, 3.25, 0.07
        G.boite(mt('B_station_alu', (0.70, 0.71, 0.72), 0.3, 0.8), -w - 0.02, w + 0.02, -e + 0.005, e - 0.005, z0 - 0.02, z1 + 0.02)
        face = imp('station', 'B', 'station', (0.95, 0.95, 0.92), 0.4, emit=2.2)
    else:
        w, z0, z1, e = 1.00, 2.85, 3.25, 0.03
        G.boite(mt('C_station_caisse', (0.03, 0.03, 0.035), 0.5), -w, w, -e, e, z0, z1)
        G.boite(fer, -w + 0.10, w - 0.10, -0.015, 0.015, z1, z1 + 0.03)                                             # la barre
        face = imp('station', 'C', 'station', (0.03, 0.03, 0.035), 0.4)
    F.avant(face, -w, w, z0, z1, -e - 0.0005); F.arriere(face, -w, w, z0, z1, e + 0.0005)
    if var == 'B': G.boite(mt('B_station_alu', (0.70, 0.71, 0.72), 0.3, 0.8), -w - 0.02, w + 0.02, -e, e, z1 + 0.02, z1 + 0.035)
    zt = z1 + (0.035 if var == 'B' else 0.03 if var == 'C' else 0.0)
    for s in (-1, 1):                                             # deux tiges jusqu'au plafond, un œillet en haut
        xx = s * (w - 0.20); zh = dessous(x + xx, y) - Z
        P.cyl(fer, (xx, 0, zt), (xx, 0, zh), 0.006, 10)
        P.boite(fer, xx - 0.03, xx + 0.03, -0.03, 0.03, zh - 0.012, zh)
    m.fin()

# ── les bancs ──
def bancs(var, coll, g, places):
    for k, (y, L) in enumerate(places):
        m = au_mur(coll, f'quai_banc_{var}{k}', g, y); G, P = m.G, m.P
        if var == 'A':                                            # des lattes de bois sombre sur des pieds de fonte
            fonte = mt('A_banc_fonte', (0.05, 0.05, 0.05), 0.5, 0.4, sale=((0.03, 0.03, 0.03), 0.3))
            bois = mt('A_banc_bois', (0.20, 0.12, 0.07), 0.6, sale=((0.13, 0.08, 0.05), 0.4))
            pied = [(-0.74, 0.0), (-0.69, 0.0), (-0.66, 0.38), (-0.33, 0.38), (-0.30, 0.0), (-0.25, 0.0), (-0.28, 0.40), (-0.19, 0.88),
                    (-0.23, 0.89), (-0.32, 0.45), (-0.74, 0.45)]
            for x in (-L / 2 + 0.10, 0.0, L / 2 - 0.10):
                G.prisme(fonte, pied, x - 0.02, x + 0.02, axe='x')
            y0 = -0.745
            for i in range(4):
                G.boite(bois, -L / 2, L / 2, y0, y0 + 0.085, 0.45, 0.48); y0 += 0.107
            a, b = Vector((-0.32, 0.45)), Vector((-0.23, 0.89)); n = Vector((-0.44, 0.09)).normalized()
            for t in (0.28, 0.58, 0.88):
                p = a + (b - a) * t + n * 0.0145
                G.barre(bois, (-L / 2, p.x, p.y), (L / 2, p.x, p.y), 0.085, 0.028, (0, n.x, n.y))
        elif var == 'B':                                          # des sièges coques sur une poutre, deux pieds
            acier = mt('B_banc_acier', (0.55, 0.56, 0.57), 0.35, 0.8, sale=((0.35, 0.35, 0.35), 0.2))
            coque = mt('B_banc_coque', (0.06, 0.17, 0.45), 0.35, sale=((0.05, 0.12, 0.30), 0.15))
            G.boite(acier, -L / 2 + 0.05, L / 2 - 0.05, -0.50, -0.42, 0.30, 0.38)                                  # la poutre
            for x in (-L / 2 + 0.40, L / 2 - 0.40):
                G.boite(acier, x - 0.04, x + 0.04, -0.50, -0.42, 0.02, 0.30)
                G.boite(acier, x - 0.15, x + 0.15, -0.57, -0.35, 0.0, 0.02)
            ligne = [(-0.74, 0.455), (-0.70, 0.445), (-0.50, 0.432), (-0.38, 0.432), (-0.33, 0.46), (-0.30, 0.55), (-0.27, 0.80), (-0.265, 0.84)]
            prof = bande(ligne, 0.014); n_ = int(L / 0.52); w = L / n_
            zb = z_de(ligne, -0.46) - 0.007
            for i in range(n_):
                x = -L / 2 + w * (i + 0.5)
                G.prisme(coque, prof, x - 0.23, x + 0.23, axe='x', lisses=set(range(len(prof))))
                G.boite(acier, x - 0.06, x + 0.06, -0.49, -0.43, 0.38, zb)                                          # sa console
        else:                                                     # une tôle d'inox perforé pliée, sur des pieds ronds
            inox = mt('C_banc_inox', (0.66, 0.67, 0.68), 0.3, 0.9, sale=((0.48, 0.48, 0.48), 0.15))
            tole = perfore('C_banc_tole', (0.66, 0.67, 0.68))
            ligne = [(-0.72, 0.40), (-0.72, 0.45), (-0.36, 0.45), (-0.31, 0.48), (-0.26, 0.86)]
            G.prisme(tole, bande(ligne, 0.004), -L / 2, L / 2, axe='x')
            for x in (-L / 2 + 0.30, L / 2 - 0.30):
                for yy in (-0.62, -0.38):
                    G.cyl(inox, (x, yy, 0.012), (x, yy, 0.448), 0.022, 16)
                    G.cyl(inox, (x, yy, 0.0), (x, yy, 0.012), 0.05, 20)
                G.boite(inox, x - 0.03, x + 0.03, -0.66, -0.34, 0.428, 0.448)                                       # la traverse sous l'assise
                G.barre(inox, (x, -0.36, 0.448), (x, -0.30, 0.70), 0.05, 0.012, (0, -0.99, 0.15))                    # l'appui du dossier
        m.fin()

# ── le tableau des départs, suspendu ──
def tableau(var, coll, g, dessous, x, y):
    Z = g['Z']; m = Meuble(coll, f'quai_tableau_{var}', (x, y, Z)); G, P, F = m.G, m.P, m.F
    fer = mt('station_fer', (0.12, 0.12, 0.12), 0.5, 0.6)
    noir = mt('tableau_noir', (0.025, 0.025, 0.028), 0.5)
    if var == 'A':
        w, z0, z1, e = 0.80, 2.47, 2.85, 0.06
        G.boite(noir, -w, w, -e, e, z0, z1)
        face = imp('tableau', 'A', 'tableau', (0.02, 0.02, 0.02), 0.3, emit=3.0)
        F.avant(face, -w + 0.02, w - 0.02, z0 + 0.02, z1 - 0.02, -e - 0.0005); F.arriere(face, -w + 0.02, w - 0.02, z0 + 0.02, z1 - 0.02, e + 0.0005)
        tiges = (-w + 0.15, w - 0.15)
    elif var == 'B':
        w, z0, z1, e = 0.85, 2.40, 2.86, 0.08
        G.boite(mt('B_tableau_gris', (0.50, 0.51, 0.52), 0.4, 0.5), -w - 0.02, w + 0.02, -e, e, z0 - 0.02, z1 + 0.02)
        face = imp('tableau', 'B', 'tableau', (0.02, 0.02, 0.02), 0.3, emit=2.6)
        F.avant(face, -w, w, z0, z1, -e - 0.0005); F.arriere(face, -w, w, z0, z1, e + 0.0005)
        tiges = (-w + 0.15, w - 0.15)
    else:                                                         # deux écrans de 42 pouces, sous une barre
        w, z0, z1, e = 0.98, 2.29, 2.85, 0.04
        for s, nom in ((-1, 'ecran_1'), (1, 'ecran_2')):
            xc = s * 0.50
            G.boite(noir, xc - 0.49, xc + 0.49, -e, e, z0, z1)
            F.avant(imp(nom, 'C', nom, (0.02, 0.02, 0.03), 0.2, emit=2.4), xc - 0.48, xc + 0.48, z0 + 0.01, z1 - 0.01, -e - 0.0005)
        G.boite(fer, -w, w, -0.02, 0.02, z1, z1 + 0.04)
        tiges = (-0.70, 0.70)
    zt = z1 + (0.04 if var == 'C' else 0.02 if var == 'B' else 0.0)
    for xx in tiges:
        zh = dessous(x + xx, y) - Z
        P.cyl(fer, (xx, 0, zt), (xx, 0, zh), 0.008, 10)
        P.boite(fer, xx - 0.035, xx + 0.035, -0.035, 0.035, zh - 0.012, zh)
    m.fin()

# ── l'horloge, suspendue ──
def horloge(var, coll, g, dessous, x, y):
    Z = g['Z']; m = Meuble(coll, f'quai_horloge_{var}', (x, y, Z)); G, P, F = m.G, m.P, m.F
    fer = mt('station_fer', (0.12, 0.12, 0.12), 0.5, 0.6)
    if var == 'C':                                                # numérique : un caisson noir, les chiffres rouges
        noir = mt('C_horloge_noir', (0.02, 0.02, 0.02), 0.5)
        zc = 2.80; G.boite(noir, -0.26, 0.26, -0.05, 0.05, zc - 0.10, zc + 0.10)
        face = imp('horloge', 'C', 'horloge', (0.02, 0.02, 0.02), 0.3, emit=3.0)
        F.avant(face, -0.25, 0.25, zc - 0.09, zc + 0.09, -0.0505); F.arriere(face, -0.25, 0.25, zc - 0.09, zc + 0.09, 0.0505)
        zt, xs = zc + 0.10, (-0.18, 0.18)
    else:                                                         # ronde, à double face ; les aiguilles en relief
        R = 0.225 if var == 'A' else 0.20
        cadre = mt('A_horloge_cadre', (0.04, 0.04, 0.04), 0.4) if var == 'A' else mt('B_horloge_cadre', (0.72, 0.73, 0.74), 0.3, 0.8)
        aig = mt('horloge_aiguille', (0.03, 0.03, 0.03), 0.4); trot = mt('horloge_trotteuse', (0.75, 0.08, 0.05), 0.4)
        zc = 2.80; c = (0, 0, zc)
        G.tour(cadre, c, (0, 1, 0), [(0.0, -0.035), (R, -0.035), (R + 0.012, -0.028), (R + 0.012, 0.028), (R, 0.035), (0.0, 0.035)], n=48)
        for s in (-1, 1):
            G.anneau(cadre, c, (0, s, 0), R - 0.012, R + 0.012, 0.035, 0.048, n=48)                                  # la lunette
            F.disque(imp('horloge', var, 'horloge', (0.95, 0.95, 0.93), 0.4), (0, s * 0.0355, zc), R - 0.012, sens=s)
            for th, lg, la in (((HEURE % 12 + MINUTE / 60) * 30, 0.52, 0.022), (MINUTE * 6, 0.80, 0.015)):          # les aiguilles
                t = math.radians(th); u = (math.sin(t) * -s, math.cos(t))
                G.barre(aig, (-u[0] * 0.04 * R / 0.2, s * 0.039, zc - u[1] * 0.04 * R / 0.2), (u[0] * lg * R, s * 0.039, zc + u[1] * lg * R),
                        la, 0.003, (0, s, 0))
            t = math.radians(23 * 6); u = (math.sin(t) * -s, math.cos(t))
            P.barre(trot, (-u[0] * 0.06, s * 0.0425, zc - u[1] * 0.06), (u[0] * 0.85 * R, s * 0.0425, zc + u[1] * 0.85 * R), 0.004, 0.002, (0, s, 0))
        zt, xs = zc + R + 0.012, (0.0,)
        P.boite(fer, -0.03, 0.03, -0.02, 0.02, zt, zt + 0.04)                                                       # la chape
        zt += 0.04
    for xx in xs:
        zh = dessous(x + xx, y) - Z
        P.cyl(fer, (xx, 0, zt), (xx, 0, zh), 0.008, 10)
        P.boite(fer, xx - 0.035, xx + 0.035, -0.035, 0.035, zh - 0.012, zh)
    m.fin()

def mobilier(var, coll, g, dessous, yr):
    """Tout le mobilier de la variante, à sa place depuis la caméra de la référence (yr). En A, les téléphones, le distributeur, le
    panneau « sol glissant » et les bancs viennent des modèles de Sketchfab choisis le 11/12 (quai_modeles.py), s'ils sont là et
    si SKETCHFAB est vrai ; sinon, les meubles modélisés ici."""
    XG, XP = g['XG'], g['XP']
    import quai_modeles as qs
    sk = lambda n: SKETCHFAB and var == 'A' and qs.present(n)
    ys_tel = (yr + 1.92, yr + 2.71)
    if sk('telephone'):
        for k, y in enumerate(ys_tel): qs.telephone(coll, g, y, k)
    else: telephones(var, coll, g, ys_tel)
    if sk('panneau'): qs.panneau(coll, g, XG + 0.95, yr + 3.45)
    else: sol_glissant(var, coll, g, XG + 0.95, yr + 3.45)
    if sk('distributeur'): qs.distributeur(coll, g, yr + 4.57)
    else: distributeur(var, coll, g, yr + 4.57)
    poubelles(var, coll, g, yr + 5.35, yr + 10.6)
    affichage(var, coll, g, yr + 6.53)
    station(var, coll, g, dessous, (XG + XP) / 2, yr + 7.5)
    places = ((yr + 8.25, 2.90), (yr + 12.7, 2.40))
    # 12/12, à la demande (« c'est assez vide jusqu'aux téléphones », le quai raccourci à 33,4 m) : des bancs aussi entre le
    # pied de l'escalier et les téléphones, au pas des deux autres (4,5 m), le premier à 4,5 m de l'escalier
    y = g['Y_FIN'] + 4.5; avant = []
    while y < ys_tel[0] - 4.0: avant.append((y, 2.40)); y += 4.5
    places = tuple(avant) + places
    if sk('banc'):
        for k, (y, _) in enumerate(places): qs.banc(coll, g, y, k)
    else: bancs(var, coll, g, places)
    tableau(var, coll, g, dessous, XP - 0.30, yr + 10.0)
    horloge(var, coll, g, dessous, XP - 1.50, yr + 13.2)
