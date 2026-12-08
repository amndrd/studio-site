# La ville, le kit : les barrières piétonnes du trottoir (scène 1, l'entrée du métro), en trois variantes.
# Dans la référence : deux barrières en tube gris clair, à 1 m environ derrière la bordure. Celle de gauche, devant le distributeur,
# entre par le bord gauche de l'image ; celle de droite commence à côté du poteau électrique et sort par le bord droit. Une main
# courante à hauteur d'œil (1 m au-dessus du trottoir), qui se courbe pour descendre en poteau au bout ; des barreaux verticaux
# tous les 15 cm environ.
#   A  comme la référence : un cadre en tube d'acier galvanisé peint gris clair (Ø 42,7 mm), cintré aux deux bouts, des poteaux
#      tous les 2 m, une lisse basse, des barreaux ronds (Ø 21,7 mm) tous les 15 cm ; les poteaux sont scellés dans le trottoir.
#   B  la barrière verte des trottoirs de Tokyo : plus basse (0,8 m), deux arcs par travée qui montent du poteau vers la main
#      courante, des barreaux au milieu, la plaque de l'arrondissement (inventé) accrochée à la main courante.
#   C  la glissière en tubes blancs (une « garde-pipe ») : des poteaux de Ø 60,5 mm à chapeau, trois tubes horizontaux côté
#      route sur des pattes boulonnées, cintrés vers le poteau au bout ; le poteau du bout porte des bandes rouges et blanches
#      réfléchissantes et un catadioptre orange.
# usage : barriere.barriere('A', coll, x0=-7.4, x1=-3.88, y=8.1, z_sol=0.15, nom='gauche', bout='x1')
# Retenu le 08/12 : A, le tube gris clair et ses barreaux (le défaut de la scène, pour les deux barrières) ; B et C restent
# dans le kit.
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import climatiseurs as cl          # le matériau sali, les tubes
from armoire import G4             # les boîtes, les cylindres, les anneaux, les tours

TEXTURES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'barriere')

def mat_plaque(var, face):
    nom = f'ba_{var}_{face}'
    if nom in cl.M: return cl.M[nom]
    m = cl.materiau(nom, (0.8, 0.8, 0.78), 0.35, sale=((0.45, 0.44, 0.4), 0.35))
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES, var, f'{face}.png'), check_existing=True)
    im.interpolation = 'Cubic'
    hs = nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = 1.2
    nt.links.new(im.outputs['Color'], hs.inputs['Color'])
    mix = [n for n in nt.nodes if n.type == 'MIX' and n.data_type == 'RGBA' and not n.inputs[6].is_linked]
    nt.links.new(hs.outputs['Color'], mix[0].inputs[6] if mix else b.inputs['Base Color'])
    return m

def plaque_uv(nom, mat, x0, x1, y, z0, z1, ep, coll, parent):
    """Une plaque mince tournée vers −y, l'image entière sur sa face."""
    import bmesh
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap')
    V = {(i, j, k): bm.verts.new((x, yy, z)) for i, x in enumerate((x0, x1)) for j, yy in enumerate((y - ep, y)) for k, z in enumerate((z0, z1))}
    quads = (((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), ((1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)), ((0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)),
             ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)), ((0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0)), ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)))
    for q in quads:
        f = bm.faces.new([V[t] for t in q])
        for l in f.loops:
            co = l.vert.co
            l[uv].uv = ((co.x - x0) / (x1 - x0), (co.z - z0) / (z1 - z0)) if q is quads[0] else (0.995, 0.995)
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(nom, me); coll.objects.link(o); me.materials.append(mat); o.parent = parent
    b = o.modifiers.new('biseau', 'BEVEL'); b.width = 0.002; b.segments = 2; b.limit_method = 'ANGLE'
    return o

