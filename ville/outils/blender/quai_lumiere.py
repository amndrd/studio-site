# La ville, le kit : la brume et la lumière du quai (scène 5, référence 16, élément 6 ; recherche :
# ville/scenes/5-quai-du-metro/recherche/6-brume-et-lumiere). Ce qui est construit garde sa place : ce module règle les lampes
# (leur teinte, leur force, celles qui sont mortes ou qui faiblissent), la pénombre, et pose la brume :
#   - dans la scène, un volume (Principled Volume, un peu de bruit pour qu'elle ne soit pas égale) qui remplit le quai, la voie et
#     l'escalier derrière la grille ; EEVEE calcule la lumière qu'elle reçoit des lampes, avec leurs ombres (les raies derrière
#     la grille, l'ombre des piliers) : la passe VolumeDir ;
#   - dans le rendu animé (rendu_2d.brume, réglé par sc['brume_anime']) : cette lumière posée en écran, le lointain qui se perd
#     dans un voile, un vignetage.
#   A  comme la référence, la poussière : des tubes froids, un peu verts ; les caissons plus faibles ; un tube mort sur la
#      poutre, une lampe de caisson morte (au-dessus du nom de la station) ; une pénombre profonde ; une brume de poussière
#      inégale, des halos autour des tubes, le fond qui se voile ; un vignetage marqué.
#   B  Tokyo, le dernier train : des LED blanches, nettes, toutes allumées, plus fortes ; une brume à peine là ; le quai propre,
#      la nuit tient au noir de la voie.
#   C  Hong Kong, la moiteur : des tubes chauds, un tube qui faiblit, une lampe de caisson morte ; les lampes du tunnel plus
#      orangées ; une brume humide épaisse, de grands halos, un lointain qui disparaît vite.
# RETENUE le 12/12 : A (« je choisis la A »), par défaut dans metro-entree.py (sauf quai=gris).
# usage : quai.quai(..., lumiere='A'|'B'|'C') (metro-entree.py lumiere=) ; rien de changé sans lui.
# Rendus du 12/12 : ville/scenes/5-quai-du-metro/rendus/7-brume-et-lumiere (vues quai_reference, quai_arrivee, quai_fond) ;
# un rendu prend 2 min 40 par vue à 1472 px (les volumes et leurs ombres).
import bpy, json, math
from mathutils import Vector

LUMIERES = ('A', 'B', 'C')
# morts / faibles : les lampes en y, comptées depuis le mur du fond (YE − d), sur la poutre (tube) ou dans les caissons
VARIANTES = dict(
    A=dict(tube=((0.86, 0.97, 0.95), 45.0), caisson=((0.88, 0.96, 0.95), 45.0), voie=((0.86, 0.97, 0.95), 60.0), tunnel=None,
           morts=dict(tube=(8.6,), caisson=(11.4,)), faibles=dict(), penombre=(0.040, 0.055, 0.062), pied=0.26,
           volume=dict(densite=0.024, couleur=(0.90, 0.95, 0.93), aniso=0.50, bruit=0.55, echelle=0.35),
           anime=dict(k_vol=2.0, portee=90.0, voile=(0.06, 0.08, 0.085), vignette=0.40)),
    B=dict(tube=((0.93, 0.97, 1.00), 55.0), caisson=((0.93, 0.97, 1.00), 75.0), voie=((0.93, 0.97, 1.00), 80.0), tunnel=None,
           morts=dict(), faibles=dict(), penombre=(0.060, 0.080, 0.100), pied=0.20,
           volume=dict(densite=0.006, couleur=(0.92, 0.96, 1.00), aniso=0.30, bruit=0.0, echelle=0.35),
           anime=dict(k_vol=2.5, portee=160.0, voile=(0.10, 0.12, 0.15), vignette=0.14)),
    C=dict(tube=((1.00, 0.93, 0.80), 45.0), caisson=((1.00, 0.89, 0.72), 48.0), voie=((1.00, 0.92, 0.78), 70.0),
           tunnel=((1.00, 0.68, 0.38), 11.0),
           morts=dict(caisson=(4.6,)), faibles=dict(tube=(5.2,)), penombre=(0.065, 0.056, 0.042), pied=0.24,
           volume=dict(densite=0.045, couleur=(1.00, 0.97, 0.92), aniso=0.65, bruit=0.60, echelle=0.50),
           anime=dict(k_vol=1.6, portee=45.0, voile=(0.10, 0.09, 0.075), vignette=0.30)),
)

def _materiau_eteint(nom, couleur):
    m = bpy.data.materials.get(nom)
    if m: return m
    m = bpy.data.materials.new(nom); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*couleur, 1); b.inputs['Roughness'].default_value = 0.35
    return m

def _teinter(nom_mat, couleur, facteur=None):
    """La teinte d'un matériau émissif (les tubes, les diffuseurs) ; sa force multipliée par facteur."""
    m = bpy.data.materials.get(nom_mat)
    if m is None: return
    b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if b is None: return
    b.inputs['Base Color'].default_value = (*couleur, 1); b.inputs['Emission Color'].default_value = (*couleur, 1)
    if facteur is not None: b.inputs['Emission Strength'].default_value *= facteur

def _repeindre(coll, centre, demi, mats, mat_neuf):
    """Les faces des matériaux mats dont le centre tombe dans la boîte (centre ± demi) prennent mat_neuf (un tube éteint)."""
    noms = {m for m in mats}
    for o in coll.all_objects:
        if o.type != 'MESH': continue
        me = o.data; idx = [i for i, m in enumerate(me.materials) if m and m.name in noms]
        if not idx: continue
        M = o.matrix_world; touche = []
        for p in me.polygons:
            if p.material_index in idx:
                c = M @ p.center
                if all(abs(c[i] - centre[i]) <= demi[i] for i in range(3)): touche.append(p)
        if not touche: continue
        if mat_neuf.name not in [m.name for m in me.materials if m]: me.materials.append(mat_neuf)
        k = [m.name if m else '' for m in me.materials].index(mat_neuf.name)
        for p in touche: p.material_index = k

