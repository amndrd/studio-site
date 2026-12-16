# La ville, le kit : la rame du quai (scène 5, élément 7). Deux voitures de 15,2 m (33,4 m de quai) : la voiture de métro
# coréenne du « Subway » de Sketchfab (Monokuma_, CC BY), préparée par prepare_coreen.py (élargie à 3,13 m, une travée en moins,
# la cloison du bout reculée pour faire la cabine, ses faces rangées par classe). Ici :
#   l'avant      le nez (0,45 m) et la face avant, à nous, dans le dessin de la cabine de la station de Sketchfab (PropShop™) :
#                un bandeau noir vitré qui tourne sur les angles, la vitre du conducteur, celle de gauche, la porte de secours au
#                milieu (celle des métros de Tokyo), la girouette au-dessus, les phares et les feux en bas, la bande de la ligne ;
#   la cabine    le pupitre (ses deux écrans, le manipulateur, le frein), le siège, le store baissé, le plafond, la porte vitrée
#                de la cloison (la porte de l'intercirculation d'origine) ;
#   le dessous   la jupe sous la caisse, les bogies à nos rails (1,435 m, des roues de 86 cm, les frotteurs du troisième rail),
#                les coffres, le chasse-pierres, l'attelage, l'anti-chevauchement ; le soufflet autour de l'intercirculation ;
#   la lumière   les rampes du plafond (celles du modèle) et leurs lampes, ce qui sort par les vitres, les phares (de vraies
#                lampes dans la brume), les feux rouges de queue ;
#   les faces    la girouette (Kazemori), celles des flancs, l'insigne, les numéros (7101 et 7102) ; dedans, toute la
#                signalétique du modèle redessinée (quai_rame_faces.py : en anglais, la ligne Hotaru, nos marques).
# Les livrées, dehors et dedans d'un même dessin :
#   A  le modèle : la peinture gris argent, les portes noires, un filet vert de la ligne ; dedans les murs ivoire, les sièges
#      ivoire à coussins verts, la place rose, la cloison vert sombre ;
#   B  Tokyo : l'inox brossé, portes comprises, la bande verte sous les vitres et un filet au-dessus ; dedans le blanc, les
#      coussins verts, les places prioritaires bleues, la cloison grise, un plancher beige ;
#   C  Hong Kong : l'inox, une bande rouge bordée de blanc, les portes peintes du vert de la ligne ; dedans les sièges d'inox,
#      les places rouges, la cloison verte, le plancher sombre bordé de jaune.
# Les intérieurs (interieur=, 16/12, d'après l'image d'un métro ancien donnée par l'utilisateur), à la place de celui de la
# livrée : la voussure des affiches à part, les portes et la cloison en inox brossé, la lumière chaude, les cadres des murs
# garnis d'affiches ; A, D, E, F patinés (la crasse, un morpion gravé, un tag, des autocollants) :
#   A  comme l'image : les murs ocre moutarde, la voussure kaki, les banquettes bordeaux ;
#   B  Tokyo : la même palette, neuve, les coques crème, les coussins rouges, les places moutarde ;
#   C  Hong Kong : la voussure et les coques d'inox, les coussins rouges, le plancher bordé de jaune ;
#   D  la ligne : les murs vert jade, les banquettes moutarde, les affiches de la ligne Hotaru ;
#   E  la nuit : les murs bleu pétrole, les banquettes orange brûlé, la lumière ambrée et basse, les affiches de la nuit ;
#   F  le studio : les murs en stratifié noyer, les banquettes vert mousse, une affiche par projet du studio.
# Le repère d'une voiture : x en travers (0 au milieu), y le long (0 au nez), z au-dessus du quai. La rame va vers −y (vers
# l'escalier) : la voiture de tête a son nez vers −y, la seconde est retournée.
# usage : import quai_rame ; quai_rame.rame('A'|'B'|'C', coll, g, nez=ARRET, interieur=None|'A'…'F') ; quai_rame.placer(nez)
import bpy, bmesh, math, os, json
from mathutils import Vector, Matrix
import climatiseurs as cl, armoire as ar
from armoire import G4

D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'modeles', 'sketchfab', '29-metro-coreen'))
BLEND = os.path.join(D, 'voiture_coreen.blend'); MESURES = os.path.join(D, 'voiture_coreen.json')
TEXTURES = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'quai_rame'))
RAMES = ('A', 'B', 'C')
ARRET = 2.5                       # à l'arrêt : le nez à 2,5 m du bout du quai, côté escalier (la queue au bout du quai, 33,4 m)
RAIL = -1.10                      # le haut du rail, sous le quai (quai.QUAI_RAIL)
R_ROUE = 0.43
JUPE = -0.20                      # le bas de la caisse (la jupe), sous le plancher
CASSE = 1.00                      # la face avant est droite jusque-là, puis penche
RECUL = 0.14                      # de combien elle penche, au toit
RC = 0.16                         # le rayon des angles de la face avant
VERT = (0.027, 0.258, 0.155)      # le vert de la ligne Hotaru (#2E8B6E)
INOX = (0.60, 0.62, 0.64)
FROID = (0.90, 0.96, 1.00)        # les rampes de l'intérieur

def mt(nom, couleur, rough=0.5, metal=0.0, emit=0.0, sale=None, coulures=0.0):
    return cl.materiau('rame_' + nom, couleur, rough, metal, emit, sale=sale, coulures=coulures)

def livree(nom, base, bandes, rough=0.32, metal=0.75, sale=None, coulures=0.0):
    """La caisse : la couleur de fond, et des bandes (z0, z1, couleur) le long de la caisse, peintes par la hauteur (le repère de
    l'objet, celui de la voiture) ; la crasse par-dessus."""
    m = mt(nom, base, rough, metal, sale=sale, coulures=coulures)
    if not bandes or m.get('bandes'): return m
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    premier = [n for n in nt.nodes if n.type == 'MIX' and n.data_type == 'RGBA' and not n.inputs[6].is_linked]
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    rgb = nt.nodes.new('ShaderNodeRGB'); rgb.outputs[0].default_value = (*base, 1); src = rgb.outputs[0]
    for z0, z1, c in bandes:
        a = nt.nodes.new('ShaderNodeMath'); a.operation = 'GREATER_THAN'; nt.links.new(sp.outputs['Z'], a.inputs[0]); a.inputs[1].default_value = z0
        bb = nt.nodes.new('ShaderNodeMath'); bb.operation = 'LESS_THAN'; nt.links.new(sp.outputs['Z'], bb.inputs[0]); bb.inputs[1].default_value = z1
        f = nt.nodes.new('ShaderNodeMath'); f.operation = 'MULTIPLY'; nt.links.new(a.outputs[0], f.inputs[0]); nt.links.new(bb.outputs[0], f.inputs[1])
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(f.outputs[0], mx.inputs['Factor'])
        nt.links.new(src, mx.inputs[6]); mx.inputs[7].default_value = (*c, 1); src = mx.outputs[2]
    nt.links.new(src, premier[0].inputs[6] if premier else b.inputs['Base Color'])
    m['bandes'] = 1; return m

def imp(dossier, face, couleur, emit=0.0, rough=0.4):
    avant, ar.TEXTURES = ar.TEXTURES, TEXTURES
    try: return ar.imprime(f'rame_{dossier}_{face}', dossier, face, couleur, rough, 0.0, emit=emit)
    finally: ar.TEXTURES = avant

def decal(dossier, face, rough=0.4):
    """Une décalcomanie : l'image seule, son fond transparent (l'insigne, les numéros peints sur la caisse)."""
    nom = f'rame_{dossier}_{face}_decal'
    if nom in bpy.data.materials: return bpy.data.materials[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = rough
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES, dossier, f'{face}.png'), check_existing=True)
    im.extension = 'CLIP'; im.interpolation = 'Cubic'
    nt.links.new(im.outputs['Color'], b.inputs['Base Color']); nt.links.new(im.outputs['Alpha'], b.inputs['Alpha'])
    try: m.surface_render_method = 'DITHERED'
    except Exception: m.blend_method = 'HASHED'
    return m

