# La ville : le rendu 2D (la 3D au rendu dessiné ou peint), essai du 08/12/2026 pour les familles 1, 2, 3 et 5 de la recherche
# (ville/recherche/style-2d). Deux temps :
#   1. dans la scène : preparer() prépare les matériaux, et couches() écrit, à chaque rendu, toutes les couches dont un style a
#      besoin (la couleur propre et la couleur salie, la lumière, l'ombre du soleil, l'occlusion, les normales, la profondeur,
#      l'émission, l'identité des objets, deux bruits de pinceau posés sur les objets) en EXR ;
#   2. hors de la scène : ce fichier, lancé seul, lit ces couches et compose les styles avec numpy, sans refaire le rendu.
# usage : Blender -b --factory-startup -P metro-entree.py -- out=<dossier> vues=camera res=2944 couches=oui
#         Blender -b --factory-startup -P rendu_2d.py -- couches=<dossier>/couches/1-camera out=<dossier> [styles=1,2,3,5]
#                 [detail=x0,y0,x1,y1] [actuel=<le rendu habituel, au double>] [suite=oui : un dossier de couches par image]
# Rendus du 08/12 : ville/scenes/1-entree-du-metro/rendus/22-style-2d (detail=820,300,2120,1000).
import bpy, json, math, os, sys
import numpy as np
from mathutils import Vector

AOVS = (('propre', 'COLOR'), ('ident', 'VALUE'), ('metal', 'VALUE'), ('pinceau', 'VALUE'), ('tache', 'VALUE'), ('texte', 'VALUE'),
        ('abri', 'VALUE'), ('reel', 'VALUE'))                # abri : l'intérieur (la descente du métro), éclairé par ses lampes ;
                                                             # reel : l'intérieur éclairé par de vraies lampes (le quai : ses ombres)
PASSES = ('Image', 'DiffDir', 'DiffCol', 'GlossDir', 'GlossCol', 'Emit', 'Env', 'Shadow', 'AO', 'Normal', 'Position',
          'Depth', 'Transp', 'VolumeDir') + tuple(a for a, _ in AOVS)
FACULTATIVES = ('abri', 'reel', 'VolumeDir')          # (les couches plus anciennes ne les ont pas)

# ───────────────────────── 1. dans la scène ─────────────────────────
def _bsdf(m): return next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)

def _amont(sock, types):
    """Vrai si un nœud d'un de ces types alimente ce connecteur (en remontant les liens)."""
    vus, pile = set(), [sock]
    while pile:
        s = pile.pop()
        for l in s.links:
            n = l.from_node
            if n.name in vus: continue
            vus.add(n.name)
            if n.type in types: return True
            pile.extend(i for i in n.inputs if i.is_linked)
    return False

def _propre(sock):
    """La couleur sans la crasse : on remonte les mélanges de climatiseurs.materiau (facteur tiré d'un bruit) par leur entrée A."""
    while sock.is_linked:
        n = sock.links[0].from_node
        if n.type == 'MIX' and n.data_type == 'RGBA' and _amont(n.inputs['Factor'], {'TEX_NOISE'}):
            sock = n.inputs[6]
        else:
            return sock.links[0].from_socket
    return tuple(sock.default_value)

def _aov(nt, nom, src):
    o = nt.nodes.new('ShaderNodeOutputAOV'); o.aov_name = nom
    if isinstance(src, tuple): o.inputs['Color'].default_value = src
    elif isinstance(src, float): o.inputs['Value'].default_value = src
    elif src.type == 'VALUE' or src.type == 'FLOAT': nt.links.new(src, o.inputs['Value'])
    else: nt.links.new(src, o.inputs['Color'])
    return o

def _bruit(nt, tc, echelle, etire, detail=2.0, rugo=0.55):
    mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = etire
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = echelle
    nz.inputs['Detail'].default_value = detail; nz.inputs['Roughness'].default_value = rugo
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
    return nz.outputs['Fac']

def _decalque(o):
    return any(s.material and s.material.use_nodes and (_bsdf(s.material) is not None) and _bsdf(s.material).inputs['Alpha'].is_linked
               for s in o.material_slots)

def _indices(sc):
    """Un numéro par objet (pour tracer le contour de chaque objet) ; un décalque (le graffiti peint sur le mur) prend le numéro
    du mur qui le porte : la peinture n'a pas de contour."""
    objs = [o for o in sc.objects if o.type == 'MESH']
    for i, o in enumerate(objs): o.pass_index = i + 1
    dg = bpy.context.evaluated_depsgraph_get()
    for o in objs:
        if not _decalque(o) or not o.data.polygons: continue
        n = (o.matrix_world.to_3x3() @ o.data.polygons[0].normal).normalized()
        c = o.matrix_world @ (sum((Vector(v) for v in o.bound_box), Vector()) / 8)
        for d in (-n, n):
            ok, _, _, _, h, _ = sc.ray_cast(dg, c + d * 0.0002, d, distance=0.3)   # (posé à 1 mm du mur)
            if ok and h.original is not o: o.pass_index = h.original.pass_index; break

