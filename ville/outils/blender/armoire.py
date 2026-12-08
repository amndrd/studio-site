# La ville, le kit : l'armoire brune de l'immeuble de droite (scène 1, l'entrée du métro), entre le pilier sombre et le rideau de fer.
# Dans la référence : une armoire étroite en tôle brune (0,46 m de large, 1,67 m de haut), coiffée d'une visière plus claire qui
# avance ; dessous, une fenêtre sombre ; un triangle rouge pointe en bas vers 1,15 m ; un socle sombre en retrait.
#   A  comme la référence : le distributeur du parking à vélos de la gare. La plaque de la visière ; dessous, une niche vitrée,
#      l'écran au fond ; sur la porte, le triangle rouge (START), le clavier à membrane, les boutons, les fentes à billets et à
#      pièces, le lecteur de cartes, la fente du reçu, le bac à monnaie, la plaque de l'exploitant ; la serrure, les charnières,
#      les ouïes et l'autocollant sur le flanc.
#   B  le téléphone public : une niche haute sous la visière, éclairée par un tube ; le téléphone vert (son combiné sur sa
#      fourche, le cordon armé, le clavier), le mode d'emploi au fond, une tablette ; la porte du coffre à pièces dessous.
#   C  l'armoire à incendie (un poteau d'incendie extérieur, peint comme l'immeuble) : la lampe rouge sur la visière, une porte
#      vitrée en haut sur le dévidoir rouge, le tuyau enroulé et la lance, le triangle rouge, FIRE HOSE, la vignette de contrôle, la poignée.
# Les faces imprimées viennent de ville/textures/armoire/<variante>/ (ville/outils/armoire_faces.py) : une face transparente est
# imprimée sur la peinture, sous la crasse.
# usage : import armoire ; armoire.armoire('A', coll, x0=4.63, x1=5.09, y_face=11.64, y_mur=12.0, z_sol=0.15)
# Retenu le 08/12 : A, le distributeur du parking à vélos (le défaut de la scène), l'autocollant du flanc gardé ; B et C restent
# dans le kit.
import bpy, bmesh, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl          # le matériau sali, les tubes, le booléen
from pilier import G3              # les boîtes, les prismes, les anneaux

TEXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'armoire')

# ── la géométrie : un tour (un profil tourné autour d'un axe) ──
class G4(G3):
    def tour(s, m, c, axe, profil, n=24):
        """Un solide de révolution : profil = [(rayon, position le long de l'axe), …] ; un rayon nul ferme en pointe."""
        bm = s._b(m); c = Vector(c); d = Vector(axe).normalized(); u = d.orthogonal().normalized(); v = d.cross(u)
        rangs = []
        for r, a in profil:
            if r < 1e-6: rangs.append([bm.verts.new(c + d * a)])
            else: rangs.append([bm.verts.new(c + d * a + (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n)) * r) for k in range(n)])
        fs = []
        for A, B in zip(rangs, rangs[1:]):
            for k in range(n):
                j = (k + 1) % n
                if len(A) == 1: q = (A[0], B[j], B[k])
                elif len(B) == 1: q = (A[k], A[j], B[0])
                else: q = (A[k], A[j], B[j], B[k])
                f = bm.faces.new(q); f.smooth = True; fs.append(f)
        for R in (rangs[0], rangs[-1]):
            if len(R) > 1: fs.append(bm.faces.new(R))
        bmesh.ops.recalc_face_normals(bm, faces=fs)