def verre(nom, teinte, alpha, rough=0.04):
    """Un verre mince, à peine teinté, qui reflète (le verre épais et réfractant d'un modèle cache ce qu'il y a derrière)."""
    m = mt(nom, teinte, rough)
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Alpha'].default_value = alpha
    try: m.surface_render_method = 'BLENDED'
    except Exception: m.blend_method = 'BLEND'
    return m

# les plaques imprimées du modèle (quai_rame_faces.py) : la classe → l'image, et si elle s'allume
PLAQUES = {'t_pub1': 'pub1', 't_pub2': 'pub2', 't_pub3': 'pub3', 't_pub4': 'pub4', 't_ecran1': ('ecran1', 1.6), 't_ecran2': ('ecran2', 1.6),
           't_bandeau': ('bandeau', 2.5), 't_camera': 'camera', 't_passage': 'passage', 't_interphone': 'interphone',
           't_secours': 'secours', 't_extincteur': 'extincteur', 't_doigts': 'doigts', 't_appui': 'appui', 't_prioritaire': 'prioritaire',
           't_places': 'places', 't_sos': 'sos', 't_fauteuil': 'fauteuil', 't_clim': ('clim', 1.2), 't_attention': 'attention'}

# les intérieurs d'après l'image donnée par l'utilisateur le 16/12 (une voiture ancienne : les murs ocre moutarde, la voussure
# kaki des affiches, les banquettes rouges, les portes d'inox brossé, une lumière chaude) ; chaque surface : (couleur, rugosité,
# métal, crasse)
BROSSE = (0.55, 0.54, 0.52)
INTERIEURS = {
    'A': dict(  # comme l'image : patinée, la lumière chaude, l'usure (un morpion gravé, un tag, des autocollants)
        mur=((0.55, 0.27, 0.045), 0.55, 0.0, ((0.22, 0.11, 0.03), 0.35)), voussure=((0.40, 0.34, 0.21), 0.55, 0.0, ((0.22, 0.18, 0.11), 0.3)),
        plafond=((0.60, 0.58, 0.52), 0.6, 0.0, None), cloison=(BROSSE, 0.34, 0.85, ((0.20, 0.17, 0.13), 0.4)),
        porte_int=(BROSSE, 0.34, 0.85, ((0.20, 0.17, 0.13), 0.45)), coque=((0.085, 0.010, 0.008), 0.5, 0.0, None),
        coussin=((0.13, 0.012, 0.010), 0.7, 0.0, ((0.06, 0.008, 0.006), 0.3)), prioritaire=((0.22, 0.05, 0.012), 0.7, 0.0, None),
        sol=((0.055, 0.048, 0.042), 0.75, 0.0, ((0.03, 0.025, 0.02), 0.4)), sol_bord=((0.11, 0.09, 0.07), 0.75, 0.0, None),
        poignee=((0.03, 0.025, 0.022), 0.5, 0.0, None), lumiere=(1.0, 0.84, 0.64), force=0.65, usure=True),
    'B': dict(  # Tokyo : la même palette, neuve et nette ; les murs moutarde pâle, les banquettes de moquette rouge
        mur=((0.62, 0.47, 0.24), 0.5, 0.0, None), voussure=((0.66, 0.62, 0.52), 0.5, 0.0, None), plafond=((0.80, 0.79, 0.76), 0.55, 0.0, None),
        cloison=((0.56, 0.48, 0.34), 0.45, 0.0, None), porte_int=(BROSSE, 0.28, 0.85, None), coque=((0.56, 0.50, 0.42), 0.45, 0.0, None),
        coussin=((0.16, 0.016, 0.012), 0.9, 0.0, None), prioritaire=((0.42, 0.20, 0.025), 0.9, 0.0, None),
        sol=((0.28, 0.24, 0.19), 0.7, 0.0, None), sol_bord=((0.16, 0.13, 0.10), 0.7, 0.0, None),
        poignee=((0.75, 0.70, 0.60), 0.45, 0.0, None), lumiere=(1.0, 0.93, 0.84), force=0.85, usure=False),
    'C': dict(  # Hong Kong : plus de métal, la voussure et les coques d'inox, les coussins rouges, le plancher bordé de jaune
        mur=((0.66, 0.42, 0.10), 0.5, 0.0, ((0.30, 0.20, 0.07), 0.2)), voussure=(BROSSE, 0.32, 0.85, None),
        plafond=((0.78, 0.78, 0.77), 0.55, 0.0, None), cloison=(BROSSE, 0.32, 0.85, None), porte_int=(BROSSE, 0.32, 0.85, None),
        coque=(INOX, 0.25, 0.9, None), coussin=((0.15, 0.015, 0.012), 0.8, 0.0, None), prioritaire=((0.22, 0.05, 0.012), 0.8, 0.0, None),
        sol=((0.10, 0.10, 0.105), 0.7, 0.0, ((0.05, 0.05, 0.05), 0.3)), sol_bord=((0.55, 0.42, 0.06), 0.6, 0.0, None),
        poignee=((0.15, 0.015, 0.012), 0.45, 0.0, None), lumiere=(1.0, 0.95, 0.88), force=0.9, usure=False),
    # d'autres thèmes, dans le style de A (patinés, la lumière chaude, l'usure), d'autres couleurs et d'autres affiches
    'D': dict(  # la ligne Hotaru : les murs vert jade, les banquettes moutarde, les affiches de la ligne
        mur=((0.13, 0.26, 0.17), 0.55, 0.0, ((0.06, 0.11, 0.07), 0.35)), voussure=((0.55, 0.50, 0.38), 0.55, 0.0, ((0.28, 0.24, 0.16), 0.3)),
        plafond=((0.62, 0.60, 0.53), 0.6, 0.0, None), cloison=(BROSSE, 0.34, 0.85, ((0.20, 0.17, 0.13), 0.4)),
        porte_int=(BROSSE, 0.34, 0.85, ((0.20, 0.17, 0.13), 0.45)), coque=((0.22, 0.12, 0.012), 0.5, 0.0, None),
        coussin=((0.38, 0.21, 0.02), 0.75, 0.0, ((0.16, 0.09, 0.01), 0.3)), prioritaire=((0.20, 0.03, 0.012), 0.75, 0.0, None),
        sol=((0.05, 0.06, 0.05), 0.75, 0.0, ((0.025, 0.03, 0.025), 0.4)), sol_bord=((0.10, 0.11, 0.09), 0.75, 0.0, None),
        poignee=((0.03, 0.025, 0.022), 0.5, 0.0, None), lumiere=(1.0, 0.90, 0.75), force=0.7, usure=True,
        affiches=('d_carte', 'affiche5', 'pub3', 'd_ecart', 'pub2', 'pub1'), pubs=('d_carte', 'pub3', 'affiche5', 'pub2')),
    'E': dict(  # la nuit : les murs bleu pétrole, les banquettes orange brûlé, la lumière ambrée et basse, la ville la nuit
        mur=((0.025, 0.085, 0.10), 0.5, 0.0, ((0.012, 0.04, 0.05), 0.35)), voussure=((0.30, 0.28, 0.22), 0.55, 0.0, ((0.15, 0.14, 0.11), 0.3)),
        plafond=((0.50, 0.48, 0.43), 0.6, 0.0, None), cloison=(BROSSE, 0.34, 0.85, ((0.20, 0.17, 0.13), 0.4)),
        porte_int=(BROSSE, 0.34, 0.85, ((0.20, 0.17, 0.13), 0.45)), coque=((0.18, 0.04, 0.008), 0.5, 0.0, None),
        coussin=((0.32, 0.075, 0.012), 0.75, 0.0, ((0.14, 0.035, 0.008), 0.3)), prioritaire=((0.40, 0.23, 0.025), 0.75, 0.0, None),
        sol=((0.03, 0.03, 0.035), 0.75, 0.0, ((0.015, 0.015, 0.018), 0.4)), sol_bord=((0.08, 0.07, 0.06), 0.75, 0.0, None),
        poignee=((0.03, 0.025, 0.022), 0.5, 0.0, None), lumiere=(1.0, 0.78, 0.55), force=0.5, usure=True,
        affiches=('affiche6', 'e_jazz', 'pub1', 'e_radio', 'e_dernier', 'pub2'), pubs=('e_radio', 'affiche6', 'e_jazz', 'pub1')),
    'F': dict(  # le studio : les murs en stratifié façon noyer, les banquettes vert mousse, une affiche par projet du studio
        mur=('bois', (0.20, 0.095, 0.04), (0.09, 0.035, 0.014)), voussure=((0.58, 0.53, 0.42), 0.55, 0.0, ((0.30, 0.26, 0.18), 0.3)),
        plafond=((0.62, 0.60, 0.54), 0.6, 0.0, None), cloison=(BROSSE, 0.34, 0.85, ((0.20, 0.17, 0.13), 0.4)),
        porte_int=(BROSSE, 0.34, 0.85, ((0.20, 0.17, 0.13), 0.45)), coque=((0.05, 0.06, 0.018), 0.5, 0.0, None),
        coussin=((0.08, 0.10, 0.025), 0.75, 0.0, ((0.04, 0.05, 0.012), 0.3)), prioritaire=((0.40, 0.23, 0.025), 0.75, 0.0, None),
        sol=((0.06, 0.05, 0.045), 0.75, 0.0, ((0.03, 0.025, 0.02), 0.4)), sol_bord=((0.12, 0.10, 0.08), 0.75, 0.0, None),
        poignee=((0.03, 0.025, 0.022), 0.5, 0.0, None), lumiere=(1.0, 0.86, 0.68), force=0.65, usure=True,
        affiches=('f_restaurant', 'f_fauxvegas', 'f_fitness', 'f_speakloop', 'f_myflix', 'f_homeservice'), pubs=('pub3', 'f_restaurant', 'f_myflix', 'f_speakloop')),
}