def preparer(sc):
    """Les matériaux pour le rendu 2D : plus de métal (le métal devient sa couleur), plus de relief de bosselage, le verre
    transmissif devient une vitre presque invisible ; chaque matériau écrit ses couches AOV."""
    vl = sc.view_layers[0]
    for p in ('use_pass_diffuse_direct', 'use_pass_diffuse_color', 'use_pass_glossy_direct', 'use_pass_glossy_color',
              'use_pass_emit', 'use_pass_environment', 'use_pass_shadow', 'use_pass_ambient_occlusion', 'use_pass_normal',
              'use_pass_position', 'use_pass_z'):
        setattr(vl, p, True)
    vl.eevee.use_pass_transparent = True
    vl.eevee.use_pass_volume_direct = True                      # la lumière de la brume (le quai, élément 6)
    for nom, t in AOVS:
        if nom not in vl.aovs: a = vl.aovs.add(); a.name = nom; a.type = t
    _indices(sc)
    for m in bpy.data.materials:
        if not m.use_nodes or not m.users: continue
        nt = m.node_tree; b = _bsdf(m)
        if b is None: continue
        texte = bool(m.get('texte', any(n.type == 'TEX_IMAGE' for n in nt.nodes)))   # une face imprimée : on la garde lisible
                                                                     # (texte = 0 : un modèle importé, ses textures sont sa matière)
        met = b.inputs['Metallic']
        metal = max([met.default_value] + [n.inputs['To Min'].default_value for n in nt.nodes
                                           if n.type == 'MAP_RANGE' and any(l.to_socket == met for o in n.outputs for l in o.links)])
        for l in list(met.links): nt.links.remove(l)
        met.default_value = 0.0
        for l in list(b.inputs['Normal'].links): nt.links.remove(l)
        vitre = b.inputs['Transmission Weight'].default_value > 0 or (b.inputs['Alpha'].default_value < 1 and not b.inputs['Alpha'].is_linked)
        if vitre:                                     # une vitre : fondue par-dessus, elle n'écrit pas dans les couches
            b.inputs['Transmission Weight'].default_value = 0.0                    # (on voit le plan, le distributeur derrière)
            b.inputs['Alpha'].default_value = min(b.inputs['Alpha'].default_value, 0.08)
            try: m.surface_render_method = 'BLENDED'
            except Exception: m.blend_method = 'BLEND'
        tc = nt.nodes.new('ShaderNodeTexCoord'); oi = nt.nodes.new('ShaderNodeObjectInfo')
        _aov(nt, 'propre', _propre(b.inputs['Base Color']))
        _aov(nt, 'ident', oi.outputs['Object Index'])
        _aov(nt, 'texte', 1.0 if texte else 0.0)
        _aov(nt, 'metal', float(metal))
        _aov(nt, 'pinceau', _bruit(nt, tc, 9.0, (1.0, 1.0, 5.0), 1.5))      # des touches étirées à l'horizontale
        _aov(nt, 'tache', _bruit(nt, tc, 1.6, (1.0, 1.0, 1.0), 3.0))        # de grandes taches, pour varier les aplats
        ab = nt.nodes.new('ShaderNodeAttribute'); ab.attribute_type = 'OBJECT'; ab.attribute_name = 'abri'
        _aov(nt, 'abri', ab.outputs['Fac'])                                  # la propriété « abri » de l'objet (0 dehors)
        rl = nt.nodes.new('ShaderNodeAttribute'); rl.attribute_type = 'OBJECT'; rl.attribute_name = 'reel'
        _aov(nt, 'reel', rl.outputs['Fac'])                                  # la propriété « reel » : éclairé par de vraies lampes