def mats(var):
    mt = cl.materiau
    M = dict(scellement=mt('ba_scellement', (0.16, 0.155, 0.145), 0.9, sale=((0.07, 0.065, 0.06), 0.5)),
             boulon=mt('ba_boulon', (0.42, 0.42, 0.41), 0.4, 0.9, rouille=((0.12, 0.06, 0.03), 0.3)))
    if var == 'A':
        M['tube'] = mt('ba_A_tube', (0.4, 0.42, 0.43), 0.42, 0.1, sale=((0.22, 0.22, 0.21), 0.45), coulures=0.35, rouille=((0.11, 0.06, 0.03), -0.4))
    elif var == 'B':
        M['tube'] = mt('ba_B_tube', (0.018, 0.075, 0.042), 0.38, 0.05, sale=((0.03, 0.045, 0.035), 0.45), coulures=0.3, rouille=((0.1, 0.05, 0.025), -0.4))
        M['pince'] = mt('ba_B_pince', (0.4, 0.4, 0.39), 0.35, 0.95, sale=((0.2, 0.19, 0.17), 0.4))
    else:
        M['tube'] = mt('ba_C_tube', (0.68, 0.69, 0.67), 0.4, 0.05, sale=((0.36, 0.35, 0.32), 0.5), coulures=0.5, rouille=((0.12, 0.065, 0.03), -0.35))
        M['rouge'] = mt('ba_C_rouge', (0.55, 0.03, 0.025), 0.3, sale=((0.3, 0.05, 0.04), 0.3))
        M['blanc'] = mt('ba_C_blanc', (0.8, 0.8, 0.78), 0.3, sale=((0.45, 0.44, 0.4), 0.3))
        M['orange'] = mt('ba_C_orange', (0.9, 0.3, 0.02), 0.2, emit=0.4)
    return M