# les murs à l'essai pour A (16/12 : le reste de A est validé, son jaune ne l'est pas ; la passe animée sature de 16 à 28 %) :
# 1 l'ocre brûlé (le ton à l'ombre de l'image), 2 le sable chaud, 3 la terre cuite pâle, 4 le vert sauge, 5 le bleu ardoise
MURS_A = {'1': (0.30, 0.15, 0.05), '2': (0.50, 0.38, 0.23), '3': (0.42, 0.16, 0.085), '4': (0.22, 0.27, 0.17), '5': (0.12, 0.18, 0.24)}
for _k, _c in MURS_A.items():
    INTERIEURS['A' + _k] = dict(INTERIEURS['A'], mur=(_c, 0.55, 0.0, (tuple(v * 0.4 for v in _c), 0.35)))

def bois(nom, clair, fonce):
    """Un stratifié façon bois : des veines étirées le long de la voiture (y), entre deux tons, un peu de brillant."""
    if nom in bpy.data.materials: return bpy.data.materials[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value = 0.38
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (40.0, 1.2, 40.0)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.5; nz.inputs['Detail'].default_value = 6
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], nz.inputs['Vector'])
    cr = nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.35; cr.color_ramp.elements[1].position = 0.65
    cr.color_ramp.elements[0].color = (*fonce, 1); cr.color_ramp.elements[1].color = (*clair, 1)
    nt.links.new(nz.outputs['Fac'], cr.inputs['Fac']); nt.links.new(cr.outputs['Color'], b.inputs['Base Color'])
    return m