# ── les pièces imprimées : une face porte l'image, placée par son cadre dans le monde ──
class Imp:
    QUADS = {'-y': ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), '+y': ((1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)),
             '-x': ((0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)), '+x': ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)),
             '-z': ((0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)), '+z': ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))}
    def __init__(s): s.bm = {}; s.mat = {}
    def boite(s, m, cadre, x0, x1, y0, y1, z0, z1, face='-y'):
        """cadre = (a0, a1, b0, b1) : l'image couvre ce rectangle de la face (a : x pour −y, y pour −x, du bord gauche au droit ;
        b : z) ; les autres faces ont des UV hors de l'image, elles gardent la peinture."""
        if m.name not in s.bm:
            b = bmesh.new(); b.loops.layers.uv.new('UVMap'); s.bm[m.name] = b; s.mat[m.name] = m
        bm = s.bm[m.name]; uv = bm.loops.layers.uv.active
        V = {(i, j, k): bm.verts.new((x, y, z)) for i, x in enumerate((x0, x1)) for j, y in enumerate((y0, y1)) for k, z in enumerate((z0, z1))}
        a0, a1, b0, b1 = cadre
        for nf, q in s.QUADS.items():
            f = bm.faces.new([V[t] for t in q])
            for l in f.loops:
                co = l.vert.co
                if nf == face:
                    a = co.x if face == '-y' else co.y
                    l[uv].uv = ((a - a0) / (a1 - a0), (co.z - b0) / (b1 - b0))
                else: l[uv].uv = (-2.0, -2.0)
    def objets(s, coll, prefixe, parent=None, biseau=0.0015):
        for nom, bm in s.bm.items():
            me = bpy.data.meshes.new(f'{prefixe}_{nom}'); bm.to_mesh(me); bm.free()
            o = bpy.data.objects.new(f'{prefixe}_{nom}', me); coll.objects.link(o); me.materials.append(s.mat[nom])
            if parent: o.parent = parent
            if biseau:
                b = o.modifiers.new('biseau', 'BEVEL'); b.width = biseau; b.segments = 1
                b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); b.harden_normals = True
        s.bm = {}