def arc_xz(cx, y, cz, R, a0, a1, n=10):
    return [(cx + R * math.cos(a0 + (a1 - a0) * k / n), y, cz + R * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]

def cadre(nom, M, coll, x0, x1, y, zbas, zh, r, R=0.12):
    """La main courante cintrée aux deux bouts, qui descend en poteau (scellé sous le trottoir)."""
    pts = [(x0, y, zbas)] + arc_xz(x0 + R, y, zh - R, R, math.pi, math.pi / 2) + arc_xz(x1 - R, y, zh - R, R, math.pi / 2, 0) + [(x1, y, zbas)]
    cl.tube(nom, pts, r, M['tube'], coll, lisse=False, res=4)

def scellements(G, M, xs, y, zs, r):
    for x in xs:
        G.anneau(M['scellement'], (x, y, zs), (0, 0, 1), r, r + 0.028, 0.0, 0.016, n=24, r_out2=r + 0.012)

def travees(x0, x1, pas=2.0):
    n = max(1, round((x1 - x0) / pas)); return [x0 + k * (x1 - x0) / n for k in range(n + 1)]

def barreaux(G, m, xa, xb, y, z0, z1, r, pas=0.15, garde=0.075):
    n = max(1, round((xb - xa) / pas)); p = (xb - xa) / n
    for k in range(1, n):
        x = xa + k * p
        if x - xa >= garde and xb - x >= garde: G.cyl(m, (x, y, z0), (x, y, z1), r, 10)

def barriere(var, coll, x0=-7.4, x1=-3.88, y=8.1, z_sol=0.15, nom='gauche', bout='x1'):
    """bout : le bout que l'on voit (la plaque de B est dans sa travée)."""
    M = mats(var); G = G4(); Gp = G4()
    racine = bpy.data.objects.new(f'barriere_{nom}_{var}', None); coll.objects.link(racine)
    cl.RACINE[0] = racine
    zs = z_sol; enfoui = zs - 0.06
    if var == 'A':
        rc, zh = 0.02135, zs + 0.979
        cadre(f'barriere_{nom}_A_cadre', M, coll, x0, x1, y, enfoui, zh, rc)
        xs = travees(x0, x1)
        for x in xs[1:-1]: G.cyl(M['tube'], (x, y, enfoui), (x, y, zh), rc, 16)                 # les poteaux, soudés sous la main courante
        zb = zs + 0.12
        G.cyl(M['tube'], (x0, y, zb), (x1, y, zb), 0.017, 14)                                     # la lisse basse
        for a, b in zip(xs, xs[1:]): barreaux(Gp, M['tube'], a, b, y, zb, zh, 0.01085)
        scellements(Gp, M, xs, y, zs, rc)
    elif var == 'B':
        rc, zh, zl = 0.0243, zs + 0.80, zs + 0.30
        cadre(f'barriere_{nom}_B_cadre', M, coll, x0, x1, y, enfoui, zh, rc)
        xs = travees(x0, x1)
        for x in xs[1:-1]: G.cyl(M['tube'], (x, y, enfoui), (x, y, zh), rc, 16)
        zb = zs + 0.12
        G.cyl(M['tube'], (x0, y, zb), (x1, y, zb), 0.017, 14)
        for k, (a, b) in enumerate(zip(xs, xs[1:])):
            for xp, s in ((a, 1), (b, -1)):                                                       # les deux arcs de la travée
                pts = [(xp + s * (rc * 0.6 + 0.40 * math.sin(t)), y, zl + (zh - zl) * (1 - math.cos(t)))
                       for t in (math.pi / 2 * i / 14 for i in range(15))]
                cl.tube(f'barriere_{nom}_B_arc_{k}_{s}', pts, 0.0136, M['tube'], coll, lisse=False, res=3)
            barreaux(Gp, M['tube'], a + 0.42, b - 0.42, y, zb, zh, 0.011)
        scellements(Gp, M, xs, y, zs, rc)
        # la plaque de l'arrondissement, dans la travée du bout cintré (x1), accrochée à la main courante par deux pinces
        a, b = (xs[-2], xs[-1]) if bout == 'x1' else (xs[0], xs[1]); xm = (a + b) / 2 + (-0.05 if bout == 'x1' else 0.05)
        pz1 = zh - rc - 0.012; pz0 = pz1 - 0.18; py = y - 0.028
        plaque_uv(f'barriere_{nom}_B_plaque', mat_plaque('B', 'plaque'), xm - 0.225, xm + 0.225, py, pz0, pz1, 0.003, coll, racine)
        for x in (xm - 0.17, xm + 0.17):
            Gp.boite(M['pince'], x - 0.012, x + 0.012, py - 0.0045, py - 0.003, pz1 - 0.03, zh)        # la patte, devant
            Gp.anneau(M['pince'], (x - 0.012, y, zh), (1, 0, 0), rc, rc + 0.003, 0.0, 0.024, n=20)     # le collier autour du tube
            Gp.boite(M['pince'], x - 0.012, x + 0.012, py - 0.003, y - rc - 0.0005, zh - 0.004, zh + 0.004)
            Gp.cyl(M['boulon'], (x, py - 0.0045, pz1 - 0.015), (x, py - 0.009, pz1 - 0.015), 0.006, 6)
    else:
        rp, rt = 0.03025, 0.0243
        zt = zs + 0.80; yp = y - rp - rt - 0.004                                                 # les tubes, côté route
        xs = travees(x0, x1)
        for x in xs:
            G.cyl(M['tube'], (x, y, enfoui), (x, y, zt), rp, 20)
            G.tour(M['tube'], (x, y, zt), (0, 0, 1), [(0.0, 0), (rp + 0.002, 0), (rp + 0.002, 0.008), (0.024, 0.02), (0.012, 0.026), (0.0, 0.028)], n=24)
        R = y - yp
        for k, z in enumerate((zs + 0.30, zs + 0.50, zs + 0.70)):
            pts = [(x0 + R + R * math.cos(math.pi + math.pi / 2 * i / 8), y + R * math.sin(math.pi + math.pi / 2 * i / 8), z) for i in range(9)]
            pts += [(x1 - R + R * math.cos(-math.pi / 2 + math.pi / 2 * i / 8), y + R * math.sin(-math.pi / 2 + math.pi / 2 * i / 8), z) for i in range(9)]
            cl.tube(f'barriere_{nom}_C_tube_{k}', pts, rt, M['tube'], coll, lisse=False, res=4)
            for x in xs[1:-1]:                                                                    # les pattes boulonnées
                Gp.boite(M['tube'], x - 0.035, x + 0.035, yp + rt, y - rp + 0.004, z - 0.03, z + 0.03)
                for dx in (-0.026, 0.026):
                    Gp.cyl(M['boulon'], (x + dx, yp + rt, z + 0.022), (x + dx, yp + rt - 0.006, z + 0.022), 0.006, 6)
        scellements(Gp, M, xs, y, zs, rp)
        for xb in (x0, x1):                                                                       # les bouts : les bandes, le catadioptre
            for j in range(4):
                Gp.anneau(M['rouge' if j % 2 == 0 else 'blanc'], (xb, y, zs + 0.30 + 0.1 * j + (0.0243 if j == 0 else 0)), (0, 0, 1),
                          rp, rp + 0.0006, 0.0, 0.1 - (0.0243 if j == 0 else 0), n=28)
            G.boite(M['boulon'], xb - 0.008, xb + 0.008, y - rp - 0.03, y - rp + 0.002, zt - 0.06, zt - 0.045)
            G.tour(M['orange'], (xb, y - rp - 0.03, zt - 0.02), (0, -1, 0), [(0.0, 0), (0.05, 0), (0.05, 0.006), (0.042, 0.012), (0.0, 0.012)], n=28)
            G.boite(M['boulon'], xb - 0.006, xb + 0.006, y - rp - 0.03, y - rp - 0.027, zt - 0.045, zt - 0.03)
    G.objets(coll, f'barriere_{nom}_{var}', parent=racine, biseau=0.0012)
    Gp.objets(coll, f'barriere_{nom}_{var}_petit', parent=racine, biseau=0.0005)
    return racine