def mats(var, interieur=None):
    """Les matières de chaque classe (prepare_coreen.CLASSES), et celles de nos pièces, pour une livrée (dehors) et un intérieur
    (INTERIEURS, d'après l'image de l'utilisateur ; sans, l'intérieur d'origine de la livrée)."""
    sale = ((0.30, 0.30, 0.29), 0.20)
    noir = (0.018, 0.018, 0.02); blanc = (0.88, 0.89, 0.88)
    if var == 'A':
        gris = (0.55, 0.56, 0.57); bandes = [(0.78, 0.90, VERT)]
        caisse = livree('A_caisse', gris, bandes, rough=0.36, metal=0.35, sale=sale)
        avant = livree('A_avant', gris, bandes, rough=0.36, metal=0.35, sale=sale)
        porte = mt('A_porte', (0.022, 0.023, 0.025), 0.28, metal=0.2, sale=((0.12, 0.12, 0.11), 0.15))
        I = dict(mur=(0.80, 0.78, 0.72), plafond=(0.86, 0.86, 0.84), cloison=(0.024, 0.13, 0.075), porte_int=(0.05, 0.05, 0.055),
                 coque=(0.78, 0.75, 0.68), coussin=(0.03, 0.19, 0.11), prioritaire=(0.58, 0.11, 0.33), sol=(0.21, 0.21, 0.22),
                 sol_bord=(0.42, 0.40, 0.36), poignee=(0.035, 0.22, 0.13))
        coque_metal = False
    elif var == 'B':
        bandes = [(0.80, 0.92, VERT), (1.84, 1.88, VERT)]
        caisse = livree('B_caisse', INOX, bandes, sale=sale)
        avant = livree('B_avant', INOX, bandes, sale=sale)
        porte = livree('B_porte', INOX, bandes, sale=sale)
        I = dict(mur=(0.86, 0.86, 0.84), plafond=(0.90, 0.90, 0.89), cloison=(0.52, 0.53, 0.54), porte_int=(0.55, 0.56, 0.58),
                 coque=(0.62, 0.63, 0.64), coussin=(0.03, 0.20, 0.12), prioritaire=(0.06, 0.14, 0.34), sol=(0.45, 0.42, 0.36),
                 sol_bord=(0.30, 0.28, 0.25), poignee=(0.86, 0.86, 0.84))
        coque_metal = False
    else:
        rouge = (0.50, 0.02, 0.025)
        bandes = [(0.78, 0.80, blanc), (0.80, 0.92, rouge), (0.92, 0.94, blanc)]
        caisse = livree('C_caisse', INOX, bandes, sale=sale)
        avant = livree('C_avant', INOX, bandes, sale=sale)
        porte = mt('C_porte', VERT, 0.4, sale=sale)
        I = dict(mur=(0.78, 0.79, 0.80), plafond=(0.88, 0.88, 0.88), cloison=(0.035, 0.30, 0.18), porte_int=(0.035, 0.30, 0.18),
                 coque=INOX, coussin=INOX, prioritaire=(0.45, 0.03, 0.03), sol=(0.13, 0.13, 0.14), sol_bord=(0.55, 0.45, 0.10),
                 poignee=(0.45, 0.03, 0.03))
        coque_metal = True
    sale_sol = ((0.10, 0.09, 0.08), 0.35)
    M = dict(caisse=caisse, avant=avant, porte=porte, about=caisse,
             toit=mt('toit', (0.20, 0.20, 0.21), 0.8, sale=((0.08, 0.08, 0.07), 0.5)),
             joint=mt('joint', noir, 0.55),
             mur=mt(f'{var}_mur', I['mur'], 0.5), plafond=mt(f'{var}_plafond', I['plafond'], 0.55),
             cloison=mt(f'{var}_cloison', I['cloison'], 0.4), cloison_cab=mt('cabine', (0.30, 0.31, 0.32), 0.6),
             porte_int=mt(f'{var}_porte_int', I['porte_int'], 0.35, metal=0.5 if var == 'B' else 0.0),
             sol=mt(f'{var}_sol', I['sol'], 0.7, sale=sale_sol), sol_bord=mt(f'{var}_sol_bord', I['sol_bord'], 0.7, sale=sale_sol),
             seuil=mt('seuil', (0.50, 0.51, 0.52), 0.45, metal=0.8), inox=mt('inox', INOX, 0.22, metal=0.92),
             coque=mt(f'{var}_coque', I['coque'], 0.25 if coque_metal else 0.4, metal=0.9 if coque_metal else 0.0),
             coussin=mt(f'{var}_coussin', I['coussin'], 0.25 if coque_metal else 0.9, metal=0.9 if coque_metal else 0.0),
             prioritaire=mt(f'{var}_prioritaire', I['prioritaire'], 0.9), poignee=mt(f'{var}_poignee', I['poignee'], 0.45),
             plastique=mt('plastique', (0.62, 0.62, 0.61), 0.45), plastique_sombre=mt('plastique_sombre', (0.07, 0.07, 0.075), 0.5),
             noir=mt('noir', noir, 0.6), rouge=mt('rouge', (0.55, 0.02, 0.02), 0.4),
             rampe=mt('rampe', FROID, 0.3, emit=9.0), diode=mt('diode', (0.10, 1.0, 0.35), 0.3, emit=2.0),
             voussure=mt(f'{var}_plafond', I['plafond'], 0.55),
             grille=mt('grille', (0.16, 0.16, 0.17), 0.5, metal=0.6), tole=mt('tole', (0.36, 0.36, 0.37), 0.4, metal=0.8),
             extincteur=mt('extincteur', (0.55, 0.02, 0.02), 0.3), etiquette=mt('etiquette', (0.85, 0.85, 0.82), 0.6),
             vitre=verre('vitre', (0.03, 0.04, 0.04), 0.16), vitre_int=verre('vitre_int', (0.05, 0.07, 0.07), 0.10),
             depoli=verre('depoli', (0.70, 0.74, 0.74), 0.55, 0.4),
             # nos pièces
             masque=mt('masque', (0.010, 0.010, 0.012), 0.10), vitre_avant=verre('vitre_avant', (0.012, 0.015, 0.018), 0.32),
             phare=mt('phare', (1.0, 0.93, 0.80), 0.3, emit=25.0), phare_eteint=mt('phare_eteint', (0.30, 0.31, 0.32), 0.08, metal=0.6),
             feu=mt('feu', (1.0, 0.05, 0.03), 0.3, emit=6.0), feu_eteint=mt('feu_eteint', (0.14, 0.01, 0.01), 0.1),
             boitier=mt('boitier', (0.03, 0.03, 0.032), 0.35),
             cabine=mt('cabine', (0.36, 0.41, 0.39), 0.6), cabine_sol=mt('cabine_sol', (0.10, 0.10, 0.10), 0.85),
             pupitre=mt('pupitre', (0.10, 0.11, 0.115), 0.5), ecran_radio=mt('ecran_radio', (0.45, 0.80, 0.55), 0.3, emit=1.0),
             voyant_v=mt('voyant_v', (0.15, 1.0, 0.35), 0.3, emit=3.0), voyant_o=mt('voyant_o', (1.0, 0.55, 0.10), 0.3, emit=3.0),
             siege_cab=mt('siege_cab', (0.06, 0.09, 0.14), 0.85), store=mt('store', (0.17, 0.19, 0.18), 0.85),
             bogie=mt('bogie', (0.06, 0.06, 0.06), 0.7, sale=((0.13, 0.09, 0.06), 0.6)),
             roue=mt('roue', (0.20, 0.19, 0.18), 0.45, metal=0.7, sale=((0.16, 0.10, 0.06), 0.5)),
             coffre=mt('coffre', (0.07, 0.07, 0.075), 0.7, sale=((0.12, 0.10, 0.08), 0.5)),
             dessous=mt('dessous', (0.05, 0.05, 0.05), 0.8, sale=((0.10, 0.08, 0.06), 0.5)),
             soufflet=mt('soufflet', (0.035, 0.035, 0.035), 0.8), bois=mt('frotteur', (0.20, 0.14, 0.08), 0.8))
    M['lumiere'] = FROID; M['usure'] = False; M['force'] = 1.0
    if interieur in INTERIEURS:                                                  # l'intérieur, à la place de celui de la livrée
        J = INTERIEURS[interieur]
        for k in ('mur', 'voussure', 'plafond', 'cloison', 'porte_int', 'coque', 'coussin', 'prioritaire', 'sol', 'sol_bord', 'poignee'):
            if J[k][0] == 'bois': M[k] = bois(f'rame_i{interieur}_{k}', J[k][1], J[k][2]); continue
            c, r, me, sl = J[k]; M[k] = mt(f'i{interieur}_{k}', c, r, metal=me, sale=sl)
        M['rampe'] = mt(f'i{interieur}_rampe', J['lumiere'], 0.3, emit=9.0); M['lumiere'] = J['lumiere']; M['usure'] = J['usure']; M['force'] = J['force']
        M['affiches'] = J.get('affiches', AFFICHES); M['pubs'] = J.get('pubs', ('pub1', 'pub2', 'pub3', 'pub4'))
    for k, f in PLAQUES.items():
        nom, emit = (f, 0.0) if isinstance(f, str) else f
        if k.startswith('t_pub') and 'pubs' in M: nom = M['pubs'][int(k[-1]) - 1]      # les affiches de la voussure, celles du thème
        M[k] = imp('commun', nom, (0.5, 0.5, 0.5), emit=emit)
    for f in M.get('affiches', AFFICHES): M['aff_' + f] = imp('commun', f, (0.5, 0.5, 0.5))
    for n in (1, 2):
        M[f't_numero_{n}'] = imp('commun', f'plaque_{n}', (0.5, 0.5, 0.5))
        M[f'numero_{n}'] = decal(var, f'numero_{n}')
    M['t_numero'] = M['t_numero_1']
    M['girouette_led'] = imp(var, 'girouette', (0.02, 0.02, 0.02), emit=3.0)
    M['girouette_flanc'] = imp(var, 'girouette_flanc', (0.02, 0.02, 0.02), emit=3.0)
    M['insigne'] = decal(var, 'insigne')
    M['ecran_vitesse'] = imp('commun', 'cab_vitesse', (0.02, 0.02, 0.02), emit=1.3)
    M['ecran_ligne'] = imp('commun', 'cab_ligne', (0.02, 0.02, 0.02), emit=1.3)
    return M

# ── la voiture préparée : chargée une fois, son maillage partagé par les deux voitures ──
_CACHE = {}
def charger():
    if _CACHE: return _CACHE
    noms = ('coreen_caisse', 'coreen_vitres', 'coreen_passage')
    avant = set(bpy.data.meshes)
    with bpy.data.libraries.load(BLEND) as (src, dst): dst.meshes = [n for n in src.meshes if n in noms]
    neufs = {m.name.split('.')[0]: m for m in bpy.data.meshes if m not in avant}
    mes = json.load(open(MESURES))
    _CACHE.update(mes); _CACHE['me'] = {k: neufs['coreen_' + k] for k in ('caisse', 'vitres', 'passage')}   # (C['passage'] : sa longueur)
    _CACHE['classes'] = {k: [m.name.split('.')[0][2:] for m in me.materials] for k, me in _CACHE['me'].items()}
    print('rame : voiture de', _CACHE['L'], 'm ; portes à', _CACHE['portes'], '; la cloison de la cabine à', round(_CACHE['cloison']['y_cabine'], 3))
    return _CACHE

def habille(C, M):
    """Les matières de la livrée sur les trois maillages du modèle (par la classe de chaque emplacement)."""
    for k in ('caisse', 'vitres', 'passage'):
        for i, c in enumerate(C['classes'][k]): C['me'][k].materials[i] = M[c]

# ── des faces à plat : la face avant, la coque du nez, les plafonds ──
class Coque:
    def __init__(s): s.bm = {}; s.mat = {}
    def _b(s, m):
        if m.name not in s.bm:
            b = bmesh.new(); b.loops.layers.uv.new('UVMap'); s.bm[m.name] = b; s.mat[m.name] = m
        return s.bm[m.name]
    def poly(s, m, pts, dehors=None, uv=False):
        """Une face ; dehors : un vecteur vers lequel sa normale doit pointer."""
        bm = s._b(m); f = bm.faces.new([bm.verts.new(p) for p in pts]); f.normal_update()
        if dehors is not None and f.normal.dot(Vector(dehors)) < 0: f.normal_flip()
        if uv:
            lay = bm.loops.layers.uv.active
            for l, t in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[lay].uv = t
        return f
    def objets(s, coll, prefixe, parent=None):
        out = []
        for nom, bm in s.bm.items():
            me = bpy.data.meshes.new(f'{prefixe}_{nom}'); bm.to_mesh(me); bm.free()
            o = bpy.data.objects.new(f'{prefixe}_{nom}', me); coll.objects.link(o); me.materials.append(s.mat[nom])
            if parent: o.parent = parent
            out.append(o)
        s.bm = {}; return out

def yf(z, C):
    """Le y de la face avant à la hauteur z : droite jusqu'à CASSE, puis elle recule jusqu'au toit."""
    return 0.0 if z <= CASSE else RECUL * (z - CASSE) / (C['toit'] - CASSE)