def couches(sc, dossier):
    """Branche une sortie EXR par couche dans le compositeur ; le prochain rendu les écrit dans ce dossier."""
    sc.use_nodes = True; t = sc.node_tree
    rl = next((n for n in t.nodes if n.type == 'R_LAYERS'), None) or t.nodes.new('CompositorNodeRLayers')
    fo = next((n for n in t.nodes if n.type == 'OUTPUT_FILE'), None)
    if fo is None:
        fo = t.nodes.new('CompositorNodeOutputFile')
        fo.format.file_format = 'OPEN_EXR'; fo.format.color_depth = '32'; fo.format.exr_codec = 'ZIP'
        fo.file_slots.clear()
        for p in PASSES:
            if p not in rl.outputs: continue
            fo.file_slots.new(p); t.links.new(rl.outputs[p], fo.inputs[p])
    fo.base_path = dossier.rstrip('/') + '/'
    soleil = next(o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN')   # le style a besoin du soleil
    d = soleil.matrix_world.to_quaternion() @ Vector((0, 0, -1))                              # (sa direction, sa couleur)
    os.makedirs(dossier, exist_ok=True)
    bpy.context.view_layer.update(); cam = sc.camera                            # et la caméra, à jour (pour le ciel peint)
    with open(os.path.join(dossier, 'soleil.json'), 'w') as f:
        json.dump({'direction': list(d), 'couleur': list(soleil.data.color), 'energie': soleil.data.energy,
                   'camera': {'matrice': [list(r) for r in cam.matrix_world], 'focale': cam.data.lens,
                              'capteur': cam.data.sensor_width, 'decalage': [cam.data.shift_x, cam.data.shift_y]},
                   # l'abri (la descente) : ses lampes (des segments lumineux) et où il commence
                   'lampes': json.loads(sc.get('lampes_abri', '[]')), 'abri_rampe': list(sc.get('abri_rampe', [0.0, 0.0])),
                   # la pénombre, par tronçons le long de y (le quai : plus sombre et plus froide que la descente)
                   'ambiants': json.loads(sc.get('abri_ambiants', '[]')), 'gain_reel': sc.get('abri_gain_reel', 1.0), 'pied_reel': sc.get('abri_pied_reel', 0.08),
                   'brume': json.loads(sc.get('brume_anime', 'null'))}, f)          # la brume du quai (élément 6)

# ───────────────────────── 2. les styles ─────────────────────────
def lire(dossier, nom):
    f = next(x for x in os.listdir(dossier) if x.startswith(nom) and x[len(nom):len(nom) + 1].isdigit() and x.endswith('.exr'))
    im = bpy.data.images.load(os.path.join(dossier, f)); im.colorspace_settings.name = 'Non-Color'
    w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
    return a.reshape(h, w, 4)[::-1]                              # en haut l'image du haut

def ecrire(rgb, chemin):
    h, w, _ = rgb.shape
    im = bpy.data.images.new('sortie', w, h, alpha=False); im.colorspace_settings.name = 'sRGB'
    px = np.ones((h, w, 4), np.float32); px[..., :3] = np.clip(rgb, 0, 1)
    im.pixels.foreach_set(px[::-1].ravel()); im.filepath_raw = chemin; im.file_format = 'PNG'; im.save()
    bpy.data.images.remove(im)

# ── outils d'image (numpy seul : le Python de Blender n'a ni scipy ni PIL) ──
def srgb(x):
    x = np.clip(x, 0, None)
    return np.where(x <= 0.0031308, 12.92 * x, 1.055 * np.power(x, 1 / 2.4) - 0.055).astype(np.float32)

def lum(x): return x[..., 0] * 0.2126 + x[..., 1] * 0.7152 + x[..., 2] * 0.0722

def lisse(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def mel(a, b, t):
    if np.ndim(t) == 2 and (np.ndim(a) in (1, 3) or np.ndim(b) in (1, 3)): t = t[..., None]   # un masque pour des couleurs
    return a + (b - a) * t

def dec(a, dy, dx):
    """L'image décalée de (dy, dx) pixels ; les bords sont répétés."""
    h, w = a.shape[:2]
    return a[np.clip(np.arange(h) - dy, 0, h - 1)][:, np.clip(np.arange(w) - dx, 0, w - 1)]

def _boite(a, r, axe):
    pad = [(0, 0)] * a.ndim; pad[axe] = (r + 1, r)
    c = np.cumsum(np.pad(a, pad, mode='edge'), axis=axe, dtype=np.float64)
    hi = [slice(None)] * a.ndim; lo = [slice(None)] * a.ndim
    hi[axe] = slice(2 * r + 1, 2 * r + 1 + a.shape[axe]); lo[axe] = slice(0, a.shape[axe])
    return ((c[tuple(hi)] - c[tuple(lo)]) / (2 * r + 1)).astype(np.float32)

def flou(a, r):
    """Un flou proche d'une gaussienne : trois passes de boîte."""
    r = int(r)
    if r < 1: return a
    for _ in range(3): a = _boite(_boite(a, r, 0), r, 1)
    return a

def dilate(m, r):
    o = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            if (dy or dx) and dx * dx + dy * dy <= r * r + r: o = np.maximum(o, dec(m, dy, dx))
    return o

def erode(m, r): return -dilate(-m, r)

def reduire(a):
    """De la double taille à la taille finale : la moyenne de 2 × 2 pixels lisse les traits."""
    h, w = a.shape[0] // 2 * 2, a.shape[1] // 2 * 2; a = a[:h, :w]
    return a.reshape(h // 2, 2, w // 2, 2, *a.shape[2:]).mean((1, 3))

def saturer(c, k):
    g = lum(c)[..., None]; return g + (c - g) * k

def grille(h, w, pas, angle):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); a = math.radians(angle)
    return (x * math.cos(a) + y * math.sin(a)) / pas, (-x * math.sin(a) + y * math.cos(a)) / pas

def trame(sombre, pas, angle=45.0):
    """Les points d'une trame d'imprimerie : leur surface suit le sombre (0 à 1) ; bord doux d'un pixel."""
    u, v = grille(*sombre.shape, pas, angle)
    d = np.sqrt((u - np.round(u)) ** 2 + (v - np.round(v)) ** 2)
    r = np.sqrt(np.clip(sombre, 0, 1)) * 0.6
    return np.clip((r - d) * pas + 0.5, 0, 1)

def hachures(sombre, pas, angle):
    u, _ = grille(*sombre.shape, pas, angle); f = np.abs(u - np.round(u))
    return np.clip((np.clip(sombre, 0, 1) * 0.42 - f) * pas + 0.5, 0, 1)

def kuwahara(img, r):
    """Le filtre de Kuwahara : chaque pixel prend la moyenne du quart de fenêtre le plus uni. Les aplats se forment, les bords
    restent nets : la touche d'une peinture."""
    h, w = img.shape[:2]; n = (r + 1) ** 2
    def somme(a):
        p = np.pad(a, ((0, r), (0, r)) + ((0, 0),) * (a.ndim - 2), mode='edge')
        c = np.pad(np.cumsum(np.cumsum(p, 0, dtype=np.float64), 1, dtype=np.float64), ((1, 0), (1, 0)) + ((0, 0),) * (a.ndim - 2))
        return (c[r + 1:r + 1 + h, r + 1:r + 1 + w] - c[:h, r + 1:r + 1 + w] - c[r + 1:r + 1 + h, :w] + c[:h, :w]).astype(np.float32)
    L = lum(img); S, S1, S2 = somme(img), somme(L), somme(L * L)
    best, bvar = None, None
    for dy, dx in ((r, r), (r, 0), (0, r), (0, 0)):
        m = dec(S, dy, dx) / n; m1 = dec(S1, dy, dx) / n; var = dec(S2, dy, dx) / n - m1 * m1
        if best is None: best, bvar = m, var
        else:
            k = var < bvar; best = np.where(k[..., None], m, best); bvar = np.where(k, var, bvar)
    return best

# ── les couches d'une vue, et ce qu'on en tire ──
class Vue:
    def __init__(self, D):
        c = {p: lire(D, p) for p in PASSES if p not in FACULTATIVES}
        sol = json.load(open(os.path.join(D, 'soleil.json')))
        try: self.abri = lire(D, 'abri')[..., 0]                                # (les couches d'avant le 09/12 n'en ont pas)
        except StopIteration: self.abri = None
        try: self.reel = lire(D, 'reel')[..., 0]                                # (les couches d'avant le 10/12 n'en ont pas)
        except StopIteration: self.reel = None
        self.brume = sol.get('brume')
        try: self.vol = lire(D, 'VolumeDir')[..., :3] if self.brume else None   # (la lumière de la brume)
        except StopIteration: self.vol = None
        self.cam_pos = np.array(sol['camera']['matrice'], np.float32)[:3, 3] if 'camera' in sol else None
        self.gain_reel = sol.get('gain_reel', 1.0); self.pied_reel = sol.get('pied_reel', 0.08)
        self.pos = c['Position'][..., :3]
        self.lampes = sol.get('lampes', []); self.abri_rampe = sol.get('abri_rampe', [0.0, 0.0])
        self.ambiants = sol.get('ambiants', [])
        self.h, self.w = c['Depth'].shape[:2]
        self.N = c['Normal'][..., :3]; self.Z = c['Depth'][..., 0]
        self.fond = (self.Z > 250)                                               # le ciel, le bout du couloir
        Ld = -np.array(sol['direction'], np.float32)
        self.ndl = np.clip(np.sum(self.N * Ld, -1), 0, 1)
        self.V = c['Shadow'][..., 0]
        self.K = self.ndl * self.V                                              # le soleil direct
        self.AO = c['AO'][..., 0]
        self.P = srgb(c['propre'][..., :3])                                     # la couleur propre, à l'affichage
        self.S = srgb(c['DiffCol'][..., :3])                                    # la couleur salie
        self.S_lin = c['DiffCol'][..., :3]
        lp, ls = lum(self.P), lum(self.S)
        self.sale = np.clip((lp - ls) / np.maximum(lp, 0.06), 0, 1)              # la crasse, de 0 à 1
        E = c['Emit'][..., :3]; self.E = E; self.wE = lisse(0.04, 0.3, lum(E))   # ce qui éclaire
        self.spec = lum(c['GlossDir'][..., :3] * c['GlossCol'][..., :3])
        self.T = lum(c['Transp'][..., :3])
        self.ID = c['ident'][..., 0]; self.metal = c['metal'][..., 0]; self.texte = c['texte'][..., 0]
        self.pinceau = c['pinceau'][..., 0]; self.tache = c['tache'][..., 0]
        self.diff = c['DiffDir'][..., :3]
        self.vers_soleil = Ld / np.linalg.norm(Ld)
        self.dir = directions(sol['camera'], self.w, self.h) if 'camera' in sol else None

    def aretes(self, s_z=0.02, s_n=0.25, objets=True):
        """Les arêtes : ruptures de profondeur (le laplacien de 1/z, nul sur un plan), plis des normales, bords des objets."""
        winv = 1.0 / np.maximum(self.Z, 1e-3); e = np.zeros_like(winv)
        for dy, dx in ((0, 1), (1, 0)):
            lap = np.abs(dec(winv, dy, dx) + dec(winv, -dy, -dx) - 2 * winv) / winv
            e = np.maximum(e, np.clip((lap - s_z) / s_z, 0, 1))
            cr = 1 - np.sum(self.N * dec(self.N, dy, dx), -1)
            e = np.maximum(e, np.clip((cr - s_n) / s_n, 0, 1) * (~self.fond))
            if objets: e = np.maximum(e, (np.abs(self.ID - dec(self.ID, dy, dx)) > 0.5).astype(np.float32))
        return e

    def trait(self, e, rayons=(3, 2, 1), distances=(4.5, 9.0)):
        """L'épaisseur du trait selon la distance : plus épais au premier plan."""
        zn = erode(self.Z, 2)
        r0, r1, r2 = (dilate(e, r) for r in rayons)
        return np.where(zn < distances[0], r0, np.where(zn < distances[1], r1, r2))

def couleur(*c): return np.array(c, np.float32)

def directions(cam, w, h):
    """La direction (dans le monde) que regarde chaque pixel, d'après la caméra (capteur ajusté en largeur)."""
    M = np.array(cam['matrice'], np.float32)[:3, :3]; f, S = cam['focale'], cam['capteur']; sx, sy = cam['decalage']
    x = ((np.arange(w, dtype=np.float32) + 0.5) / w - 0.5 + sx) * S
    y = ((0.5 - (np.arange(h, dtype=np.float32) + 0.5) / h) * h / w + sy) * S
    X, Y = np.meshgrid(x, y)
    d = np.stack([X, Y, np.full_like(X, -f)], -1) @ M.T
    return d / np.linalg.norm(d, axis=-1, keepdims=True)

_TABLES = {}
def bruit_valeur(u, v, graine):
    """Un bruit de valeurs lissé, à deux dimensions (une table de 256 × 256 répétée)."""
    if graine not in _TABLES: _TABLES[graine] = np.random.default_rng(graine).random((256, 256)).astype(np.float32)
    T = _TABLES[graine]; i, j = np.floor(u), np.floor(v); fu, fv = u - i, v - j
    i = i.astype(np.int64) & 255; j = j.astype(np.int64) & 255; i1, j1 = (i + 1) & 255, (j + 1) & 255
    fu = fu * fu * (3 - 2 * fu); fv = fv * fv * (3 - 2 * fv)
    a, b, c, d = T[i, j], T[i1, j], T[i, j1], T[i1, j1]
    return a + (b - a) * fu + (c - a) * fv + (a - b - c + d) * fu * fv

def fbm(u, v, octaves=5, graine=11):
    s, amp, tot = 0.0, 0.5, 0.0
    for o in range(octaves):
        s = s + amp * bruit_valeur(u * 2 ** o + 17.3 * o, v * 2 ** o - 9.1 * o, graine + o); tot += amp; amp *= 0.5
    return s / tot

def ciel(v):
    """Le ciel peint de fin d'après-midi : un dégradé du blanc chaud de l'horizon au bleu franc du zénith, la lueur du soleil
    bas, des cumulus éclairés par le côté (crème au soleil, lavande à l'ombre). Calculé d'après la direction de chaque pixel :
    il reste fixe quand la caméra avance. Rend la couleur, et le poids du ciel (nul sous l'horizon : le bout du couloir)."""
    d = v.dir; el = np.degrees(np.arcsin(np.clip(d[..., 2], -1, 1)))
    c = mel(couleur(0.99, 0.91, 0.82), couleur(0.70, 0.83, 0.98), lisse(0, 16, el))
    c = mel(c, couleur(0.30, 0.53, 0.92), lisse(12, 75, el))
    s = v.vers_soleil
    lueur_s = lisse(0.55, 1.0, np.sum(d * s, -1)) ** 2
    c = c + lueur_s[..., None] * couleur(0.35, 0.18, 0.02)
    dz = np.maximum(d[..., 2], 0.04)                                           # les nuages : une couche plane, vue en perspective
    u, w_ = d[..., 0] / dz * 0.55, d[..., 1] / dz * 0.55
    wu, wv = fbm(u * 0.5 + 3.1, w_ * 0.5, 3, 31), fbm(u * 0.5, w_ * 0.5 - 7.7, 3, 41)   # (déformées, pour des formes rondes)
    u, w_ = u + 1.2 * wu, w_ + 1.2 * wv
    dens = fbm(u, w_, 5, 11)
    s2 = s[:2] / max(np.linalg.norm(s[:2]), 1e-6)
    dens_s = fbm(u + s2[0] * 0.09, w_ + s2[1] * 0.09, 5, 11)                    # plus clair du côté du soleil
    eclaire = np.clip((dens - dens_s) * 9 + 0.45, 0, 1)
    couv = lisse(0.53, 0.60, dens) * lisse(7, 22, el)
    nuage = mel(couleur(0.80, 0.79, 0.93), couleur(1.0, 0.93, 0.80), eclaire)
    nuage = mel(nuage, nuage * couleur(0.93, 0.92, 0.98), lisse(0.62, 0.8, dens))   # le cœur un peu plus sombre
    c = mel(c, nuage, couv)
    return c, lisse(3, 9, el)

def ambiance(v, ciel, rebond, k_ao=0.3):
    """La lumière de l'ombre : le ciel sur ce qui regarde en haut, le rebond chaud du trottoir sur ce qui regarde en bas,
    l'occlusion dans les recoins."""
    s = (0.5 + 0.5 * v.N[..., 2])[..., None]
    ao = lisse(0.25, 0.95, v.AO)[..., None]
    return (rebond + (ciel - rebond) * s) * (1 - k_ao + k_ao * ao)

def abri(v, a, c, sol, ambiant=(0.11, 0.14, 0.26), chaud=(1.0, 0.95, 0.86)):
    """L'intérieur (la descente du métro) : le ciel n'y entre pas. Une pénombre bleu nuit, et la lumière de ses lampes, calculée
    pour chaque point d'après sa position et sa normale (des segments lumineux, sans ombre portée : le couloir est simple).
    Fondu à l'entrée sur abri_rampe (en y) ; le soleil qui y entre garde sa place."""
    if v.abri is None or (not v.lampes and v.reel is None): return c
    y0, y1 = v.abri_rampe
    k = np.clip(v.abri, 0, 1) * (lisse(y0, y1, v.pos[..., 1]) if y1 > y0 else 1.0) * (1 - sol)
    idx = np.nonzero(k > 0.005)
    if not idx[0].size: return c
    p = v.pos[idx]; n = v.N[idx]; E = np.zeros(p.shape[0], np.float32); E3 = np.zeros(p.shape, np.float32)
    for lampe in v.lampes:                                       # (a, b, normale, force, couleur[, propre]) : une lampe « propre »
        a_, b_, nl, force, coul = lampe[:5]                       # garde sa couleur (le quai, froid) ; les autres prennent le chaud
        propre = len(lampe) > 5 and lampe[5]
        a_, b_, nl = np.array(a_, np.float32), np.array(b_, np.float32), np.array(nl, np.float32)
        m = max(2, int(np.linalg.norm(b_ - a_) / 0.25) + 1)
        e = np.zeros(p.shape[0], np.float32)
        for t in np.linspace(0, 1, m):
            s_ = a_ + (b_ - a_) * t; d = s_ - p; d2 = np.sum(d * d, -1); dl = d / np.sqrt(d2)[..., None]
            lob = 0.25 + 0.75 * np.clip(-np.sum(dl * nl, -1), 0, 1)                    # la réglette éclaire surtout vers le bas
            e += force / m * np.clip(np.sum(n * dl, -1), 0, 1) * lob / (d2 + 0.25)
        if propre: E3 += e[..., None] * couleur(*coul)
        else: E += e
    E = 2.0 * E / (1 + 0.5 * E)                                                        # (les abords des lampes ne brûlent pas)
    E3 = 2.0 * E3 / (1 + 0.5 * E3)
    ao = lisse(0.25, 0.95, v.AO[idx])[..., None]
    if v.ambiants:                                               # la pénombre selon y (des paliers, fondus de l'un à l'autre)
        ys_ = [y for y, _ in v.ambiants]
        amb = np.stack([np.interp(p[:, 1], ys_, [c_[i] for _, c_ in v.ambiants]) for i in range(3)], -1).astype(np.float32)
    else:
        amb = couleur(*ambiant)
    lumiere = E[..., None] * couleur(*chaud) + E3
    if v.reel is not None:                                       # les vraies lampes (le quai) : leur lumière directe, avec ses ombres
        r = np.clip(v.reel[idx], 0, 1)[..., None]                # (la passe DiffDir d'EEVEE est la lumière reçue, sans la couleur
        irr = v.diff[idx] * v.gain_reel                          #  du matériau : vérifié le 09/12, un carreau blanc et le pied noir
                                                                 #  voisin reçoivent la même)
        irr = np.maximum(irr, 0)                                 # (la couleur a est à l'affichage : la lumière aussi, sinon les
        irr = np.power(irr, 1 / 2.2) * irr / (irr + v.pied_reel)  #  sols sombres, très éclairés, remontent au niveau des murs
        irr = 2.0 * irr / (1 + 0.5 * irr)                        #  blancs ; un pied de courbe garde le noir où la lumière manque)
        lumiere = lumiere * (1 - r) + irr * r
    dedans = a[idx] * (amb * (0.55 + 0.45 * ao) + lumiere)
    c = c.copy(); c[idx] = mel(c[idx], dedans, k[idx][..., None])
    return c

def brume(v, c):
    """La brume du quai (élément 6, quai_lumiere.py) : le lointain qui se perd dans un voile (selon la distance à la caméra), la
    lumière que la brume reçoit des lampes (la passe VolumeDir d'EEVEE, avec ses ombres), posée en écran ; un vignetage."""
    b = v.brume
    if not b: return c
    dist = np.linalg.norm(v.pos - v.cam_pos, axis=-1) if v.cam_pos is not None else v.Z
    dist = np.where(v.fond, 200.0, dist)
    T = np.exp(-dist / b['portee'])[..., None]
    c = c * T + couleur(*b['voile']) * (1 - T)
    if v.vol is not None:
        L = 1 - np.exp(-np.maximum(v.vol, 0) * b['k_vol'])                      # (linéaire : la brume ne se voit qu'aux lampes ;
        c = 1 - (1 - np.clip(c, 0, 1)) * (1 - np.clip(L, 0, 1))                  #  les abords des lampes ne brûlent pas)
    if b.get('vignette'):
        y, x = np.mgrid[0:v.h, 0:v.w].astype(np.float32)
        r = ((x / v.w - 0.5) / 0.5) ** 2 * 0.65 + ((y / v.h - 0.5) / 0.5) ** 2 * 0.35
        c = c * (1 - b['vignette'] * lisse(0.25, 1.1, r))[..., None]
    return c

def lueur(v, r, k):
    """Le halo des caissons lumineux et des écrans."""
    return flou(srgb(v.E * 0.5) * v.wE[..., None], r) * k

def couchant(v, k):
    """Le soleil bas hors du cadre, à droite : une montée de chaleur vers le haut à droite de l'image."""
    y, x = np.mgrid[0:v.h, 0:v.w].astype(np.float32)
    g = np.clip(x / v.w, 0, 1) ** 2 * np.clip(1 - y / v.h, 0, 1) ** 1.5
    return g[..., None] * couleur(1.0, 0.55, 0.2) * k

def fond_et_verre(v, c, fond, verre, k_verre):
    c = np.where(v.fond[..., None], fond, c)                                   # le bout du couloir, éclairé
    return mel(c, verre, np.clip(v.T * 2.5, 0, k_verre))                        # les volets de verre des portiques

# ── 1. l'animé en 3D : le dessin du décor garde sa matière (taches, usure, comme peintes), la lumière est nette et chaude,
#      les ombres sont d'un bleu lavande qui s'éclaircit vers le ciel ; les lumières rayonnent ──
def style_1(v):
    a = mel(v.P, v.S, 0.55)                                                    # la matière gardée, adoucie
    a = mel(a, flou(a, 2), 0.5)                                                 # (le grain du bruit devient une tache)
    sol = lisse(0.05, 0.10, v.K)
    if v.reel is not None: sol = sol * (1 - np.clip(v.reel, 0, 1))              # (sous terre, pas de soleil : ses lampes)
    clair = couleur(1.02, 0.86, 0.64) * (1.06 + 0.16 * v.ndl)[..., None]
    ombre = ambiance(v, couleur(0.66, 0.74, 0.98), couleur(0.76, 0.62, 0.62), k_ao=0.38)
    c = a * mel(ombre, clair, sol)
    c = abri(v, a, c, sol)                                                      # l'intérieur de la descente, à ses lampes
    c += lisse(0.25, 0.45, v.spec)[..., None] * 0.28 * couleur(1.0, 0.97, 0.9)   # les reflets en formes
    c += flou(sol[..., None] * a * couleur(1.0, 0.7, 0.4), 10) * 0.12           # la lumière qui bave un peu sur l'ombre
    c = mel(c, v.P * 1.06 + 0.03, v.wE)                                        # les écrans, les caissons lumineux
    c += lueur(v, 14, 0.35)
    fond = couleur(0.88, 0.95, 1.0)                                             # le bout du couloir, éclairé
    if v.dir is not None: ciel_c, poids = ciel(v); fond = mel(fond, ciel_c, poids)   # et le ciel peint au-dessus de l'horizon
    c = fond_et_verre(v, c, fond, couleur(0.84, 0.93, 1.0), 0.45)
    t = v.trait(v.aretes(s_z=0.04, s_n=0.5, objets=False), (1, 1, 1))
    c = mel(c, c * couleur(0.55, 0.55, 0.72), t * 0.55)                         # un liseré plus sombre, de la couleur de l'objet
    c = brume(v, c)                                                             # (le quai : sa brume, élément 6)
    g = couchant(v, 0.12)
    if v.reel is not None: g = g * (1 - flou(np.clip(v.reel, 0, 1), 8))[..., None]   # (sous terre, aux vraies lampes : pas de couchant)
    c += g
    return saturer(c, 1.16)

# ── 2. le cel-shading franc : trois tons nets, un trait d'encre ──
def style_2(v):
    g = (flou(v.sale, 2) > 0.18) * 0.2                                         # la crasse en aplats
    a = v.P * (1 - g[..., None] * couleur(0.85, 1.0, 1.2))
    sol = flou(v.K, 2) > 0.08                                                  # (le bord du soleil lissé avant d'être tranché)
    prof = flou(v.AO, 2) < 0.55
    ton = np.where(sol[..., None], couleur(1.0, 0.87, 0.68) * 1.16,
                   np.where(prof[..., None], couleur(0.50, 0.51, 0.70), couleur(0.70, 0.73, 0.90)))
    c = a * ton
    c = np.where((v.spec > 0.45)[..., None], c * 0.4 + 0.6, c)                 # les reflets francs
    c = mel(c, v.P * 1.05 + 0.03, (v.wE > 0.5).astype(np.float32))
    c = fond_et_verre(v, c, couleur(0.86, 0.93, 0.98), couleur(0.82, 0.91, 1.0), 0.4)
    t = v.trait(v.aretes()) * (1 - v.wE)                                       # pas d'encre sur les petites lumières
    c = mel(c, couleur(0.08, 0.07, 0.14), t)
    return saturer(c, 1.18)

# ── 3. la BD imprimée, comme dans les films « Spider-Verse » : la matière reste, mais l'ombre est imprimée (une trame de
#      points dans les dégradés, quelques hachures au fond des creux), un trait fin choisi, des ombres roses et violettes,
#      et les couleurs qui se décalent hors du plan net, comme une impression mal calée ──
def style_3(v, net=None, pas=11.0):
    net = net or float(np.median(v.Z[v.h // 3:2 * v.h // 3, v.w // 3:2 * v.w // 3]))   # le plan net : ce que la caméra regarde
    a = mel(v.P, v.S, 0.6)
    sol = lisse(0.06, 0.11, v.K)
    ombre = ambiance(v, couleur(0.66, 0.66, 0.98), couleur(0.86, 0.58, 0.72), k_ao=0.3)
    clair = couleur(1.06, 0.86, 0.66) * (1.08 + 0.1 * v.ndl)[..., None]
    c = a * mel(ombre, clair, sol)
    garde = 1 - 0.9 * flou(dilate(v.texte, 2), 1)                                # pas de trame sur ce qui est imprimé
    recoin = 1 - lisse(0.3, 0.95, v.AO)
    s_bas = lisse(0.5, 0.0, 0.5 + 0.5 * v.N[..., 2])                             # ce qui regarde vers le bas
    d_ombre = (1 - sol) * (0.18 + 0.55 * recoin + 0.3 * s_bas) * garde            # la trame de l'ombre, plus serrée aux recoins
    c = mel(c, c * couleur(0.62, 0.52, 0.86), trame(d_ombre, pas, 45.0) * 0.85)
    d_clair = sol * lisse(0.5, 0.1, v.ndl) * 0.3 * garde                          # au bord de la lumière, des points chauds
    c = mel(c, c * couleur(1.0, 0.66, 0.46), trame(d_clair, pas, 15.0) * 0.65)
    hach = hachures(lisse(0.6, 0.95, recoin) * (1 - sol) * garde, 9.0, 35.0)      # quelques hachures au fond des creux
    c = mel(c, couleur(0.16, 0.08, 0.22), hach * 0.6)
    c = mel(c, v.P * 1.06 + 0.03, v.wE)
    c += lueur(v, 12, 0.3)
    c = fond_et_verre(v, c, couleur(1.0, 0.9, 0.86), couleur(0.86, 0.9, 1.0), 0.45)
    e_sil = v.aretes(s_z=0.02, s_n=9.0, objets=True)                           # le trait : les silhouettes, fin
    t = v.trait(e_sil, (2, 1, 1), (5.0, 9.0)) * (1 - v.wE)
    c = mel(c, c * couleur(0.22, 0.14, 0.3), t * 0.85)
    c = saturer(c, 1.28)
    off = np.clip(np.abs(1 / np.maximum(v.Z, 0.5) - 1 / net) * 90 - 0.5, 0, 8).astype(np.int32)   # hors du plan net,
    ys, xs = np.mgrid[0:v.h, 0:v.w]                                                                  # les couleurs se décalent
    c = np.stack([c[ys, np.clip(xs + off, 0, v.w - 1), 0], c[..., 1], c[ys, np.clip(xs - off, 0, v.w - 1), 2]], -1)
    rng = np.random.default_rng(3)
    papier = 1 - 0.04 * flou(rng.random((v.h, v.w), np.float32), 1)
    return c * papier[..., None] * couleur(1.0, 0.985, 0.96)

# ── 5. le peint : une lumière haute et chaude, des ombres bleu ciel, la couleur qui varie d'une touche à l'autre, des aplats
#      posés au pinceau, des bords tremblés ; les fils et les arêtes repris au trait sombre ; les faces imprimées lisibles ──
def style_5(v):
    a = mel(v.P, v.S, 0.35)
    a = a * (1 + (v.tache - 0.45)[..., None] * couleur(0.30, 0.18, 0.02))       # une teinte qui bouge d'une touche à l'autre
    dy = ((v.pinceau - 0.45) * 6).astype(np.int32); dx = ((v.tache - 0.45) * 6).astype(np.int32)    # un décalage accroché
    ys, xs = np.mgrid[0:v.h, 0:v.w]; yd, xd = np.clip(ys + dy, 0, v.h - 1), np.clip(xs + dx, 0, v.w - 1)  # aux objets
    sol = lisse(0.04, 0.12, v.K[yd, xd])                                         # le bord de l'ombre posé en touches
    clair = couleur(1.08, 0.94, 0.70) * (1.10 + 0.16 * v.ndl)[..., None]
    ombre = ambiance(v, couleur(0.66, 0.78, 0.98), couleur(0.88, 0.72, 0.64), k_ao=0.45)
    c = a * mel(ombre, clair, sol)
    c *= (0.92 + 0.16 * lisse(0.25, 0.65, v.pinceau))[..., None]                 # la trace du pinceau
    c = mel(c, v.P * 1.06 + 0.03, v.wE)
    c += lueur(v, 16, 0.4)
    c = fond_et_verre(v, c, couleur(0.95, 0.96, 0.99), couleur(0.86, 0.94, 1.0), 0.4)
    texte = flou(dilate(np.maximum(v.texte, v.wE), 3), 2)[..., None]             # (les faces imprimées, les petites lumières)
    c = mel(c[yd, xd], c, texte)                                                # des bords tremblés
    c = mel(kuwahara(kuwahara(c, 7), 3), c, texte)                              # les aplats ; les faces imprimées restent lisibles
    t = v.trait(v.aretes(s_z=0.03, s_n=0.5), (2, 1, 1)) * lisse(0.25, 0.55, v.pinceau)   # le trait repris, cassé
    t = t[yd, xd]
    c = mel(c, c * couleur(0.38, 0.36, 0.5), t * 0.6)
    c += couchant(v, 0.12)
    rng = np.random.default_rng(5)
    toile = 0.96 + 0.08 * flou(rng.random((v.h, v.w), np.float32), 1)
    return saturer(c, 1.18) * toile[..., None]

STYLES = {'1': ('anime', style_1), '2': ('cel', style_2), '3': ('bd', style_3), '5': ('peint', style_5)}

def lire_png(chemin):
    im = bpy.data.images.load(chemin); w, h = im.size
    a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
    return a.reshape(h, w, 4)[::-1, :, :3]

if __name__ == '__main__':
    # couches=<dossier des couches d'une vue> out=<dossier> [styles=1,2,3,5] [detail=x0,y0,x1,y1 (en pixels du double)]
    # [actuel=<le rendu habituel de la vue, au double>] : écrit <n>-<style>-<vue>.png à la taille finale, et le détail à 1:1
    ARGS = dict(a.split('=', 1) for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
    D = ARGS['couches']; OUT = ARGS.get('out', D); vue = os.path.basename(D.rstrip('/')).split('-', 1)[-1]
    os.makedirs(OUT, exist_ok=True)
    box = [int(x) for x in ARGS['detail'].split(',')] if 'detail' in ARGS else None
    def sortir(c, nom):
        ecrire(reduire(c), os.path.join(OUT, f'{nom}-{vue}.png'))
        if box: ecrire(c[box[1]:box[3], box[0]:box[2]], os.path.join(OUT, f'{nom}-detail.png'))
        print('écrit', nom)
    if 'actuel' in ARGS: sortir(lire_png(ARGS['actuel']), '0-actuel')
    if ARGS.get('suite') == 'oui':                                    # une suite d'images : un dossier de couches par image
        for img in sorted(x for x in os.listdir(D) if os.path.isdir(os.path.join(D, x))):
            v = Vue(os.path.join(D, img))
            for k in ARGS.get('styles', '1').split(','):
                nom, f = STYLES[k]; ecrire(reduire(f(v)), os.path.join(OUT, f'{k}-{nom}-{img}.png'))
            print('image', img)
    else:
        v = Vue(D)
        for k in ARGS.get('styles', '1,2,3,5').split(','):
            nom, f = STYLES[k]; sortir(f(v), f'{k}-{nom}')