def imprime(nom, var, face, couleur, rough=0.45, metal=0.0, sale=None, coulures=0.0, emit=0.0):
    """La peinture (salie comme les autres) avec l'image posée dessous la crasse ; hors de l'image, la peinture seule."""
    m = cl.materiau(nom, couleur, rough, metal, sale=sale, coulures=coulures)
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    if any(n.type == 'TEX_IMAGE' for n in nt.nodes): return m
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES, var, f'{face}.png'), check_existing=True)
    im.extension = 'CLIP'; im.interpolation = 'Cubic'
    hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 1.2      # AgX désature les couleurs vives
    nt.links.new(im.outputs['Color'], hs.inputs['Color'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (*couleur, 1)
    nt.links.new(im.outputs['Alpha'], mx.inputs['Factor']); nt.links.new(hs.outputs['Color'], mx.inputs[7])
    premier = [n for n in nt.nodes if n.type == 'MIX' and n.name != mx.name and n.data_type == 'RGBA' and not n.inputs[6].is_linked]   # (par le nom : bpy rend un nouvel objet à chaque accès)
    if premier: nt.links.new(mx.outputs[2], premier[0].inputs[6])
    else: nt.links.new(mx.outputs[2], b.inputs['Base Color'])
    if emit:                                       # un écran rétroéclairé : l'image seule s'allume
        nt.links.new(hs.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return m

def verre(nom):
    m = cl.materiau(nom, (0.86, 0.9, 0.9), 0.04)
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Transmission Weight'].default_value = 1.0; b.inputs['IOR'].default_value = 1.5
    try: m.use_raytrace_refraction = True; m.thickness_mode = 'SLAB'
    except AttributeError: pass
    return m

def mats(var):
    mt = cl.materiau
    brun, sale = (0.13, 0.062, 0.03), ((0.07, 0.045, 0.03), 0.45)
    M = dict(peinture=mt('ar_peinture', brun, 0.42, sale=sale, coulures=0.5),
             interieur=mt('ar_interieur', (0.09, 0.05, 0.03), 0.6, sale=((0.04, 0.03, 0.02), 0.4)),
             visiere=mt('ar_visiere', (0.3, 0.17, 0.085), 0.4, sale=((0.15, 0.1, 0.06), 0.5), coulures=0.6),
             socle=mt('ar_socle', (0.03, 0.03, 0.031), 0.6, 0.3, sale=((0.06, 0.055, 0.05), 0.5), rouille=((0.1, 0.05, 0.025), 0.2)),
             inox=mt('ar_inox', (0.58, 0.58, 0.57), 0.3, 1.0, sale=((0.25, 0.24, 0.22), 0.3)),
             noir=mt('ar_noir', (0.015, 0.015, 0.016), 0.45),
             fente=mt('ar_fente', (0.002, 0.002, 0.002), 0.9),
             caoutchouc=mt('ar_caoutchouc', (0.02, 0.02, 0.02), 0.75),
             led=mt('ar_led', (0.2, 1.0, 0.35), 0.3, emit=4.0),
             verre=verre('ar_verre'))
    sa = dict(sale=sale)
    M['porte'] = imprime(f'ar_{var}_porte', var, 'face', brun, 0.42, coulures=0.4, **sa)
    M['flanc'] = imprime(f'ar_{var}_flanc', var, 'cote', brun, 0.42, coulures=0.5, **sa)
    M['plaque'] = imprime(f'ar_{var}_plaque', var, 'capot', (0.6, 0.6, 0.58), 0.4, 0.6, sale=((0.3, 0.27, 0.22), 0.35))
    if var == 'A':
        M['ecran'] = imprime('ar_A_ecran', 'A', 'ecran', (0.02, 0.02, 0.022), 0.3, emit=0.35)
        M['gris'] = imprime('ar_A_gris', 'A', 'face', (0.33, 0.33, 0.34), 0.4)                      # la membrane, les boutons
        M['lecteur'] = imprime('ar_A_lecteur', 'A', 'face', (0.02, 0.02, 0.022), 0.35)          # le lecteur de cartes : le noir
        M['plaque_porte'] = imprime('ar_A_plaque_porte', 'A', 'face', (0.6, 0.6, 0.58), 0.4, 0.6) # sur les côtés
    elif var == 'B':
        M['ecran'] = imprime('ar_B_ecran', 'B', 'ecran', (0.45, 0.43, 0.4), 0.55)
        M['telephone'] = imprime('ar_B_telephone', 'B', 'telephone', (0.2, 0.42, 0.18), 0.35, sale=((0.12, 0.2, 0.1), 0.3))
        M['vert'] = mt('ar_B_vert', (0.2, 0.42, 0.18), 0.35, sale=((0.12, 0.2, 0.1), 0.3))
        M['tube'] = mt('ar_B_tube', (1.0, 0.95, 0.85), 0.3, emit=6.0)
        M['plaque_porte'] = imprime('ar_B_plaque_porte', 'B', 'face', (0.6, 0.6, 0.58), 0.4, 0.6)
    else:
        M['lampe'] = mt('ar_C_lampe', (0.9, 0.05, 0.03), 0.15, emit=3.0)
        M['toile'] = mt('ar_C_tuyau', (0.72, 0.7, 0.64), 0.6, sale=((0.4, 0.38, 0.33), 0.35))                  # le tuyau semi-rigide
        M['laiton'] = mt('ar_C_laiton', (0.6, 0.42, 0.16), 0.3, 1.0, sale=((0.25, 0.18, 0.08), 0.35))
        M['rouge'] = mt('ar_C_rouge', (0.5, 0.03, 0.02), 0.4)
        M['plaque_porte'] = imprime('ar_C_plaque_porte', 'C', 'face', (0.6, 0.6, 0.58), 0.4, 0.6)
    return M

# ── les pièces communes ──
def socle(G, M, x0, x1, yf, yb, zs, zb):
    """Le socle en retrait de 3 cm, et quatre pattes de scellement (une semelle, une aile contre le socle, un écrou)."""
    G.boite(M['socle'], x0 + 0.03, x1 - 0.03, yf + 0.03, yb - 0.03, zs, zb)
    for xa, xb in ((x0 + 0.05, x0 + 0.11), (x1 - 0.11, x1 - 0.05)):
        for s0, s1, a0, a1 in ((yf - 0.01, yf + 0.03, yf + 0.024, yf + 0.03), (yb - 0.03, yb + 0.01, yb - 0.03, yb - 0.024)):
            G.boite(M['socle'], xa, xb, s0, s1, zs, zs + 0.006)
            G.boite(M['socle'], xa, xb, a0, a1, zs + 0.006, zb - 0.02)
            yc = (s0 + a0) / 2 if s0 < a0 else (a1 + s1) / 2
            G.cyl(M['inox'], ((xa + xb) / 2, yc, zs + 0.006), ((xa + xb) / 2, yc, zs + 0.016), 0.008, 6)

def visiere(G, Gi, M, x0, x1, yf, yb, zt, haut=0.16, avance=0.07, plaque=None):
    """La visière plus claire : sa face avant, son dessus en pente, la goutte d'eau, la plaque rivetée."""
    ya = yf - avance
    G.prisme(M['visiere'], [(ya, zt), (yb, zt), (yb, zt + haut + 0.03), (ya, zt + haut)], x0 - 0.012, x1 + 0.012, axe='x')
    G.boite(M['visiere'], x0 - 0.012, x1 + 0.012, ya - 0.002, ya + 0.006, zt - 0.014, zt)      # le larmier
    px0, px1 = plaque or (x0 + 0.01, x1 - 0.01); pz0, pz1 = zt + 0.02, zt + 0.14
    Gi.boite(M['plaque'], (px0, px1, pz0, pz1), px0, px1, ya - 0.0015, ya, pz0, pz1)
    for x in (px0 + 0.012, px1 - 0.012):
        for z in (pz0 + 0.012, pz1 - 0.012):
            G.tour(M['inox'], (x, ya - 0.0015, z), (0, -1, 0), [(0.004, 0), (0.0035, 0.0012), (0.0, 0.0018)], n=10)
    return ya

def charnieres(G, M, x, yd, yf, zs_):
    """Les charnières du bord gauche : le nœud, une aile sur la porte, une aile sur le corps."""
    for z in zs_:
        G.cyl(M['inox'], (x - 0.007, yd + 0.006, z), (x - 0.007, yd + 0.006, z + 0.09), 0.006, 12)
        G.boite(M['inox'], x - 0.001, x + 0.014, yd - 0.002, yd, z + 0.01, z + 0.08)
        G.boite(M['inox'], x - 0.010, x - 0.004, yd + 0.012, yf, z + 0.01, z + 0.08)

def serrure(G, M, x, yd, z, poignee=True):
    """La serrure à clé (un barillet) et une poignée à palette, sur une platine."""
    G.boite(M['inox'], x - 0.016, x + 0.016, yd - 0.003, yd, z - 0.07, z + 0.05)
    G.tour(M['inox'], (x, yd - 0.003, z + 0.025), (0, -1, 0), [(0.012, 0), (0.012, 0.006), (0.009, 0.008), (0.0, 0.008)], n=20)
    G.boite(M['fente'], x - 0.0012, x + 0.0012, yd - 0.0113, yd - 0.0109, z + 0.018, z + 0.032)
    if poignee:
        G.boite(M['noir'], x - 0.008, x + 0.008, yd - 0.016, yd - 0.003, z - 0.06, z - 0.005)

def ouies(G, m, x, y0, y1, z0, n=6, pas=0.024):
    """Les ouïes d'aération sur le flanc (−x) : un cadre, des lames inclinées qui touchent la tôle."""
    z1 = z0 + n * pas
    G.boite(m, x - 0.003, x, y0, y1, z0 - 0.012, z0 - 0.004); G.boite(m, x - 0.003, x, y0, y1, z1 - 0.008, z1)
    for ya, yb in ((y0, y0 + 0.006), (y1 - 0.006, y1)): G.boite(m, x - 0.003, x, ya, yb, z0 - 0.004, z1 - 0.008)
    for k in range(n):
        z = z0 + k * pas + 0.004
        G.barre(m, (x - 0.0055, y0 + 0.006, z), (x - 0.0055, y1 - 0.006, z), 0.02, 0.002, (-1, 0, 0.5))

def corps(var, M, coll, parent, x0, x1, yf, yb, zb, zt, creux):
    """Le corps : une boîte en tôle, creusée (booléen) par la niche ou l'intérieur."""
    Gc = G3(); Gc.boite(M['peinture'], x0, x1, yf, yb, zb, zt)
    o = Gc.objets(coll, f'armoire_{var}_corps', parent=parent, biseau=0.003)[0]
    for k, (a, b, c, d, e, f) in enumerate(creux):
        cl.RACINE[0] = parent
        coupe = cl.boite(f'armoire_{var}_creux_{k}', a, b, c, d, e, f, M['interieur'], coll)
        cl.trou(o, coupe)
    return o

# ── l'armoire ──
def armoire(var, coll, x0=4.63, x1=5.09, y_face=11.64, y_mur=12.0, z_sol=0.15, prof=0.34):
    M = mats(var); G = G4(); Gp = G4(); Gi = Imp()
    racine = bpy.data.objects.new(f'armoire_{var}', None); coll.objects.link(racine)
    yf, yb = y_face, y_face + prof
    zs, zb, zt = z_sol, z_sol + 0.10, z_sol + 1.49
    xd0, xd1, xm = x0 + 0.025, x1 - 0.025, (x0 + x1) / 2
    yd = yf - 0.02                                                     # la porte rapportée, épaisse de 2 cm
    socle(G, M, x0, x1, yf, yb, zs, zb)
    ya = visiere(G, Gi, M, x0, x1, yf, yb, zt, plaque=(x0 + 0.01, x0 + 0.33) if var == 'C' else None)
    # le flanc gauche (celui que voit la rue) : l'autocollant, les ouïes en bas
    Gi.boite(M['flanc'], (yb - 0.03, yf + 0.03, zs + 0.45, zs + 1.35), x0 - 0.0006, x0, yf + 0.03, yb - 0.03, zs + 0.45, zs + 1.35, face='-x')
    ouies(Gp, M['peinture'], x0, yf + 0.08, yb - 0.08, zb + 0.08)

    if var == 'A':
        zd0, zd1, zn0 = zs + 0.15, zs + 1.15, zs + 1.19
        corps(var, M, coll, racine, x0, x1, yf, yb, zb, zt, [(x0 + 0.045, x1 - 0.045, yf - 0.01, yf + 0.07, zn0, zt + 0.01)])
        # la niche : l'écran au fond, la vitre et son joint
        e0, e1 = x0 + 0.045, x1 - 0.045
        Gi.boite(M['ecran'], (e0, e1, zt - 0.3, zt), e0, e1, yf + 0.068, yf + 0.07, zn0, zt)
        G.boite(M['verre'], e0, e1, yf + 0.006, yf + 0.011, zn0, zt)
        for a, b, c, d in ((e0, e1, zn0, zn0 + 0.008), (e0, e1, zt - 0.008, zt), (e0, e0 + 0.008, zn0 + 0.008, zt - 0.008), (e1 - 0.008, e1, zn0 + 0.008, zt - 0.008)):
            G.boite(M['caoutchouc'], a, b, yf + 0.002, yf + 0.006, c, d)
        # la porte : imprimée (le triangle, le mode d'emploi, les étiquettes)
        cadre = (xd0, xd1, zd0, zd1)
        Gi.boite(M['porte'], cadre, xd0, xd1, yd, yf, zd0, zd1)
        def X(px): return xd0 + px / 1000
        def Z(py): return zd1 - py / 1000
        Gi.boite(M['gris'], cadre, X(40), X(246), yd - 0.003, yd, Z(478), Z(290))                         # le clavier à membrane
        for py in (290, 382):                                                                            # les deux boutons
            G.boite(M['caoutchouc'], X(266), X(354), yd - 0.002, yd, Z(py + 84), Z(py - 4))
            Gi.boite(M['gris'], cadre, X(270), X(350), yd - 0.008, yd - 0.002, Z(py + 80), Z(py))
        # la fente à billets : un bec noir, sa fente, deux témoins verts
        G.boite(M['noir'], X(40), X(240), yd - 0.024, yd, Z(580), Z(522))
        G.boite(M['fente'], X(60), X(220), yd - 0.0245, yd - 0.024, Z(553), Z(549))
        for px in (50, 230): G.boite(M['led'], X(px - 3), X(px + 3), yd - 0.0245, yd - 0.024, Z(555), Z(547))
        # la fente à pièces : une platine inox, la fente verticale, le bouton de retour
        G.boite(M['inox'], X(272), X(350), yd - 0.008, yd, Z(580), Z(522))
        G.boite(M['fente'], X(296), X(300), yd - 0.0085, yd - 0.008, Z(570), Z(532))
        G.tour(M['inox'], ((X(330)), yd - 0.008, Z(551)), (0, -1, 0), [(0.011, 0), (0.011, 0.004), (0.0, 0.006)], n=16)
        Gi.boite(M['lecteur'], cadre, X(40), X(150), yd - 0.012, yd, Z(710), Z(620))                     # le lecteur de cartes
        G.boite(M['noir'], X(230), X(350), yd - 0.016, yd, Z(668), Z(636))                               # la fente du reçu
        G.boite(M['fente'], X(244), X(336), yd - 0.0165, yd - 0.016, Z(654), Z(650))
        # le bac à monnaie : un bec inox ouvert en haut, sa trappe
        bx0, bx1, bz0, bz1 = X(140), X(270), Z(860), Z(770)
        G.boite(M['fente'], bx0 + 0.004, bx1 - 0.004, yd - 0.0005, yd, bz0 + 0.004, bz1 - 0.004)
        G.boite(M['inox'], bx0, bx1, yd - 0.045, yd, bz0, bz0 + 0.003)
        for xa in (bx0, bx1 - 0.003): G.boite(M['inox'], xa, xa + 0.003, yd - 0.045, yd, bz0 + 0.003, bz1)
        G.boite(M['inox'], bx0 + 0.003, bx1 - 0.003, yd - 0.045, yd - 0.042, bz0 + 0.003, bz0 + 0.035)
        G.barre(M['inox'], (bx0 + 0.003, yd - 0.004, bz1 - 0.004), (bx1 - 0.003, yd - 0.004, bz1 - 0.004), 0.002, 0.002, (0, 0, 1))
        G.barre(M['noir'], (xm - 0.0, yd - 0.006, bz1 - 0.004), (xm, yd - 0.04, bz1 - 0.03), 0.122, 0.003, (0, -1, 1))   # la trappe
        Gi.boite(M['plaque_porte'], cadre, X(45), X(365), yd - 0.0015, yd, Z(975), Z(905))                # la plaque de l'exploitant
        for px in (52, 358): G.tour(M['inox'], (X(px), yd - 0.0015, Z(940)), (0, -1, 0), [(0.003, 0), (0.0, 0.0015)], n=8)
        serrure(G, M, X(388), yd, Z(720))
        charnieres(G, M, xd0, yd, yf, (zd0 + 0.1, zd1 - 0.2))

    elif var == 'B':
        zd0, zd1, zn0, pn = zs + 0.15, zs + 0.77, zs + 0.83, 0.20
        corps(var, M, coll, racine, x0, x1, yf, yb, zb, zt, [(x0 + 0.045, x1 - 0.045, yf - 0.01, yf + pn, zn0, zt + 0.01)])
        e0, e1 = x0 + 0.045, x1 - 0.045; yn = yf + pn
        Gi.boite(M['ecran'], (e0, e1, zt - 0.66, zt), e0, e1, yn - 0.002, yn, zn0, zt)
        G.boite(M['inox'], e0, e1, yf - 0.03, yn - 0.002, zn0, zn0 + 0.012)                             # la tablette
        G.boite(M['tube'], e0 + 0.03, e1 - 0.03, yf + 0.013, yf + 0.029, zt - 0.02, zt - 0.003)                  # le tube sous la visière
        G.boite(M['noir'], e0 + 0.02, e1 - 0.02, yf + 0.01, yf + 0.032, zt - 0.003, zt)
        # le téléphone : sa façade imprimée, son dessus en pente, le clavier en relief
        tx0, tx1, tz0, tz1 = xm - 0.07, xm + 0.13, zn0 + 0.10, zn0 + 0.42
        ty = yn - 0.11
        Gi.boite(M['telephone'], (tx0, tx1, tz0, tz1), tx0, tx1, ty, yn - 0.002, tz0, tz1)
        G.prisme(M['vert'], [(ty, tz1), (yn - 0.002, tz1), (yn - 0.002, tz1 + 0.05), (ty + 0.03, tz1 + 0.02)], tx0, tx1, axe='x')
        def TX(px): return tx0 + px / 1000
        def TZ(py): return tz1 - py / 1000
        Gi.boite(M['telephone'], (tx0, tx1, tz0, tz1), TX(14), TX(190), ty - 0.003, ty, TZ(280), TZ(112))
        # la fourche et le combiné, à gauche du téléphone
        G.boite(M['vert'], tx0 - 0.012, tx0, ty + 0.025, ty + 0.075, tz0 + 0.09, tz0 + 0.25)
        yh = ty - 0.01; hx0, hx1 = tx0 - 0.058, tx0 - 0.006
        G.prisme(M['vert'], [(yh, tz0 + 0.04), (yh, tz0 + 0.30), (yh + 0.065, tz0 + 0.30), (yh + 0.065, tz0 + 0.25), (yh + 0.03, tz0 + 0.25),
                             (yh + 0.03, tz0 + 0.09), (yh + 0.065, tz0 + 0.09), (yh + 0.065, tz0 + 0.04)], hx0, hx1, axe='x')
        for zc in (tz0 + 0.27, tz0 + 0.065):                                                             # l'écouteur, le micro
            G.tour(M['noir'], ((hx0 + hx1) / 2, yh, zc), (0, -1, 0), [(0.018, 0), (0.016, 0.003), (0.0, 0.004)], n=16)
        hc = (hx0 + hx1) / 2
        cl.RACINE[0] = racine
        cl.tube(f'armoire_B_cordon', [(hc, yh + 0.05, tz0 + 0.04), (hc, yh + 0.05, tz0 - 0.04), (hc + 0.02, yh + 0.06, tz0 - 0.09),
                                     (tx0 - 0.03, ty + 0.06, tz0 - 0.05), (tx0 - 0.004, ty + 0.06, tz0 + 0.03)], 0.0055, M['inox'], coll)
        G.boite(M['inox'], tx0 - 0.006, tx0, ty + 0.05, ty + 0.07, tz0 + 0.02, tz0 + 0.04)              # l'entrée du cordon
        # la porte du coffre à pièces
        cadre = (xd0, xd1, zd0, zd1)
        Gi.boite(M['porte'], cadre, xd0, xd1, yd, yf, zd0, zd1)
        def X(px): return xd0 + px / 1000
        def Z(py): return zd1 - py / 1000
        Gi.boite(M['plaque_porte'], cadre, X(45), X(365), yd - 0.0015, yd, Z(596), Z(526))
        for px in (52, 358): G.tour(M['inox'], (X(px), yd - 0.0015, Z(561)), (0, -1, 0), [(0.003, 0), (0.0, 0.0015)], n=8)
        serrure(G, M, X(388), yd, Z(330), poignee=False)
        charnieres(G, M, xd0, yd, yf, (zd0 + 0.08, zd1 - 0.17))

    else:
        zd0, zd1 = zs + 0.15, zs + 1.47
        w0, w1, wz0, wz1 = xd0 + 0.045, xd0 + 0.365, zd1 - 0.30, zd1 - 0.04          # la fenêtre de la porte
        corps(var, M, coll, racine, x0, x1, yf, yb, zb, zt, [(x0 + 0.028, x1 - 0.028, yf - 0.01, yb - 0.02, zd0 + 0.003, zd1 - 0.003)])
        cadre = (xd0, xd1, zd0, zd1)
        for a, b, c, d in ((xd0, w0, zd0, zd1), (w1, xd1, zd0, zd1), (w0, w1, zd0, wz0), (w0, w1, wz1, zd1)):
            Gi.boite(M['porte'], cadre, a, b, yd, yf, c, d)
        G.boite(M['verre'], w0, w1, yd + 0.008, yd + 0.012, wz0, wz1)
        for a, b, c, d in ((w0, w1, wz0, wz0 + 0.008), (w0, w1, wz1 - 0.008, wz1), (w0, w0 + 0.008, wz0 + 0.008, wz1 - 0.008), (w1 - 0.008, w1, wz0 + 0.008, wz1 - 0.008)):
            G.boite(M['caoutchouc'], a, b, yd + 0.004, yd + 0.008, c, d)
        def X(px): return xd0 + px / 1000
        def Z(py): return zd1 - py / 1000
        Gi.boite(M['plaque_porte'], cadre, X(45), X(365), yd - 0.0015, yd, Z(1292), Z(1222))
        for px in (52, 358): G.tour(M['inox'], (X(px), yd - 0.0015, Z(1257)), (0, -1, 0), [(0.003, 0), (0.0, 0.0015)], n=8)
        serrure(G, M, X(388), yd, Z(700))
        charnieres(G, M, xd0, yd, yf, (zd0 + 0.12, zd1 - 0.3))
        # dedans, derrière la vitre : le dévidoir rouge (son flasque, son moyeu, son axe dans le fond), le tuyau semi-rigide enroulé
        # en deux couches, son bout qui monte vers la lance en laiton, couchée sur son agrafe sous le plafond de l'armoire
        yi, zc = yf + 0.12, wz0 - 0.02
        G.tour(M['rouge'], (xm, yi + 0.026, zc), (0, 1, 0), [(0.0, 0), (0.185, 0), (0.185, 0.004), (0.0, 0.004)], n=48)      # le flasque
        G.tour(M['rouge'], (xm, yi - 0.026, zc), (0, 1, 0), [(0.0, 0), (0.06, 0), (0.06, 0.052), (0.0, 0.052)], n=32)        # le moyeu
        G.cyl(M['inox'], (xm, yi + 0.03, zc), (xm, yb - 0.02, zc), 0.016, 16)                                               # l'axe
        cl.RACINE[0] = racine
        for k, r in enumerate((0.073, 0.098, 0.123, 0.148, 0.172)):
            for j, yy in enumerate((yi + 0.0125, yi - 0.0125)):
                cl.anneau(f'armoire_C_spire_{k}_{j}', (xm, yy, zc), r, 0.0122, M['toile'], coll, n=72)
        zl = wz1 - 0.07                                                              # la lance, couchée sous le plafond
        cl.tube('armoire_C_tuyau', [(xm - 0.172 * math.cos(0.9), yi - 0.0125, zc + 0.172 * math.sin(0.9)), (xm - 0.125, yi - 0.03, zc + 0.19),
                                    (xm - 0.1, yi - 0.04, zl), (xm - 0.04, yi - 0.04, zl)], 0.0122, M['toile'], coll)
        G.tour(M['laiton'], (xm - 0.04, yi - 0.04, zl), (1, 0, 0),
               [(0.0, 0), (0.026, 0), (0.026, 0.03), (0.02, 0.035), (0.017, 0.05), (0.011, 0.18), (0.01, 0.2), (0.0, 0.2)], n=24)
        G.boite(M['inox'], xm + 0.06, xm + 0.075, yi - 0.042, yi - 0.038, zl + 0.0165, zd1 - 0.003)                         # l'agrafe
        # la lampe rouge, sur la face de la visière, à droite de la plaque
        lx, lz = x1 - 0.065, zt + 0.08
        G.tour(M['peinture'], (lx, ya, lz), (0, -1, 0), [(0.0, 0), (0.045, 0), (0.045, 0.012), (0.0, 0.012)], n=28)
        G.tour(M['lampe'], (lx, ya - 0.0135, lz), (0, -1, 0), [(0.036, 0), (0.035, 0.012), (0.03, 0.026), (0.02, 0.035), (0.0, 0.039)], n=28)

    G.objets(coll, f'armoire_{var}', parent=racine, biseau=0.0015)
    Gp.objets(coll, f'armoire_{var}_petit', parent=racine, biseau=0.0006)
    Gi.objets(coll, f'armoire_{var}_imprime', parent=racine)
    return racine

def arc(cx, cy, R, a0, a1, n):
    return [(cx + R * math.cos(a0 + (a1 - a0) * k / n), cy + R * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