def _plus_proche(lampes, y):
    return min(lampes, key=lambda o: abs(o.location.y - y)) if lampes else None

def lumiere(var, coll, g):
    import quai
    v = VARIANTES[var]; sc = bpy.context.scene
    Y_FIN, Z, XF, YE, ZR = g['Y_FIN'], g['Z'], g['XF'], g['YE'], g['ZR']
    lampes = [o for o in coll.all_objects if o.type == 'LIGHT']
    tubes = [o for o in lampes if o.name.startswith(('quai_tube_', 'quai_ligne_'))]
    caissons = [o for o in lampes if o.name.startswith('quai_caisson_')]
    # les teintes et les forces
    for groupe, cle in ((tubes, 'tube'), (caissons, 'caisson'), ([o for o in lampes if o.name.startswith('quai_voie_')], 'voie')):
        coul, force = v[cle]
        for o in groupe: o.data.color = coul; o.data.energy = force
    _teinter('quai_tube', v['tube'][0]); _teinter('quai_lampe', v['tube'][0]); _teinter('quai_diffuseur', v['caisson'][0])
    _teinter('quai_v_reglette', v['voie'][0])
    if v['tunnel']:
        coul, force = v['tunnel']
        for o in lampes:
            if o.name.startswith('quai_tunnel_'): o.data.color = coul; o.data.energy = force
        _teinter('quai_v_lampe_tunnel', coul)
    # les lampes mortes (la lumière ôtée, le tube ou le diffuseur éteint) et celles qui faiblissent
    eteint = _materiau_eteint('quai_tube_eteint', (0.62, 0.64, 0.63))
    faible = bpy.data.materials.get('quai_tube_faible')
    if faible is None and bpy.data.materials.get('quai_tube'):
        faible = bpy.data.materials['quai_tube'].copy(); faible.name = 'quai_tube_faible'
        _teinter('quai_tube_faible', tuple(0.85 * c for c in v['tube'][0]), 0.25)
    for cle, groupe, mats, demi in (('tube', tubes, ('quai_tube', 'quai_lampe'), (0.10, 0.66, 0.08)),
                                    ('caisson', caissons, ('quai_diffuseur', 'quai_lampe'), (0.18, 0.66, 0.06))):
        for d in v['morts'].get(cle, ()):
            o = _plus_proche(groupe, YE - d)
            if o is None: continue
            _repeindre(coll, o.location, demi, mats, eteint); groupe.remove(o); bpy.data.objects.remove(o)
        for d in v['faibles'].get(cle, ()):
            o = _plus_proche(groupe, YE - d)
            if o is None or faible is None: continue
            _repeindre(coll, o.location, demi, mats, faible); o.data.energy *= 0.28
    # la pénombre et le pied de la courbe (rendu_2d.abri) : le quai, après la descente
    sc['abri_pied_reel'] = v['pied']
    sc['abri_ambiants'] = json.dumps([[Y_FIN - 3.0, [0.11, 0.14, 0.26]], [Y_FIN + 4.0, list(v['penombre'])]])
    # la brume : un volume sur le quai, la voie, l'escalier derrière la grille
    b = v['volume']
    m = bpy.data.materials.new(f'quai_brume_{var}'); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != 'OUTPUT_MATERIAL': nt.nodes.remove(n)
    sortie = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL')
    pv = nt.nodes.new('ShaderNodeVolumePrincipled')
    pv.inputs['Color'].default_value = (*b['couleur'], 1); pv.inputs['Anisotropy'].default_value = b['aniso']
    if b['bruit'] > 0:                                            # inégale : des nappes plus épaisses, d'autres plus claires
        tc = nt.nodes.new('ShaderNodeTexCoord'); bt = nt.nodes.new('ShaderNodeTexNoise')
        bt.inputs['Scale'].default_value = b['echelle']; bt.inputs['Detail'].default_value = 3.0
        nt.links.new(tc.outputs['Object'], bt.inputs['Vector'])
        mr = nt.nodes.new('ShaderNodeMapRange')
        mr.inputs['From Min'].default_value = 0.30; mr.inputs['From Max'].default_value = 0.70
        mr.inputs['To Min'].default_value = b['densite'] * (1 - b['bruit']); mr.inputs['To Max'].default_value = b['densite'] * (1 + b['bruit'])
        nt.links.new(bt.outputs['Fac'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], pv.inputs['Density'])
    else: pv.inputs['Density'].default_value = b['densite']
    nt.links.new(pv.outputs['Volume'], sortie.inputs['Volume'])
    x0, x1, y0, y1, z0, z1 = quai.XG - 0.30, XF + 0.30, Y_FIN - 2.0, YE + 8.0, ZR - 0.80, Z + quai.H_PLAFOND + 0.30
    me = bpy.data.meshes.new('quai_brume')
    me.from_pydata([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [],
                   [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    me.materials.append(m)
    o = bpy.data.objects.new('quai_brume', me); coll.objects.link(o); o.hide_render = True    # (sous_terre l'allume)
    try:
        e = sc.eevee; e.use_volumetric_shadows = True; e.volumetric_shadow_samples = 16
        e.volumetric_tile_size = '4'; e.volumetric_samples = 64; e.volumetric_start = 0.1; e.volumetric_end = 100.0
    except Exception as err: print('(réglages du volume)', err)
    sc['brume_anime'] = json.dumps(v['anime'])
    return o