def angle(s, z, C, w, dy, n=6):
    """Le contour en plan d'un angle de la face avant (côté s), du bord de la partie plate au flanc, puis le long du flanc."""
    r = RC - (C['peau'] - w); y0 = yf(z, C) + dy
    pts = [(s * (w - r + r * math.sin(math.pi / 2 * k / n)), y0 + r - r * math.cos(math.pi / 2 * k / n)) for k in range(n + 1)]
    return pts + [(s * w, C['nez'])]

def contour(z, C, w, dy):
    """Le contour en plan du nez, d'un flanc à l'autre par la face avant (pour le toit, le fond, les plafonds)."""
    g = angle(-1, z, C, w, dy); d = angle(1, z, C, w, dy)
    return g[::-1] + d

# la face avant : ses colonnes et ses rangs, ce que porte chaque case (ou un trou, une vitre)
XS = (-1.33, -0.42, -0.36, -0.28, 0.28, 0.36, 0.42, 1.33)
FENETRES = ((-1.33, -0.42, 1.12, 2.14), (-0.28, 0.28, 1.12, 2.10), (0.42, 1.33, 1.12, 2.14))   # gauche, la porte, le conducteur
MASQUE = (1.02, 2.44)
def case(xm, zm):
    for x0, x1, z0, z1 in FENETRES:
        if x0 < xm < x1 and z0 < zm < z1: return None
    return 'masque' if MASQUE[0] < zm < MASQUE[1] else 'avant'

def nez(P, G, M, C):
    """Le nez : la face avant (dehors et dedans), ses angles, le toit, le fond, les vitres et leurs tableaux, la cabine."""
    W = C['peau']; XF = W - RC; T = C['toit']; NZ = C['nez']
    xs = (-XF,) + XS + (XF,)
    # dehors : la face avant
    zs = (JUPE, 0.04, CASSE, MASQUE[0], 1.12, 2.10, 2.14, MASQUE[1], T)
    for x0, x1 in zip(xs, xs[1:]):
        for z0, z1 in zip(zs, zs[1:]):
            k = case((x0 + x1) / 2, (z0 + z1) / 2)
            if k: P.poly(M[k], [(x0, yf(z0, C), z0), (x1, yf(z0, C), z0), (x1, yf(z1, C), z1), (x0, yf(z1, C), z1)], dehors=(0, -1, 0.3))
    # dedans : la face avant de la cabine, 3 cm derrière
    zi = (0.04, CASSE, MASQUE[0], 1.12, 2.10, 2.14, 2.40)
    for x0, x1 in zip(xs, xs[1:]):
        for z0, z1 in zip(zi, zi[1:]):
            if case((x0 + x1) / 2, (z0 + z1) / 2):
                P.poly(M['cabine'], [(x0, yf(z0, C) + 0.03, z0), (x1, yf(z0, C) + 0.03, z0), (x1, yf(z1, C) + 0.03, z1), (x0, yf(z1, C) + 0.03, z1)],
                       dehors=(0, 1, 0))
    # les vitres : le tableau noir (de la face à la doublure), le verre 15 mm en retrait, les essuie-glaces
    for x0, x1, z0, z1 in FENETRES:
        for a, b in (((x0, z0), (x1, z0)), ((x1, z0), (x1, z1)), ((x1, z1), (x0, z1)), ((x0, z1), (x0, z0))):
            P.poly(M['masque'], [(a[0], yf(a[1], C), a[1]), (b[0], yf(b[1], C), b[1]), (b[0], yf(b[1], C) + 0.03, b[1]), (a[0], yf(a[1], C) + 0.03, a[1])])
        P.poly(M['vitre_avant'], [(x0, yf(z0, C) + 0.015, z0), (x1, yf(z0, C) + 0.015, z0), (x1, yf(z1, C) + 0.015, z1), (x0, yf(z1, C) + 0.015, z1)],
               dehors=(0, -1, 0))
    for x0, x1, z0, z1 in (FENETRES[0], FENETRES[2]):
        xm = (x0 + x1) / 2; a = Vector((xm - 0.30, 0, z0 + 0.05)); b = Vector((xm + 0.06, 0, z0 + 0.60))
        a.y = yf(a.z, C) + 0.004; b.y = yf(b.z, C) + 0.004
        G.barre(M['noir'], tuple(a), tuple(b), 0.016, 0.008, (0, -1, 0.1))
        G.boite(M['noir'], a.x - 0.03, a.x + 0.03, a.y - 0.012, a.y, a.z - 0.03, a.z + 0.01)
    # la porte de secours : ses joints sous le bandeau
    for x in (-0.36, 0.36):
        P.poly(M['joint'], [(x - 0.006, -0.002, 0.10), (x + 0.006, -0.002, 0.10), (x + 0.006, -0.002, MASQUE[0]), (x - 0.006, -0.002, MASQUE[0])], dehors=(0, -1, 0))
    P.poly(M['joint'], [(-0.36, -0.002, 0.094), (0.36, -0.002, 0.094), (0.36, -0.002, 0.106), (-0.36, -0.002, 0.106)], dehors=(0, -1, 0))
    # les angles (le bandeau noir tourne avec eux), les flancs du nez ; leur doublure dedans
    for s in (-1, 1):
        for z0, z1 in zip(zs, zs[1:]):
            A = angle(s, z0, C, W, 0.0); B = angle(s, z1, C, W, 0.0)
            for i in range(len(A) - 1):
                k = 'caisse' if i == len(A) - 2 else ('masque' if MASQUE[0] <= (z0 + z1) / 2 <= MASQUE[1] else 'avant')
                c = (A[i][0] + A[i + 1][0]) / 2
                P.poly(M[k], [(*A[i], z0), (*A[i + 1], z0), (*B[i + 1], z1), (*B[i], z1)], dehors=(s, -0.4 if i < len(A) - 2 else 0, 0))
        for z0, z1 in zip(zi, zi[1:]):
            A = angle(s, z0, C, W - 0.01, 0.03); B = angle(s, z1, C, W - 0.01, 0.03)
            for i in range(len(A) - 1):
                P.poly(M['cabine'], [(*A[i], z0), (*A[i + 1], z0), (*B[i + 1], z1), (*B[i], z1)], dehors=(-s, 0.4, 0))
    # le toit du nez, le fond, le plancher et le plafond de la cabine
    P.poly(M['toit'], [(x, y, T) for x, y in contour(T, C, W, 0.0)], dehors=(0, 0, 1))
    P.poly(M['dessous'], [(x, y, JUPE) for x, y in contour(JUPE, C, W, 0.0)], dehors=(0, 0, -1))
    P.poly(M['cabine_sol'], [(x, y, 0.042) for x, y in contour(0.042, C, W - 0.01, 0.03)], dehors=(0, 0, 1))
    P.poly(M['cabine'], [(x, y, 2.40) for x, y in contour(2.40, C, W - 0.01, 0.03)], dehors=(0, 0, -1))
    yc = C['cloison']['y_cabine']
    P.poly(M['cabine_sol'], [(-1.55, NZ, 0.042), (1.55, NZ, 0.042), (1.55, yc, 0.042), (-1.55, yc, 0.042)], dehors=(0, 0, 1))
    P.poly(M['cabine'], [(-0.95, NZ, 2.40), (0.95, NZ, 2.40), (0.95, yc, 2.40), (-0.95, yc, 2.40)], dehors=(0, 0, -1))
    xc = W - (2.40 - 1.89) / 0.614 * 0.59                                     # là où la voussure du modèle passe 2,40 m
    for s in (-1, 1):
        P.poly(M['cabine'], [(s * (W - 0.01), NZ, 1.89), (s * (W - 0.01), NZ, 2.40), (s * xc, NZ, 2.40)], dehors=(0, -1, 0))
        P.poly(M['cabine'], [(s * xc, NZ, 2.40), (s * 0.95, NZ, 2.40), (s * 0.95, yc, 2.40), (s * xc, yc, 2.40)], dehors=(0, 0, -1))
    # le toit au-dessus de la cabine : le modèle y avait ses rampes (coupées à la cloison) ; on le referme
    ys = C['cloison']['y_salle']
    for s in (-1, 1):
        P.poly(M['toit'], [(s * 0.24, NZ, T), (s * 0.975, NZ, T), (s * 0.975, ys, T), (s * 0.24, ys, T)], dehors=(0, 0, 1))
    P.poly(M['toit'], [(-0.24, NZ, T), (0.24, NZ, T), (0.24, NZ + 0.26, T), (-0.24, NZ + 0.26, T)], dehors=(0, 0, 1))

def cabine(P, G, M, C):
    """La cabine : le pupitre du conducteur (à gauche, vers +x), ses écrans, ses manettes, son siège ; le pupitre de droite ; le
    store ; la porte vitrée de la cloison."""
    G.boite(M['pupitre'], 0.40, 1.52, 0.05, 0.62, 0.04, 0.80)
    G.prisme(M['pupitre'], [(0.05, 0.80), (0.62, 0.80), (0.62, 0.86), (0.05, 1.02)], 0.40, 1.52, axe='x')
    G.prisme(M['cabine'], [(0.03, 1.02), (0.05, 1.02), (0.05, 1.10), (0.03, 1.10)], 0.40, 1.52, axe='x')     # le rebord contre la vitre
    pente = lambda y: 1.02 - (y - 0.05) * 0.16 / 0.57 + 0.003
    for (x0, x1), k in (((0.50, 0.92), 'ecran_vitesse'), ((0.98, 1.40), 'ecran_ligne')):   # vus du siège : la gauche vers +x
        P.poly(M[k], [(x1, 0.40, pente(0.40)), (x0, 0.40, pente(0.40)), (x0, 0.13, pente(0.13)), (x1, 0.13, pente(0.13))], uv=True)
    for i in range(9):                                                          # les voyants, au bord du pupitre
        x = 0.52 + i * 0.105; G.cyl(M['voyant_v' if i % 3 else 'voyant_o'], (x, 0.085, pente(0.085)), (x, 0.085, pente(0.085) + 0.006), 0.009, 10)
    for i in range(6):                                                          # les boutons
        x = 0.56 + i * 0.07; G.cyl(M['noir'], (x, 0.47, pente(0.47)), (x, 0.47, pente(0.47) + 0.012), 0.014, 10)
    G.cyl(M['noir'], (0.70, 0.54, pente(0.54)), (0.70, 0.54, pente(0.54) + 0.16), 0.013, 10)   # le manipulateur (une poignée en T)
    G.cyl(M['plastique_sombre'], (0.62, 0.54, pente(0.54) + 0.16), (0.78, 0.54, pente(0.54) + 0.16), 0.018, 12)
    G.boite(M['plastique_sombre'], 0.64, 0.76, 0.50, 0.58, pente(0.54) - 0.01, pente(0.54) + 0.004)
    G.cyl(M['noir'], (1.30, 0.55, pente(0.55)), (1.30, 0.55, pente(0.55) + 0.10), 0.012, 10)   # la clé de l'inverseur
    G.boite(M['rouge'], 1.27, 1.33, 0.53, 0.57, pente(0.55) + 0.09, pente(0.55) + 0.12)
    G.cyl(M['noir'], (0.95, 1.10, 0.04), (0.95, 1.10, 0.48), 0.05, 12)          # le siège, son pied, ses accoudoirs
    G.boite(M['siege_cab'], 0.72, 1.18, 0.86, 1.32, 0.48, 0.60)
    G.boite(M['siege_cab'], 0.74, 1.16, 1.30, 1.40, 0.60, 1.22)
    G.boite(M['siege_cab'], 0.80, 1.10, 1.32, 1.40, 1.22, 1.36)
    for x in (0.70, 1.20): G.boite(M['noir'], x - 0.02, x + 0.02, 0.95, 1.28, 0.74, 0.77)
    G.boite(M['pupitre'], -1.52, -0.45, 0.05, 0.45, 0.04, 0.92)                 # le pupitre de droite : la radio, le combiné
    G.boite(M['cabine'], -1.50, -0.47, 0.06, 0.43, 0.92, 0.94)
    G.boite(M['plastique_sombre'], -1.20, -0.86, 0.10, 0.32, 0.94, 1.02)
    G.boite(M['ecran_radio'], -1.17, -0.89, 0.099, 0.101, 0.96, 1.00)
    G.cyl(M['noir'], (-0.70, 0.20, 0.94), (-0.70, 0.20, 0.99), 0.035, 12)
    G.boite(M['noir'], -0.73, -0.60, 0.17, 0.23, 0.99, 1.02)
    G.boite(M['pupitre'], -1.45, -0.80, 1.60, 1.78, 0.04, 1.10)                 # l'armoire du coin, contre la cloison
    G.boite(M['cabine'], 1.15, 1.45, 1.60, 1.78, 1.30, 2.20)                    # le coffre des disjoncteurs
    x0, x1, z0, z1 = FENETRES[2]                                                # le store du conducteur, à demi baissé
    P.poly(M['store'], [(x0 + 0.02, yf(1.78, C) + 0.035, 1.78), (x1 - 0.02, yf(1.78, C) + 0.035, 1.78),
                        (x1 - 0.02, yf(z1, C) + 0.035, z1), (x0 + 0.02, yf(z1, C) + 0.035, z1)], dehors=(0, 1, 0))
    G.cyl(M['plastique_sombre'], (x0 + 0.01, yf(z1, C) + 0.045, z1 - 0.02), (x1 - 0.01, yf(z1, C) + 0.045, z1 - 0.02), 0.022, 10)
    # la porte de la cloison : un battant vitré dans l'ouverture d'origine
    o = C['ouverture']; yc, ys = C['cloison']['y_cabine'], C['cloison']['y_salle']; ym = (yc + ys) / 2
    xa, xb, za, zb = o['x0'] - 0.01, o['x1'] + 0.01, 0.04, o['z1'] + 0.01
    for b in ((xa, -0.25, za, zb), (0.25, xb, za, zb), (-0.25, 0.25, za, 1.15), (-0.25, 0.25, 1.70, zb)):
        G.boite(M['cloison'], b[0], b[1], ym - 0.02, ym + 0.02, b[2], b[3])
    P.poly(M['vitre_int'], [(-0.25, ym, 1.15), (0.25, ym, 1.15), (0.25, ym, 1.70), (-0.25, ym, 1.70)], dehors=(0, 1, 0))
    G.boite(M['inox'], 0.40, 0.44, ym + 0.02, ym + 0.05, 0.98, 1.10)
    G.boite(M['inox'], 0.40, 0.44, ym - 0.05, ym - 0.02, 0.98, 1.10)

def phares(G, M, C, tete):
    """Les deux blocs de phares, en bas de la face avant, dans leur boîtier noir à bords arrondis : le phare rond dehors (sa
    glace, son cerclage chromé), le feu rouge rond dedans, sous une même visière."""
    for s in (-1, 1):
        x0, x1 = sorted((s * 0.84, s * 1.32))
        G.boite(M['boitier'], x0, x1, -0.030, 0.0, 0.50, 0.75)
        G.boite(M['boitier'], x0 - 0.005, x1 + 0.005, -0.075, -0.030, 0.745, 0.765)        # la visière
        for xc, r, allume, eteint in ((s * 1.16, 0.085, 'phare', 'phare_eteint'), (s * 0.95, 0.060, 'feu', 'feu_eteint')):
            on = (allume == 'phare') == tete
            G.anneau(M['inox'], (xc, 0.0, 0.625), (0, 1, 0), r, r + 0.014, -0.046, -0.030, n=28)
            G.cyl(M[allume if on else eteint], (xc, -0.040, 0.625), (xc, -0.030, 0.625), r, 28)

# ── le dessous ──
def bogie(G, M, yb):
    """Un bogie : quatre roues de 86 cm sur nos rails, les essieux, les boîtes et leurs ressorts, les longerons, la traverse,
    les coussins d'air sous la caisse, les cylindres de frein, les frotteurs du troisième rail (des deux côtés)."""
    zc = RAIL + R_ROUE + 0.001
    for s in (-1, 1):
        ya = yb + s * 1.05
        G.cyl(M['roue'], (-0.83, ya, zc), (0.83, ya, zc), 0.075, 16)
        for sx in (-1, 1):
            G.anneau(M['roue'], (0, ya, zc), (1, 0, 0), 0.076, R_ROUE, sx * 0.687, sx * 0.817, n=36)
            G.anneau(M['roue'], (0, ya, zc), (1, 0, 0), 0.076, R_ROUE + 0.025, sx * 0.662, sx * 0.687, n=36)
            G.boite(M['bogie'], sx * 0.89 - 0.06, sx * 0.89 + 0.06, ya - 0.15, ya + 0.15, zc - 0.13, zc + 0.12)
            G.cyl(M['bogie'], (sx * 0.89, ya, zc + 0.12), (sx * 0.89, ya, zc + 0.27), 0.085, 12)
            G.boite(M['bogie'], sx * 0.51 - 0.07, sx * 0.51 + 0.07, ya - s * 0.40 - 0.12, ya - s * 0.40 + 0.12, zc - 0.05, zc + 0.12)
            if s > 0:                                                       # le frotteur : sur le 3e rail, sous sa planche
                G.boite(M['bogie'], sx * 0.99 - 0.03, sx * 0.99 + 0.03, ya + 0.30, ya + 0.38, RAIL + 0.080, zc - 0.05)
                xa, xb = sorted((sx * 0.96, sx * 1.40))
                G.boite(M['bois'], xa, xb, ya + 0.24, ya + 0.44, RAIL + 0.064, RAIL + 0.080)
    for sx in (-1, 1):
        G.boite(M['bogie'], sx * 0.89 - 0.07, sx * 0.89 + 0.07, yb - 1.30, yb + 1.30, zc + 0.27, zc + 0.43)
        G.cyl(M['bogie'], (sx * 0.95, yb, zc + 0.43), (sx * 0.95, yb, -0.10), 0.21, 18)
    G.boite(M['bogie'], -0.86, 0.86, yb - 0.17, yb + 0.17, zc + 0.20, zc + 0.40)

def dessous(G, P, M, C, tete_avant=True):
    """Sous la caisse : la jupe, le dessous, les coffres entre les bogies ; à la cabine, le chasse-pierres, l'anti-chevauchement et
    l'attelage ; à l'about, l'attelage qui rejoint celui de l'autre voiture."""
    W = C['peau']; L = C['L']; NZ = C['nez']
    for s in (-1, 1):                                                           # la jupe, sous le flanc
        P.poly(M['caisse'], [(s * W, NZ, JUPE), (s * W, L, JUPE), (s * W, L, 0.039), (s * W, NZ, 0.039)], dehors=(s, 0, 0))
    P.poly(M['about'], [(-W, L, JUPE), (W, L, JUPE), (W, L, 0.039), (-W, L, 0.039)], dehors=(0, 1, 0))
    P.poly(M['dessous'], [(-W + 0.005, NZ, -0.10), (W - 0.005, NZ, -0.10), (W - 0.005, L - 0.005, -0.10), (-W + 0.005, L - 0.005, -0.10)], dehors=(0, 0, -1))
    yb1, yb2 = 2.60, L - 2.45
    for y0, y1, lx, zb in ((yb1 + 1.75, yb1 + 3.25, 1.15, -0.62), (yb1 + 3.40, yb1 + 4.30, 0.95, -0.52), (yb1 + 4.45, yb2 - 3.20, 1.20, -0.66),
                           (yb2 - 3.05, yb2 - 1.75, 1.05, -0.55)):
        if y1 - y0 < 0.3: continue
        G.boite(M['coffre'], -lx, lx, y0, y1, zb, -0.10)
        for k in range(int((y1 - y0) / 0.45)):
            yy = y0 + 0.15 + k * 0.45
            for sx in (-1, 1): G.boite(M['noir'], sx * lx - 0.004, sx * lx + 0.004, yy, yy + 0.25, zb + 0.12, zb + 0.30)
    for yb in (yb1, yb2): bogie(G, M, yb)
    for sx in (-1, 1):                                                          # le chasse-pierres, en V
        G.barre(M['dessous'], (sx * 1.30, 0.44, -0.55), (sx * 0.24, 0.25, -0.55), 0.70, 0.012, (0, 1, 0))
    G.boite(M['dessous'], -1.30, 1.30, -0.05, 0.0, -0.19, -0.07)               # l'anti-chevauchement, ses nervures
    for z in (-0.17, -0.13, -0.09):
        G.boite(M['dessous'], -1.28, 1.28, -0.07, -0.05, z - 0.008, z + 0.008)
    G.boite(M['bogie'], -0.16, 0.16, -0.12, 0.30, -0.36, -0.20)                # la tête d'attelage, sa tige
    G.boite(M['noir'], -0.10, 0.10, 0.30, 1.20, -0.32, -0.24)
    G.boite(M['bogie'], -0.12, 0.12, L - 0.80, L + C['passage'] / 2 - 0.005, -0.34, -0.22)

def soufflet(G, M, y0, y1):
    """Le soufflet entre les deux voitures, autour de l'intercirculation (0,71 m de part et d'autre, 2,37 m de haut) : un cadre
    de plis de caoutchouc, les flancs et le dessus, et la tôle de passage au pied."""
    n = 8; xi, zi = 0.725, 2.385
    for k in range(n):
        a = y0 + (y1 - y0) * k / n; b = y0 + (y1 - y0) * (k + 1) / n
        e = 0.13 if k % 2 == 0 else 0.10
        for sx in (-1, 1):
            xa, xb = sorted((sx * xi, sx * (xi + e)))
            G.boite(M['soufflet'], xa, xb, a, b, 0.02, zi + e)
        G.boite(M['soufflet'], -xi, xi, a, b, zi, zi + e)
    G.boite(M['tole'], -xi, xi, y0, y1, 0.0, 0.035)

def bvh(C):
    """L'arbre des faces de la caisse (repère de la voiture), pour poser des choses sur ses surfaces."""
    if 'bvh' not in C:
        from mathutils.bvhtree import BVHTree
        me = C['me']['caisse']; C['bvh'] = BVHTree.FromPolygons([v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    return C['bvh']

def colle(P, C, mat, y, z, w, h, cote, decalage=0.0015, loin=0.0):
    """Une décalcomanie de w × h, collée à la surface que touche un rayon parti de l'allée (0, y, z) vers le flanc cote (±1),
    à l'endroit pour qui la regarde depuis l'allée ; loin : la surface doit être au moins à cette distance du milieu."""
    d = Vector((cote, 0, 0)); p, nrm, i, dist = bvh(C).ray_cast(Vector((0, y, z)), d)
    if p is None or abs(p.x) < loin:
        print('rame : rien où coller', mat.name, y, z, cote); return
    if nrm.dot(d) > 0: nrm = -nrm
    haut = (Vector((0, 0, 1)) - nrm * nrm.z).normalized(); droite = haut.cross(nrm).normalized(); c = p + nrm * decalage
    P.poly(mat, [tuple(c + droite * a * w / 2 + haut * b * h / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], uv=True)

# l'usure de l'intérieur A, par voiture : (face, y, z, largeur, hauteur, côté) ; la porte du milieu (7,705 m), côté quai
USURE = {1: (('morpion', 7.385, 0.62, 0.16, 0.16, -1), ('tag', 8.03, 0.58, 0.30, 0.09, -1),
             ('autocollant1', 7.20, 2.04, 0.08, 0.08, -1), ('autocollant2', 7.36, 2.03, 0.13, 0.06, -1), ('autocollant3', 7.52, 2.05, 0.07, 0.07, -1),
             ('autocollant2', 3.06, 2.03, 0.13, 0.06, 1), ('morpion', 12.13, 0.60, 0.16, 0.16, 1)),
         2: (('tag', 7.40, 0.60, 0.30, 0.09, 1), ('autocollant1', 8.0, 2.04, 0.08, 0.08, 1), ('autocollant3', 12.2, 2.05, 0.07, 0.07, -1))}

# les cadres d'affiche des murs, vides dans le modèle (cinq par face, leur verre à 1,53 m du milieu) : les nôtres, derrière le verre
CADRES = (4.02, 6.59, 8.81, 11.38, 13.61)
AFFICHES = ('pub1', 'affiche5', 'pub2', 'affiche6', 'pub3', 'pub4')

def affiches(P, M, C, n):
    A = M.get('affiches', AFFICHES); k = 3 * (n - 1)
    for cote in (-1, 1):
        for y in CADRES:
            colle(P, C, M['aff_' + A[k % len(A)]], y, 1.60, 0.36, 0.24, cote, loin=1.50); k += 1

def usure(P, M, C, n):
    for face, y, z, w, h, cote in USURE[n]: colle(P, C, decal('commun', face), y, z, w, h, cote)

def voiture(var, coll, M, C, nom, n, tete):
    """Une voiture : la caisse du modèle (partagée), ses vitres, et nos pièces ; un pivot à son nez."""
    pivot = bpy.data.objects.new(nom, None); coll.objects.link(pivot)
    oc = bpy.data.objects.new(nom + '_caisse', C['me']['caisse']); coll.objects.link(oc); oc.parent = pivot
    i = C['classes']['caisse'].index('t_numero')                                          # la plaque du numéro, la sienne
    oc.material_slots[i].link = 'OBJECT'; oc.material_slots[i].material = M[f't_numero_{n}']
    ov = bpy.data.objects.new(nom + '_vitres', C['me']['vitres']); coll.objects.link(ov); ov.parent = pivot; ov.visible_shadow = False
    if n == 1:
        op = bpy.data.objects.new(nom + '_passage', C['me']['passage']); coll.objects.link(op); op.parent = pivot
    G = G4(); P = Coque(); L = C['L']; W = C['peau']
    nez(P, G, M, C); cabine(P, G, M, C); phares(G, M, C, tete); dessous(G, P, M, C)
    affiches(P, M, C, n)
    if M['usure']: usure(P, M, C, n)
    # la lumière de la salle : les rampes du modèle, et leurs lampes ; ce qui sort par les vitres
    y0, y1 = C['cloison']['y_salle'] + 0.05, L - 0.30
    for sx in (-1, 1):
        d = bpy.data.lights.new(f'{nom}_rampe', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = 0.14, y1 - y0
        d.energy = 330.0 * M['force']; d.color = M['lumiere']
        o = bpy.data.objects.new(d.name, d); coll.objects.link(o); o.parent = pivot; o.location = (sx * 0.58, (y0 + y1) / 2, 2.42)
        e = bpy.data.lights.new(f'{nom}_vitres', 'AREA'); e.shape = 'RECTANGLE'; e.size, e.size_y = 0.55, y1 - y0 - 0.6
        e.energy = 150.0 * M['force']; e.color = M['lumiere']
        o = bpy.data.objects.new(e.name, e); coll.objects.link(o); o.parent = pivot
        o.location = (sx * 1.20, (y0 + y1) / 2, 1.55); o.rotation_euler = (0, math.radians(-sx * 60), 0)
        f = bpy.data.lights.new(f'{nom}_plafond', 'AREA'); f.shape = 'RECTANGLE'; f.size, f.size_y = 0.14, y1 - y0  # les diffuseurs
        f.energy = 90.0 * M['force']; f.color = M['lumiere']                                       # éclairent aussi le plafond, autour d'eux
        o = bpy.data.objects.new(f.name, f); coll.objects.link(o); o.parent = pivot
        o.location = (sx * 0.58, (y0 + y1) / 2, 2.40); o.rotation_euler = (math.pi, 0, 0)
    d = bpy.data.lights.new(f'{nom}_cabine', 'AREA'); d.size, d.energy, d.color = 0.5, 14.0, (1.0, 0.95, 0.88)   # la veilleuse de la cabine
    o = bpy.data.objects.new(d.name, d); coll.objects.link(o); o.parent = pivot; o.location = (0.0, 1.10, 2.38)
    # les faces imprimées : la girouette, celles des flancs, l'insigne, les numéros
    F = Coque()
    za, zb = 2.20, 2.38; xg = (zb - za) * 1100 / 170 / 2
    F.poly(M['girouette_led'], [(-xg, yf(za, C) - 0.004, za), (xg, yf(za, C) - 0.004, za), (xg, yf(zb, C) - 0.004, zb), (-xg, yf(zb, C) - 0.004, zb)], uv=True)
    for ya in (0.90, L - 1.30):
        yb_ = ya + 0.54
        F.poly(M['girouette_flanc'], [(W + 0.002, ya, 2.02), (W + 0.002, yb_, 2.02), (W + 0.002, yb_, 2.15), (W + 0.002, ya, 2.15)], uv=True)
        F.poly(M['girouette_flanc'], [(-W - 0.002, yb_, 2.02), (-W - 0.002, ya, 2.02), (-W - 0.002, ya, 2.15), (-W - 0.002, yb_, 2.15)], uv=True)
    F.poly(M['insigne'], [(-0.11, -0.003, 0.40), (0.11, -0.003, 0.40), (0.11, -0.003, 0.62), (-0.11, -0.003, 0.62)], uv=True)
    F.poly(M[f'numero_{n}'], [(0.50, -0.003, 0.30), (0.82, -0.003, 0.30), (0.82, -0.003, 0.38), (0.50, -0.003, 0.38)], uv=True)
    F.poly(M[f'numero_{n}'], [(W + 0.002, 0.52, 0.20), (W + 0.002, 0.84, 0.20), (W + 0.002, 0.84, 0.28), (W + 0.002, 0.52, 0.28)], uv=True)
    F.poly(M[f'numero_{n}'], [(-W - 0.002, 0.84, 0.20), (-W - 0.002, 0.52, 0.20), (-W - 0.002, 0.52, 0.28), (-W - 0.002, 0.84, 0.28)], uv=True)
    G.objets(coll, nom, parent=pivot, biseau=0.004); P.objets(coll, nom + '_nez', parent=pivot); F.objets(coll, nom + '_face', parent=pivot)
    # les phares (la voiture de tête) ou les feux de queue : de vraies lampes, vers l'avant
    for sx in (-1, 1):
        if tete:
            d = bpy.data.lights.new(f'{nom}_phare', 'SPOT'); d.energy = 900.0; d.color = (1.0, 0.94, 0.82)
            d.spot_size = math.radians(34); d.spot_blend = 0.6; d.shadow_soft_size = 0.06; x = sx * 1.16
        else:
            d = bpy.data.lights.new(f'{nom}_feu', 'POINT'); d.energy = 6.0; d.color = (1.0, 0.08, 0.04); d.shadow_soft_size = 0.05; x = sx * 0.96
        o = bpy.data.objects.new(d.name, d); coll.objects.link(o); o.parent = pivot
        o.location = (x, -0.08, 0.62); o.rotation_euler = (math.radians(90), 0, math.radians(180))   # le cône vers −y
    return pivot

_RAME = {}
def rame(var, coll, g, nez=ARRET, interieur=None):
    """La rame de deux voitures sur la voie du quai ; nez : la distance du bout du quai (côté escalier) au nez de la rame ;
    interieur : A|B|C (INTERIEURS), sinon celui de la livrée."""
    if not os.path.exists(BLEND):
        print('rame : voiture_coreen.blend absente (lancer prepare_coreen.py)'); return None
    C = charger(); M = mats(var, interieur); L = C['L']
    habille(C, M)
    racine = bpy.data.objects.new('rame', None); coll.objects.link(racine)
    tete = voiture(var, coll, M, C, 'rame_tete', 1, True); tete.parent = racine
    queue = voiture(var, coll, M, C, 'rame_queue', 2, False); queue.parent = racine
    queue.location = (0, 2 * L + C['passage'], 0); queue.rotation_euler = (0, 0, math.pi)
    G = G4(); soufflet(G, M, L, L + C['passage']); G.objets(coll, 'rame_soufflet', parent=racine, biseau=0.0)
    racine.location = (g['XT'], g['Y_FIN'] + nez, g['Z'])
    for o in coll.all_objects:
        if o.name.startswith('rame'): o['abri'] = 1.0; o['reel'] = 1.0
    _RAME.update(racine=racine, g=g)
    print('rame', var, 'intérieur', interieur, ': deux voitures de', L, 'm (', round(2 * L + C['passage'], 2), 'm), le nez à', round(nez, 2), 'm du bout du quai')
    return racine

def placer(nez):
    """Avance la rame : son nez à nez mètres du bout du quai (côté escalier)."""
    if _RAME: _RAME['racine'].location.y = _RAME['g']['Y_FIN'] + nez
