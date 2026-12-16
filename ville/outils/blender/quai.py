# La ville, le kit : le quai du métro (scène 5, référence 16), au pied de la descente D. Demandé le 09/12 : « cette image-là de
# référence est bien ce que j'imagine comme hall ; on change du chaleureux à une ambiance un peu plus mystérieuse ».
#
# Ce que mesure la référence (ville/scenes/5-quai-du-metro/mesures.md) : un quai latéral, un mur carrelé à gauche, une voie à
# droite ; la caméra flotte au-dessus de l'axe de la voie, à 1 m au-dessus du quai, tournée de 38° vers le mur, avec un champ
# de 90° (un jeu). Le quai fait 6,9 m du mur au bord ; une file de piliers à 2,4 m du bord, tous les 6,8 m, porte une poutre
# où courent les tubes ; entre le mur et la poutre, des caissons de plafond, une lampe dans chacun ; au-dessus de la voie, le
# noir. Au bout, à 17 m de la caméra : le mur du fond, une sortie fermée par une grille, une horloge, un panneau vert.
#
# Ici, le quai prolonge la descente : son mur de gauche continue, celui de droite s'arrête au pied de l'escalier, et le quai
# s'ouvre sur la voie (le train arrive du fond, par la droite, vers nous). 33,4 m de long depuis le 12/12 (80 m avant, pour
# une rame de quatre voitures : une longue allée vide, l'utilisateur l'a raccourcie au double de ce que montre la vue de la
# référence, 16,7 m ; une rame de deux voitures de 16 m y tient). gris : les volumes, pour caler la caméra et le plan ; les éléments viennent un par un (décidé le 09/12 : une station
# en service, mais déserte, la nuit ; un peu d'usure, sans en abuser).
#
# Élément 1, le mur carrelé et le sol (recherche : ville/scenes/5-quai-du-metro/recherche/1-mur-et-sol) :
#   A  comme la référence : des carreaux blancs de 20 × 20, une rangée sombre au pied ; un sol de dalles grises de 60 cm ; une
#      bande d'éveil gris foncé (deux rangées de plots) ; la bordure de pierre claire et chaude.
#   B  la descente continue : ses panneaux émaillés bleu nuit (90 × 60) et son soubassement de granit noir, ses dalles sombres de
#      30 cm ; une rangée de plots gris ; une bordure de granit clair.
#   C  les quais de Nagoya et de Tokyo : de petits carreaux crème (15 × 15), une bande vert Hotaru à 1,50 m, la couleur de la
#      ligne ; des dalles claires de 30 cm ; la ligne d'éveil jaune à 1 m du bord, sa barre côté quai ; une bordure grise.
# Dans les trois : au-dessus des carreaux (2,75 m), le mur peint sombre et la corniche ; quelques carreaux changés, un peu de
# crasse au pied du mur.
#
# Élément 2, les piliers et le plafond (plafond=A|B|C ; recherche : ville/scenes/5-quai-du-metro/recherche/2-piliers-et-plafond) :
#   A  comme la référence : des piliers carrés de 36 cm en béton peint grège, chanfreinés, une plaque sombre au numéro vert ;
#      la poutre de béton, sa goulotte et ses réglettes de deux tubes nus ; des caissons gris clair entre les poutres en
#      travers, une lampe en tôle suspendue dans chacun ; le noir au-dessus de la voie.
#   B  l'acier riveté de la ligne Ginza (1927) : des piliers en H vert bouteille, rivetés, sur platine boulonnée, des goussets ;
#      une poutre à âme pleine et ses raidisseurs, des poutres en I en travers ; des réglettes nues ; une plaque émaillée.
#   C  le Japon moderne (Osaka, Nagoya) : des piliers ronds de 50 cm gainés d'inox, une bague sombre aux deux bouts ; un
#      plafond suspendu de panneaux de 60 cm à 2,99 m, deux lignes de lumière encastrées, un bandeau blanc à filet vert côté
#      voie ; une plaque vert Hotaru.
# Les plaques numérotées (1 au pied de l'escalier, 12 au fond) : ville/textures/quai/<A|B|C>, par ville/outils/quai_faces.py ;
# plaque=A|B|C les pose sur n'importe quels piliers (sur C, cintrées).
# Élément 3, la voie (voie=A|B|C ; recherche : ville/scenes/5-quai-du-metro/recherche/3-la-voie), à l'écartement de 1,435 m, des
# rails de 50 kg/m (leur profil), le dessus du champignon poli, le reste rouillé ; dans les trois, la voie file dans les tunnels,
# leurs lampes chaudes tous les 10 m :
#   A  comme la référence et la ligne Ginza : des traverses de bois serrées (55 cm), leurs selles et leurs crampons, sur une
#      dalle sombre ; le troisième rail sur des isolateurs de porcelaine, sous sa planche ; le mur d'en face en béton sombre,
#      deux rangées de câbles sur des consoles ;
#   B  la voie sur dalle de Tokyo : des blocs de béton dans leurs bottes, au ras d'une dalle claire, une rigole au milieu ; le
#      rail de courant rigide en aluminium, suspendu sous les poutres ; un refuge sous le bord du quai ; le mur d'en face en
#      panneaux de béton, un chemin de câbles ;
#   C  le ballast : des traverses de béton, le troisième rail moderne, par-dessous, sous un capot ocre ; le mur d'en face
#      carrelé comme celui du quai.
# RETENUS le 09/12 : le mur et le sol A, les piliers et le plafond A, la plaque verte C (« pour les plaques, je choisis verte »).
# RETENUE le 11/12 : la voie A, comme la référence (« je choisis la A comme la référence »), avec ses réglettes.
# Le mobilier (élément 4) : quai_mobilier.py, A retenu le 11/12. Le mur du fond (élément 5) : quai_fond.py, B (Tokyo) retenu
# le 12/12 : la grille roulante à tubes, l'escalier droit, le panneau à diodes, le robinet d'incendie armé. La brume et la
# lumière (élément 6) : quai_lumiere.py, A (comme la référence, la poussière) retenue le 12/12. La rame (élément 7) :
# quai_rame.py, deux voitures de 15,2 m (le « Subway » coréen de Sketchfab, préparé par prepare_coreen.py, son avant à nous),
# en trois livrées.
# Les autres variantes restent dans le kit.
# Le reste (voie, mobilier) reste en volumes gris ; le mobilier suspendu s'accroche sous chaque plafond.
#
# usage : import quai ; quai.quai('gris'|'A'|'B'|'C', coll, plafond=None|'A'|'B'|'C', plaque='A'|'B'|'C') ; quai.camera_reference() ;
#         quai.camera_arrivee() ; quai.camera_mur() ; quai.camera_bord() ; quai.camera_pilier() ; quai.camera_plafond() ;
#         quai.quai(..., voie='A'|'B'|'C') ; quai.camera_voie() ; quai.camera_tunnel() ; quai.quai(..., rame='A'|'B'|'C') ;
#         quai.camera_rame() ;
#         quai.quai(..., mobilier='A'|'B'|'C') (quai_mobilier.py) ; quai.quai(..., lumiere='A'|'B'|'C') (quai_lumiere.py, élément 6) ; quai.camera_telephones() ; quai.camera_bancs() ; quai.camera_tableau()
import bpy, bmesh, json, math, os, random
from mathutils import Vector
import descente, murs, quai_mobilier, quai_fond, quai_lumiere, quai_rame
from descente import Lot, XG, XD, XC, Plan

# ── les mesures (la référence, à la vraie échelle) ──
LARGEUR = 6.90          # du mur au bord du quai
BANDE = 0.35            # la bande du bord (la référence : une bande claire, chaude)
BORD_VOIE = 1.85        # du bord du quai à l'axe de la voie
QUAI_RAIL = 1.10        # le quai au-dessus du haut du rail
VOIE_MUR = 2.30         # de l'axe de la voie au mur d'en face
ECART = 1.435           # l'écartement des rails
LONG = 33.4             # la longueur du quai (12/12 : 2 × les 16,7 m que montre la vue de la référence ; 80 m avant)
PAS = 6.80              # les piliers : leur pas, le dernier à 3,20 m du mur du fond, à 2,37 m du bord
FIN_PILIER = 3.20
RETRAIT_PILIER = 2.37
H_POUTRE = 3.00         # le dessous de la poutre sur les piliers
H_TRAVERSE = 3.45       # le dessous des poutres en travers (les caissons entre elles)
H_PLAFOND = 4.47        # le plafond (celui du bas de la descente)
TUNNEL = 3.00           # la hauteur des tunnels de la voie, au-dessus du quai
FROID = (0.80, 0.92, 1.00)                         # les tubes fluorescents
PENOMBRE = (0.055, 0.080, 0.105)                   # la pénombre du quai (la descente : bleu nuit)
CAMERA_REF = dict(recul=17.0, hauteur=1.0, lacet=38.43, lens=18.0, decalage_y=11 / 736)

def geometrie():
    cf = descente.config('D'); P = cf['P']
    Y_FIN, Z = P.y, P.z
    XE = XG + LARGEUR; XT = XE + BORD_VOIE; XF = XT + VOIE_MUR; YE = Y_FIN + LONG; ZR = Z - QUAI_RAIL; XP = XE - RETRAIT_PILIER
    piliers = []
    y = YE - FIN_PILIER
    while y > Y_FIN + 1.0: piliers.append(y); y -= PAS
    return dict(Y_FIN=Y_FIN, Z=Z, XE=XE, XT=XT, XF=XF, YE=YE, ZR=ZR, XP=XP, XG=XG, piliers=sorted(piliers))

def mats_gris():
    mt = murs.materiau
    return dict(mur=mt('quai_gris_mur', (0.62, 0.62, 0.62), 0.8), sol=mt('quai_gris_sol', (0.50, 0.50, 0.50), 0.7),
                bord=mt('quai_gris_bord', (0.74, 0.74, 0.74), 0.7), beton=mt('quai_gris_beton', (0.40, 0.40, 0.40), 0.9),
                voie=mt('quai_gris_voie', (0.15, 0.15, 0.15), 0.9), rail=mt('quai_gris_rail', (0.38, 0.38, 0.38), 0.4),
                meuble=mt('quai_gris_meuble', (0.55, 0.55, 0.55), 0.6), fonce=mt('quai_gris_fonce', (0.08, 0.08, 0.08), 0.9),
                lampe=descente.emission('quai_lampe', FROID, 6.0), vert=descente.emission('quai_vert', (0.2, 1.0, 0.45), 3.0))

# ── élément 1 : le mur carrelé et le sol ──
def mats_mur_sol(var, Z):
    mt = murs.materiau
    haut = mt('quai_haut', (0.13, 0.14, 0.15), 0.8, sale=((0.09, 0.10, 0.10), 0.3))           # le mur peint, au-dessus des carreaux
    if var == 'A':
        return dict(haut=haut,
            carreau=mt('quai_A_carreau', (0.70, 0.74, 0.73), 0.25, pied=(0.6, 0.30, (0.50, 0.52, 0.50)), sale=((0.60, 0.63, 0.61), 0.25), base=Z),
            autre=mt('quai_A_carreau_change', (0.76, 0.76, 0.70), 0.25, pied=(0.6, 0.30, (0.52, 0.52, 0.48)), base=Z),
            joint=mt('quai_A_joint', (0.20, 0.21, 0.21), 0.8), pied=mt('quai_A_carreau_pied', (0.07, 0.075, 0.08), 0.35),
            dalle=mt('quai_A_dalle', (0.23, 0.24, 0.24), 0.45, sale=((0.16, 0.17, 0.17), 0.35)),
            dalle_joint=mt('quai_A_dalle_joint', (0.10, 0.10, 0.10), 0.9),
            eveil=mt('quai_A_eveil', (0.16, 0.16, 0.17), 0.6, sale=((0.11, 0.11, 0.11), 0.3)),
            bordure=mt('quai_A_bordure', (0.52, 0.42, 0.26), 0.55, sale=((0.36, 0.29, 0.19), 0.35)),
            bordure_joint=mt('quai_A_bordure_joint', (0.12, 0.10, 0.08), 0.9))
    if var == 'B':
        return dict(haut=haut,
            carreau=mt('quai_B_panneau', (0.21, 0.26, 0.37), 0.35, pied=(0.5, 0.25, (0.15, 0.18, 0.24)), sale=((0.17, 0.20, 0.27), 0.2), base=Z),
            autre=mt('quai_B_panneau_change', (0.23, 0.28, 0.38), 0.35, base=Z),
            joint=mt('quai_B_joint', (0.05, 0.055, 0.065), 0.7), pied=murs.granit('de_A_granit'),
            dalle=mt('de_A_dalle', (0.29, 0.29, 0.30), 0.4, sale=((0.2, 0.2, 0.2), 0.3)),
            dalle_joint=mt('de_A_dalle_joint', (0.10, 0.10, 0.10), 0.9),
            eveil=mt('quai_B_eveil', (0.46, 0.47, 0.48), 0.4, sale=((0.32, 0.32, 0.33), 0.3)),
            bordure=mt('quai_B_bordure', (0.58, 0.58, 0.57), 0.45, sale=((0.40, 0.40, 0.39), 0.35)),
            bordure_joint=mt('quai_B_bordure_joint', (0.12, 0.12, 0.12), 0.9))
    return dict(haut=haut,
        carreau=mt('quai_C_carreau', (0.78, 0.76, 0.68), 0.25, pied=(0.6, 0.30, (0.56, 0.54, 0.48)), sale=((0.66, 0.64, 0.57), 0.25), base=Z),
        autre=mt('quai_C_carreau_change', (0.80, 0.80, 0.76), 0.25, base=Z),
        frise=mt('quai_C_frise', (0.10, 0.42, 0.30), 0.25),
        joint=mt('quai_C_joint', (0.42, 0.41, 0.38), 0.8), pied=mt('quai_C_carreau_pied', (0.30, 0.30, 0.30), 0.35),
        dalle=mt('quai_C_dalle', (0.44, 0.43, 0.40), 0.45, sale=((0.32, 0.31, 0.29), 0.35)),
        dalle_joint=mt('quai_C_dalle_joint', (0.22, 0.22, 0.21), 0.9),
        eveil=mt('quai_C_eveil', (0.80, 0.60, 0.05), 0.5, sale=((0.52, 0.40, 0.08), 0.3)),
        bordure=mt('quai_C_bordure', (0.42, 0.42, 0.41), 0.6, sale=((0.30, 0.30, 0.29), 0.35)),
        bordure_joint=mt('quai_C_bordure_joint', (0.12, 0.12, 0.12), 0.9))

# W × H les carreaux (ou panneaux), j leurs joints, zo l'origine des rangées (au-dessus du quai ; None : celles de la descente) ;
# rang_pied : la première rangée, sombre ; plinthe : un soubassement de granit ; frise : la bande de couleur (de, à) ;
# pas : les dalles du sol ; eveil : (retrait depuis la bordure, largeur, plots|barre) ; bordure : la longueur de ses pierres
MUR_SOL = dict(
    A=dict(W=0.20, H=0.20, j=0.004, zo=0.0, rang_pied=0.20, pas=0.60, eveil=(0.0, 0.60, 'plots'), bordure=0.90),
    B=dict(W=0.90, H=0.60, j=0.012, zo=None, plinthe=0.13, pas=0.30, eveil=(0.0, 0.30, 'plots'), bordure=0.60),
    C=dict(W=0.15, H=0.15, j=0.004, zo=0.0, rang_pied=0.15, frise=(1.50, 1.80), pas=0.30, eveil=(0.60, 0.30, 'barre'),
           bordure=0.90))
H_CARREAUX = 2.75                                   # le haut des carreaux, sous la corniche

def _plots(L, m, x0, y0, z, barre=False):
    """Une dalle d'éveil de 30 × 30 posée à z : 5 × 5 plots, ou 4 × 5 plots et une barre côté quai (côté −x) ; 5 mm de haut."""
    L.face(m, [(x0 + 0.002, y0 + 0.002, z), (x0 + 0.298, y0 + 0.002, z), (x0 + 0.298, y0 + 0.298, z), (x0 + 0.002, y0 + 0.298, z)], (0, 0, 1))
    for i in range(1 if barre else 0, 5):
        for jj in range(5):
            cx, cy = x0 + 0.03 + 0.06 * i, y0 + 0.03 + 0.06 * jj
            L.prisme(m, [(cx + 0.0115 * math.cos(a), cy + 0.0115 * math.sin(a), z) for a in (2 * math.pi * q / 8 for q in range(8))],
                     (0, 0, 0.005))
    if barre: L.boite(m, x0 + 0.022, x0 + 0.038, y0 + 0.02, y0 + 0.28, z, z + 0.005)

def mur_et_sol(var, L, g, rng):
    """Le mur de gauche carrelé (et les deux bouts), le sol, la bande d'éveil, la bordure ; le reste reste en volumes gris."""
    Y_FIN, Z, XE, YE = g['Y_FIN'], g['Z'], g['XE'], g['YE']
    M = mats_mur_sol(var, Z); cf = MUR_SOL[var]; MG = mats_gris()
    zo = -10.0 if cf['zo'] is None else Z + cf['zo']                  # B : les rangées des panneaux de la descente
    uo = descente.Y0 if var == 'B' else Y_FIN
    z0 = Z + cf.get('plinthe', 0.0); z1 = Z + H_CARREAUX
    def couleur(u, z):
        if 'rang_pied' in cf and z < Z + cf['rang_pied']: return M['pied']
        if 'frise' in cf and Z + cf['frise'][0] < z < Z + cf['frise'][1]: return M['frise']
        return M['autre'] if rng.random() < 0.012 else None           # quelques carreaux changés
    def carreler(P_, a, b, bas, haut, u_o):
        descente.paroi(L, P_, a, b, [(a, bas), (b, bas)], [(a, haut), (b, haut)], M['carreau'], M['joint'], cf['W'], cf['H'], cf['j'],
                       u_o, zo, rng, k=0.03, couleur=couleur)
    def plinthe(P_, a, b):
        if 'plinthe' in cf:
            L.prisme(M['pied'], [P_.pt(a, Z, 0.0), P_.pt(b, Z, 0.0), P_.pt(b, Z + cf['plinthe'], 0.0), P_.pt(a, Z + cf['plinthe'], 0.0)],
                     Vector(P_.n) * 0.010)
    # le mur de gauche : les carreaux, puis le mur peint sombre jusqu'au plafond ; derrière les joints, le mur (6 mm en retrait)
    G = Plan('G', XG)
    carreler(G, Y_FIN, YE, z0, z1, uo); plinthe(G, Y_FIN, YE)
    L.boite(MG['beton'], XG - 0.30, XG - 0.006, Y_FIN, YE, Z - 0.40, z1)
    L.boite(M['haut'], XG - 0.30, XG, Y_FIN, YE, z1, Z + H_PLAFOND)
    L.boite(M['haut'], XG, XG + 0.12, Y_FIN, YE, Z + 2.75, Z + 2.90)                               # la corniche
    # le retour au pied de l'escalier (y = Y_FIN, tourné vers le quai), 6 mm devant la coque de la descente
    R = Plan('R', Y_FIN + 0.006)
    carreler(R, XD, XE, z0, z1, XD); plinthe(R, XD, XE)
    L.boite(MG['beton'], XD + 0.40, XE, Y_FIN - 0.30, Y_FIN, Z - 0.40, z1)
    L.boite(M['haut'], XD + 0.40, XE, Y_FIN - 0.30, Y_FIN + 0.006, z1, Z + H_PLAFOND)
    # le mur du fond (y = YE), autour de la sortie
    xs0, xs1, hs = XG + 1.20, XG + 4.20, 2.60
    F = Plan('F', YE)
    for a, b, bas in ((XG, xs0, z0), (xs1, XE, z0), (xs0, xs1, Z + hs)):
        carreler(F, a, b, bas, z1, XG)
    plinthe(F, XG, xs0); plinthe(F, xs1, XE)
    for a, b, c in ((XG - 0.30, xs0, Z - 0.40), (xs1, XE, Z - 0.40), (xs0, xs1, Z + hs)):
        L.boite(MG['beton'], a, b, YE + 0.006, YE + 0.30, c, z1)
    L.boite(M['haut'], XG - 0.30, XE, YE, YE + 0.30, z1, Z + H_PLAFOND)
    # le sol : la dalle, ses dalles (alignées sur la bordure), la bande d'éveil, la bordure
    xb = XE - BANDE                                                    # le bord intérieur de la bordure
    ev0, ev_l, sorte = cf['eveil']; xe1 = xb - ev0; xe0 = xe1 - ev_l
    L.boite(MG['sol'], XG, xb, Y_FIN, YE, Z - 0.40, Z - 0.004)
    for a, b in ((XG, xe0), (xe1, xb)):
        if b - a > 0.01: descente.dallage(L, M['dalle'], M['dalle_joint'], a, b, Y_FIN, YE, Z, Z, cf['pas'], 0.005, rng, k=0.05, ox=xb, oy=Y_FIN)
    L.face(M['dalle_joint'], [(xe0, Y_FIN, Z - 0.002), (xe1, Y_FIN, Z - 0.002), (xe1, YE, Z - 0.002), (xe0, YE, Z - 0.002)], (0, 0, 1))
    n = int((YE - Y_FIN) / 0.30)
    for k in range(n):
        x = xe0
        while x < xe1 - 0.01:
            _plots(L, M['eveil'], x, Y_FIN + 0.30 * k, Z, barre=(sorte == 'barre' and abs(x - xe0) < 1e-6)); x += 0.30
    L.face(M['eveil'], [(xe0 + 0.002, Y_FIN + 0.30 * n + 0.002, Z), (xe1 - 0.002, Y_FIN + 0.30 * n + 0.002, Z), (xe1 - 0.002, YE, Z),
                        (xe0 + 0.002, YE, Z)], (0, 0, 1))
    # la bordure : des pierres de BANDE × long, leur dessus et leur nez (10 cm) ; les joints 3 mm derrière
    L.boite(MG['beton'], xb, XE - 0.003, Y_FIN, YE, Z - 0.40, Z - 0.003)
    L.face(M['bordure_joint'], [(XE - 0.003, Y_FIN, Z - 0.10), (XE - 0.003, YE, Z - 0.10), (XE - 0.003, YE, Z - 0.003),
                                (XE - 0.003, Y_FIN, Z - 0.003)], (1, 0, 0))
    lg = cf['bordure']; y = Y_FIN
    while y < YE - 1e-6:
        a, b = y + (0.003 if y > Y_FIN else 0), min(YE, y + lg) - (0.003 if y + lg < YE else 0)
        t = murs._teinte(rng, 0.05)
        L.face(M['bordure'], [(xb + 0.003, a, Z), (XE, a, Z), (XE, b, Z), (xb + 0.003, b, Z)], (0, 0, 1), t)
        L.face(M['bordure'], [(XE, a, Z - 0.10), (XE, b, Z - 0.10), (XE, b, Z), (XE, a, Z)], (1, 0, 0), t)
        y += lg

PUISSANCE = dict(tube=45.0, caisson=70.0, voie=80.0)
GAIN, PIED = 0.55, 0.20                            # leur lumière dans le rendu animé (rendu_2d.abri) : le gain, et le pied de
                                                   # courbe qui garde le noir où la lumière manque (le plafond sur la voie)

def lampe(coll, nom, centre, long, larg, puissance, couleur=FROID, le_long_de_y=True):
    """Une vraie lampe (rectangulaire, vers le bas) : le rendu animé lit sa lumière directe, avec ses ombres (objets « reel »)."""
    d = bpy.data.lights.new(nom, 'AREA'); d.shape = 'RECTANGLE'; d.size = long; d.size_y = larg
    d.energy = puissance; d.color = couleur
    try: d.use_shadow = True
    except Exception: pass
    o = bpy.data.objects.new(nom, d); coll.objects.link(o); o.location = centre
    o.rotation_euler = (0, 0, math.pi / 2 if le_long_de_y else 0)
    return o

# ── élément 2 : les piliers et le plafond (recherche : ville/scenes/5-quai-du-metro/recherche/2-piliers-et-plafond) ──
PLAFONDS = ('A', 'B', 'C')
Z_SUSPENDU = 2.99                                   # C : le plafond suspendu, au-dessus du quai
TEXTURES_QUAI = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'textures', 'quai'))

def mats_plafond(var, Z):
    mt = murs.materiau
    M = dict(noir=mt('quai_plafond_noir', (0.022, 0.024, 0.026), 0.9),                       # au-dessus de la voie
             tube=descente.emission('quai_tube', FROID, 9.0), diffuseur=descente.emission('quai_diffuseur', (0.90, 0.96, 1.0), 5.0),
             fer=mt('quai_fer', (0.16, 0.16, 0.16), 0.55), douille=mt('quai_douille', (0.80, 0.80, 0.78), 0.5),
             plaques=dict(A=mt('quai_plaque_sombre', (0.05, 0.045, 0.04), 0.5), B=mt('quai_plaque_email', (0.80, 0.79, 0.75), 0.4),
                          C=mt('quai_plaque_verte', (0.027, 0.26, 0.155), 0.4)))      # (le chant des plaques : C au vert Hotaru)
    if var == 'A':
        M.update(pilier=mt('quai_pA_pilier', (0.50, 0.47, 0.41), 0.8, pied=(0.9, 0.35, (0.30, 0.28, 0.25)), sale=((0.40, 0.37, 0.32), 0.3), base=Z),
                 poutre=mt('quai_pA_poutre', (0.44, 0.42, 0.38), 0.85, sale=((0.33, 0.31, 0.28), 0.3)),
                 plafond=mt('quai_pA_plafond', (0.40, 0.40, 0.39), 0.9, sale=((0.30, 0.30, 0.29), 0.3)),
                 goulotte=mt('quai_pA_goulotte', (0.30, 0.30, 0.29), 0.6),
                 tole=mt('quai_pA_tole', (0.62, 0.62, 0.60), 0.5))
    elif var == 'B':
        acier = mt('quai_pB_acier', (0.07, 0.15, 0.11), 0.5, pied=(0.6, 0.30, (0.045, 0.08, 0.06)), sale=((0.05, 0.11, 0.08), 0.3), base=Z)
        M.update(pilier=acier, poutre=acier, platine=mt('quai_pB_platine', (0.10, 0.10, 0.10), 0.6),
                 noir_acier=mt('quai_pB_acier_noir', (0.03, 0.035, 0.035), 0.6),
                 plafond=mt('quai_pB_plafond', (0.48, 0.46, 0.40), 0.9, sale=((0.36, 0.34, 0.30), 0.35)),
                 tole=mt('quai_pB_tole', (0.55, 0.55, 0.53), 0.5))
    else:
        M.update(pilier=mt('quai_pC_inox', (0.58, 0.60, 0.61), 0.25), bague=mt('quai_pC_bague', (0.10, 0.10, 0.11), 0.4),
                 panneau=mt('quai_pC_panneau', (0.62, 0.62, 0.60), 0.45, sale=((0.52, 0.52, 0.50), 0.2)),
                 joint=mt('quai_pC_joint', (0.12, 0.12, 0.12), 0.9), gorge=mt('quai_pC_gorge', (0.70, 0.70, 0.68), 0.5),
                 bandeau=mt('quai_pC_bandeau', (0.72, 0.72, 0.70), 0.4), filet=mt('quai_pC_filet', (0.10, 0.42, 0.30), 0.3),
                 beton=mt('quai_pC_beton', (0.30, 0.30, 0.30), 0.9))
    return M

def mat_plaque(var, n):
    """La plaque numérotée d'un pilier (ville/textures/quai/<var>/pilier_NN.png, par ville/outils/quai_faces.py)."""
    nom = f'quai_plaque_{var}_{n:02d}'
    if nom in murs.M: return murs.M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree; b = next(k for k in nt.nodes if k.type == 'BSDF_PRINCIPLED')
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(TEXTURES_QUAI, var, f'pilier_{n:02d}.png'))
    im.interpolation = 'Cubic'
    nt.links.new(im.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.35
    if var == 'C': nt.links.new(im.outputs['Alpha'], b.inputs['Alpha'])      # (ses coins arrondis)
    murs.M[nom] = m; return m

def _plaque(coll, nom, m, c, n, w, h, r=None):
    """Une face imprimée de w × h centrée en c, tournée vers n (±x ou ±y), avec ses UV ; r : cintrée sur un cylindre de ce rayon
    (son axe à r derrière c), en 8 facettes."""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new('UVMap')
    c, n = Vector(c), Vector(n); dr = Vector((0, 0, 1)).cross(n)                   # la droite de l'image, vue de face
    def pt(t, s):
        if not r: return c + dr * ((t - 0.5) * w) + Vector((0, 0, (s - 0.5) * h))
        a = (t - 0.5) * w / r
        return c - n * r + (n * math.cos(a) + dr * math.sin(a)) * r + Vector((0, 0, (s - 0.5) * h))
    k = 8 if r else 1
    for i in range(k):
        t0, t1 = i / k, (i + 1) / k
        f = bm.faces.new([bm.verts.new(pt(t0, 0)), bm.verts.new(pt(t1, 0)), bm.verts.new(pt(t1, 1)), bm.verts.new(pt(t0, 1))])
        for l, q in zip(f.loops, ((t0, 0), (t1, 0), (t1, 1), (t0, 1))): l[uv].uv = q
    bm.normal_update()
    for f in bm.faces:
        if f.normal.dot(n) < 0: f.normal_flip()
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free(); me.materials.append(m)
    o = bpy.data.objects.new(nom, me); coll.objects.link(o); return o

def _boite_plate(c, n, w, h, ep):
    """Les bornes (x0, x1, y0, y1, z0, z1) d'une plaque de w × h et d'épaisseur ep posée en c sur une face de normale n (±x, ±y)."""
    if abs(n.x) > 0.5:
        x0, x1 = sorted((c.x, c.x + n.x * ep)); return (x0, x1, c.y - w / 2, c.y + w / 2, c.z - h / 2, c.z + h / 2)
    y0, y1 = sorted((c.y, c.y + n.y * ep)); return (c.x - w / 2, c.x + w / 2, y0, y1, c.z - h / 2, c.z + h / 2)

def _rivet(L, m, c, axe, r=0.011, h=0.007):
    """Une tête de rivet : un octogone de rayon r, extrudé de h, posé en c sur une face de normale axe."""
    a = Vector(axe); u = Vector((0, 0, 1)) if abs(a.z) < 0.5 else Vector((1, 0, 0)); v = a.cross(u)
    L.prisme(m, [Vector(c) + (u * math.cos(t) + v * math.sin(t)) * r for t in (math.pi * q / 4 for q in range(8))], a * h)

def _tubes(L, M, x, y, z, ecart=0.035, long=1.20, r=0.013):
    """Deux tubes nus de long (T8 : 26 mm), à ±ecart de x, et leurs douilles ; le haut des douilles à z (contre leur support)."""
    zt = z - 0.002 - r                                                # l'axe des tubes, 2 mm sous le support
    for s in (-1, 1):
        L.tube(M['tube'], [(x + s * ecart, y - long / 2 + 0.03, zt), (x + s * ecart, y + long / 2 - 0.03, zt)], r, 10)
        for e in (-1, 1):
            y0, y1 = sorted((y + e * (long / 2 - 0.03), y + e * long / 2))
            L.boite(M['douille'], x + s * ecart - 0.016, x + s * ecart + 0.016, y0, y1, zt - r - 0.004, z)
    return zt - r                                                     # le dessous des tubes

PLAQUES = ('A', 'B', 'C')
PLAQUE = 'C'                                        # retenue le 09/12 : la plaque verte aux coins arrondis, le chiffre blanc

def _poser_plaque(L, M, coll, nom, style, k, c, n):
    """La plaque numérotée k, posée en c sur une face plane de normale n : A sombre (21 × 27 cm, 12 mm), B émaillée (22 × 22 cm,
    4 mm), C verte aux coins arrondis (22 × 22 cm, rayon 22 mm, 4 mm) ; l'image 0,5 mm devant."""
    c, n = Vector(c), Vector(n); m = M['plaques'][style]
    if style == 'A':
        L.boite(m, *_boite_plate(c, n, 0.21, 0.27, 0.012)); _plaque(coll, nom, mat_plaque('A', k), c + n * 0.0125, n, 0.20, 0.26)
    elif style == 'B':
        L.boite(m, *_boite_plate(c, n, 0.22, 0.22, 0.004)); _plaque(coll, nom, mat_plaque('B', k), c + n * 0.0045, n, 0.22, 0.22)
    else:
        dr = Vector((0, 0, 1)).cross(n); h, rc = 0.11, 0.022; pts = []
        for cx, cz, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
            for q in range(5):
                t = math.radians(a0 + 22.5 * q)
                pts.append(c + dr * (cx * (h - rc) + rc * math.cos(t)) + Vector((0, 0, cz * (h - rc) + rc * math.sin(t))))
        L.prisme(m, pts, n * 0.004); _plaque(coll, nom, mat_plaque('C', k), c + n * 0.0045, n, 0.22, 0.22)

def _pilier(var, L, M, coll, k, XP, yp, Z, zp, rng, plaque=PLAQUE):
    mp = mat_plaque(plaque, k)
    if var == 'A':                                                     # béton enduit, 36 cm, chanfreiné
        a, ch = 0.18, 0.02
        L.prisme(M['pilier'], [(XP - a + ch, yp - a, Z), (XP + a - ch, yp - a, Z), (XP + a, yp - a + ch, Z), (XP + a, yp + a - ch, Z),
                               (XP + a - ch, yp + a, Z), (XP - a + ch, yp + a, Z), (XP - a, yp + a - ch, Z), (XP - a, yp - a + ch, Z)],
                 (0, 0, zp - Z), murs._teinte(rng, 0.04))
        for n in ((1, 0, 0), (0, -1, 0)):                              # la plaque, côté voie et côté escalier
            n = Vector(n)
            _poser_plaque(L, M, coll, f'quai_plaque_{k:02d}_{"x" if n.x else "y"}', plaque, k, Vector((XP, yp, Z + 2.10)) + n * a, n)
    elif var == 'B':                                                   # un profilé en H riveté, sur sa platine
        L.boite(M['platine'], XP - 0.24, XP + 0.24, yp - 0.24, yp + 0.24, Z, Z + 0.03)
        for sx in (-1, 1):
            for sy in (-1, 1):
                L.prisme(M['platine'], [(XP + sx * 0.20 + 0.018 * math.cos(t), yp + sy * 0.20 + 0.018 * math.sin(t), Z + 0.03)
                                        for t in (math.pi * q / 3 for q in range(6))], (0, 0, 0.02))
        z0, zpl = Z + 0.03, Z + 2.10
        for y0, y1 in ((yp - 0.15, yp - 0.13), (yp + 0.13, yp + 0.15)):              # les ailes
            L.boite(M['pilier'], XP - 0.15, XP + 0.15, y0, y1, z0, zp)
        L.boite(M['pilier'], XP - 0.0075, XP + 0.0075, yp - 0.13, yp + 0.13, z0, zp)   # l'âme
        for sy in (-1, 1):
            z = Z + 0.25
            while z < zp - 0.10:                                       # deux files de rivets sur chaque aile (pas sous la plaque)
                if abs(z - zpl) > 0.14:
                    for sx in (-1, 1): _rivet(L, M['pilier'], (XP + sx * 0.10, yp + sy * 0.15, z), (0, sy, 0))
                z += 0.15
            L.prisme(M['pilier'], [(XP - 0.006, yp + sy * 0.15, zp - 0.40), (XP - 0.006, yp + sy * 0.15, zp),
                                   (XP - 0.006, yp + sy * 0.50, zp)], (0.012, 0, 0))      # le gousset, sous la poutre
            n = Vector((0, sy, 0))                                                          # la plaque, sur l'aile
            _poser_plaque(L, M, coll, f'quai_plaque_{k:02d}_{"p" if sy > 0 else "m"}', plaque, k, Vector((XP, yp + sy * 0.15, zpl)), n)
    else:                                                              # rond, 50 cm, gainé d'inox, une bague sombre aux deux bouts
        zs = Z + Z_SUSPENDU
        def rond(r, z0, z1, m):
            L.prisme(m, [(XP + r * math.cos(t), yp + r * math.sin(t), z0) for t in (2 * math.pi * q / 32 for q in range(32))], (0, 0, z1 - z0))
        rond(0.27, Z, Z + 0.10, M['bague']); rond(0.25, Z + 0.10, zs - 0.05, M['pilier']); rond(0.27, zs - 0.05, zs - 0.001, M['bague'])
        for n in ((0, -1, 0), (0, 1, 0)):                              # dos à dos, face au quai dans les deux sens
            n = Vector(n)
            _plaque(coll, f'quai_plaque_{k:02d}_{"m" if n.y < 0 else "p"}', mp, Vector((XP, yp, Z + 2.20)) + n * 0.253, n, 0.22, 0.22, r=0.253)

def _plafond_panneaux(C, M, a, b, ya, yb, zs, rng, pas=0.60, j=0.006):
    """C : des panneaux de pas × pas tournés vers le bas entre x = a et b (la trame part du mur) ; le joint sombre 3 mm au-dessus."""
    C.face(M['joint'], [(a, ya, zs + 0.003), (b, ya, zs + 0.003), (b, yb, zs + 0.003), (a, yb, zs + 0.003)], (0, 0, -1))
    for i in range(math.floor((a - XG) / pas), math.ceil((b - XG) / pas)):
        x0, x1 = max(a, XG + i * pas + j / 2), min(b, XG + (i + 1) * pas - j / 2)
        if x1 - x0 < 0.004: continue
        for q in range(math.ceil((yb - ya) / pas)):
            y0, y1 = ya + q * pas + j / 2, min(yb, ya + (q + 1) * pas - j / 2)
            if y1 - y0 < 0.004: continue
            C.face(M['panneau'], [(x0, y0, zs), (x1, y0, zs), (x1, y1, zs), (x0, y1, zs)], (0, 0, -1), murs._teinte(rng, 0.03))

def piliers_et_plafond(var, L, C, g, coll, plaque=PLAQUE):
    """Les piliers, la poutre qui les porte, les poutres en travers, le plafond, les luminaires et leurs vraies lampes. Rend
    dessous(x, y) : le dessous du plafond (ou de ce qui pend) au-dessus d'un point, pour y accrocher le mobilier."""
    Y_FIN, Z, XE, XF, YE, XP = g['Y_FIN'], g['Z'], g['XE'], g['XF'], g['YE'], g['XP']
    M = mats_plafond(var, Z); rng = random.Random(9)
    zp, zt, zh = Z + H_POUTRE, Z + H_TRAVERSE, Z + H_PLAFOND
    P = g['piliers']; traverses = [Y_FIN + 0.20] + P
    bords = [Y_FIN + 0.40] + P + [YE]
    xm = (XG + XP) / 2
    for k, yp in enumerate(P, 1): _pilier(var, L, M, coll, k, XP, yp, Z, zp, rng, plaque)
    # ── la poutre, les poutres en travers, le plafond ──
    if var == 'A':
        C.boite(M['poutre'], XP - 0.22, XP + 0.22, Y_FIN, YE, zp, zh)
        for yt in traverses:
            C.boite(M['plafond'], XG, XP - 0.22, yt - 0.20, yt + 0.20, zt, zh)
            C.boite(M['noir'], XP + 0.22, XF, yt - 0.20, yt + 0.20, zt, zh)
        for a, b in zip([Y_FIN + 0.10] + [p + 0.19 for p in P], [p - 0.19 for p in P] + [YE - 0.05]):
            C.boite(M['goulotte'], XP - 0.09, XP + 0.09, a, b, zp - 0.07, zp)                    # la goulotte des tubes
        C.boite(M['plafond'], XG - 0.30, XP, Y_FIN, YE + 0.30, zh, zh + 0.30)
        C.boite(M['noir'], XP, XF + 0.30, Y_FIN, YE + 0.30, zh, zh + 0.30)
    elif var == 'B':
        e = 0.025
        C.boite(M['poutre'], XP - 0.20, XP + 0.20, Y_FIN, YE, zp, zp + e)                          # la semelle basse
        C.boite(M['poutre'], XP - 0.008, XP + 0.008, Y_FIN, YE, zp + e, zh - e)                    # l'âme
        C.boite(M['poutre'], XP - 0.20, XP + 0.20, Y_FIN, YE, zh - e, zh)                          # la semelle haute
        y = Y_FIN + 0.15
        while y < YE - 0.10:                                          # les rivets sous la semelle basse (pas sur les piliers)
            if all(abs(y - p) > 0.20 for p in P):
                for sx in (-1, 1): _rivet(C, M['poutre'], (XP + sx * 0.14, y, zp), (0, 0, -1))
            y += 0.15
        for a, b in zip(bords, bords[1:]):                            # les raidisseurs de l'âme, quatre par travée
            for q in range(1, 4 if b - a > 4 else 2):
                ys = a + (b - a) * q / (4 if b - a > 4 else 2)
                for x0, x1 in ((XP + 0.008, XP + 0.19), (XP - 0.19, XP - 0.008)):
                    C.boite(M['poutre'], x0, x1, ys - 0.006, ys + 0.006, zp + e, zh - e)
        for yt in traverses:                                          # les poutres en I en travers, jusqu'à l'âme de la poutre
            for x0, x1, xa, xb, m in ((XG, XP - 0.20, XG, XP - 0.008, M['poutre']), (XP + 0.20, XF, XP + 0.008, XF, M['noir_acier'])):
                C.boite(m, x0, x1, yt - 0.15, yt + 0.15, zt, zt + 0.02)
                C.boite(m, xa, xb, yt - 0.008, yt + 0.008, zt + 0.02, zh - e)
                C.boite(m, x0, x1, yt - 0.15, yt + 0.15, zh - e, zh)
        C.boite(M['plafond'], XG - 0.30, XP, Y_FIN, YE + 0.30, zh, zh + 0.30)
        C.boite(M['noir'], XP, XF + 0.30, Y_FIN, YE + 0.30, zh, zh + 0.30)
    else:
        zs = Z + Z_SUSPENDU; xb = XE - 0.30                           # le plafond suspendu, du mur au bandeau (30 cm avant le bord)
        lignes = (XG + 1.55, XP + 1.00); lg = 0.20                    # les deux lignes de lumière (leur axe, leur largeur)
        bandes = [(x - lg / 2, x + lg / 2) for x in lignes]
        for a, b in ((XG, bandes[0][0]), (bandes[0][1], bandes[1][0]), (bandes[1][1], xb - 0.04)):
            _plafond_panneaux(C, M, a, b, Y_FIN, YE, zs, rng)
        for a, b in bandes:                                           # les gorges, leurs diffuseurs 3 cm plus haut
            C.face(M['diffuseur'], [(a, Y_FIN, zs + 0.03), (b, Y_FIN, zs + 0.03), (b, YE, zs + 0.03), (a, YE, zs + 0.03)], (0, 0, -1))
            for x, sens in ((a, 1), (b, -1)):
                C.face(M['gorge'], [(x, Y_FIN, zs), (x, YE, zs), (x, YE, zs + 0.03), (x, Y_FIN, zs + 0.03)], (sens, 0, 0))
        C.boite(M['bandeau'], xb - 0.04, xb, Y_FIN, YE, Z + 2.70, zs)                              # le bandeau, côté voie
        C.boite(M['bandeau'], xb, xb + 0.04, Y_FIN, YE, Z + 2.70, zh)
        for x, sens in ((xb + 0.0405, 1), (xb - 0.0405, -1)):                                      # son filet vert Hotaru
            C.face(M['filet'], [(x, Y_FIN, Z + 2.76), (x, YE, Z + 2.76), (x, YE, Z + 2.81), (x, Y_FIN, Z + 2.81)], (sens, 0, 0))
        for yt in traverses:
            C.boite(M['noir'], xb + 0.04, XF, yt - 0.20, yt + 0.20, zt, zh)
        C.boite(M['beton'], XG - 0.30, xb, Y_FIN, YE + 0.30, zh, zh + 0.30)
        C.boite(M['noir'], xb, XF + 0.30, Y_FIN, YE + 0.30, zh, zh + 0.30)
    # ── les luminaires et leurs vraies lampes : sous la poutre (A, B) ou dans la ligne du milieu (C), quatre par travée ──
    marge = dict(A=0.25, B=0.55, C=0.30)[var]                            # (B : après les goussets)
    for a, b in zip(bords, bords[1:]):
        ma = -0.25 if a == bords[0] else marge; mb = 0.10 if b == YE else marge       # (le premier : jusqu'au mur du bout)
        n = max(1, round((b - a) / 1.70)); pas = (b - mb - a - ma) / n; ym = (a + b) / 2
        for q in range(n):
            yc = a + ma + pas * (q + 0.5)
            if var == 'A':
                zb = _tubes(C, M, XP, yc, zp - 0.07)
                lampe(coll, f'quai_tube_{len(coll.objects)}', (XP, yc, zb - 0.004), 1.20, 0.12, PUISSANCE['tube'])
            elif var == 'B':
                C.boite(M['tole'], XP - 0.05, XP + 0.05, yc - 0.63, yc + 0.63, zp - 0.05, zp)          # la réglette, sous la semelle
                zb = _tubes(C, M, XP, yc, zp - 0.05, ecart=0.022)
                lampe(coll, f'quai_tube_{len(coll.objects)}', (XP, yc, zb - 0.004), 1.20, 0.10, PUISSANCE['tube'])
            else:
                lampe(coll, f'quai_ligne_{len(coll.objects)}', (lignes[1], yc, Z + Z_SUSPENDU + 0.02), 1.20, 0.18, PUISSANCE['tube'])
        if var == 'A':                                                # dans le caisson : la lampe en tôle et son diffuseur, deux tiges
            C.boite(M['tole'], xm - 0.16, xm + 0.16, ym - 0.66, ym + 0.66, Z + 3.30, Z + 3.38)
            C.boite(M['diffuseur'], xm - 0.13, xm + 0.13, ym - 0.62, ym + 0.62, Z + 3.285, Z + 3.30)
            for s in (-1, 1): C.tube(M['fer'], [(xm, ym + s * 0.5, Z + 3.38), (xm, ym + s * 0.5, zh)], 0.008, 6)
            lampe(coll, f'quai_caisson_{len(coll.objects)}', (xm, ym, Z + 3.28), 1.20, 0.24, PUISSANCE['caisson'])
        elif var == 'B':                                              # une réglette nue sur deux chaînettes
            C.boite(M['tole'], xm - 0.05, xm + 0.05, ym - 0.63, ym + 0.63, Z + 3.33, Z + 3.38)
            zb = _tubes(C, M, xm, ym, Z + 3.33, ecart=0.022)
            for s in (-1, 1): C.tube(M['fer'], [(xm, ym + s * 0.5, Z + 3.38), (xm, ym + s * 0.5, zh)], 0.005, 6)
            lampe(coll, f'quai_caisson_{len(coll.objects)}', (xm, ym, zb - 0.004), 1.20, 0.10, PUISSANCE['caisson'])
        else:                                                         # la ligne côté mur : deux lampes par travée
            for q in ((0.25, 0.75) if b - a > 4 else (0.5,)):
                lampe(coll, f'quai_ligne_{len(coll.objects)}', (lignes[0], a + (b - a) * q, Z + Z_SUSPENDU + 0.02), 1.20, 0.18,
                      PUISSANCE['caisson'])
    demi = dict(A=0.20, B=0.15)
    def dessous(x, y):
        if var == 'C': return Z + Z_SUSPENDU if x < XE - 0.34 else zt
        if abs(x - XP) < 0.22: return zp - 0.10                       # (la goulotte, les tubes)
        if any(abs(y - yt) < demi[var] + 0.01 for yt in traverses): return zt
        return zh
    return dessous

# ── élément 3 : la voie (recherche : ville/scenes/5-quai-du-metro/recherche/3-la-voie) ──
VOIES = ('A', 'B', 'C')
RAIL = [(-0.0635, 0.0), (0.0635, 0.0), (0.0635, 0.011), (0.0080, 0.030), (0.0080, 0.100), (0.0325, 0.112), (0.0325, 0.140),
        (0.0250, 0.153), (-0.0250, 0.153), (-0.0325, 0.140), (-0.0325, 0.112), (-0.0080, 0.100), (-0.0080, 0.030), (-0.0635, 0.011)]
H_RAIL = 0.153                                     # le rail de 50 kg/m : 153 mm de haut, un patin de 127 mm, un champignon de 65 mm
X3 = 1.30                                          # A, C : le troisième rail, à 1,30 m de l'axe de la voie, côté mur d'en face

def mat_ballast(nom, couleur, fonce):
    """Le ballast : des pierres de 4 à 5 cm (des cellules de Voronoï), chacune de sa teinte, sombres entre elles, un peu de relief."""
    if nom in murs.M: return murs.M[nom]
    m = bpy.data.materials.new(nom); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    vc = nt.nodes.new('ShaderNodeTexVoronoi'); vc.inputs['Scale'].default_value = 22.0
    ve = nt.nodes.new('ShaderNodeTexVoronoi'); ve.feature = 'DISTANCE_TO_EDGE'; ve.inputs['Scale'].default_value = 22.0
    for v in (vc, ve): nt.links.new(tc.outputs['Object'], v.inputs['Vector'])
    sep = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(vc.outputs['Color'], sep.inputs['Color'])
    tv = nt.nodes.new('ShaderNodeMapRange'); tv.inputs['To Min'].default_value = 0.70; tv.inputs['To Max'].default_value = 1.25
    nt.links.new(sep.outputs['Red'], tv.inputs['Value'])
    pierre = nt.nodes.new('ShaderNodeMix'); pierre.data_type = 'RGBA'; pierre.blend_type = 'MULTIPLY'; pierre.inputs['Factor'].default_value = 1.0
    pierre.inputs[6].default_value = (*couleur, 1); nt.links.new(tv.outputs['Result'], pierre.inputs[7])
    bord = nt.nodes.new('ShaderNodeMapRange'); bord.inputs['From Max'].default_value = 0.10
    bord.inputs['To Min'].default_value = 1.0; bord.inputs['To Max'].default_value = 0.0
    nt.links.new(ve.outputs['Distance'], bord.inputs['Value'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(bord.outputs['Result'], mx.inputs['Factor'])
    nt.links.new(pierre.outputs[2], mx.inputs[6]); mx.inputs[7].default_value = (*fonce, 1)
    nt.links.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.9
    h = nt.nodes.new('ShaderNodeMapRange'); h.inputs['From Max'].default_value = 0.18; nt.links.new(ve.outputs['Distance'], h.inputs['Value'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.5; bp.inputs['Distance'].default_value = 0.02
    nt.links.new(h.outputs['Result'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    murs.M[nom] = m; return m

def mats_voie(var, Z):
    mt = murs.materiau
    M = dict(rail=mt('quai_v_rail', (0.28, 0.18, 0.12), 0.7, sale=((0.19, 0.12, 0.08), 0.3)),               # la rouille
             champignon=mt('quai_v_champignon', (0.60, 0.61, 0.63), 0.2),                                     # le dessus, poli
             face=mt('quai_v_face', (0.09, 0.09, 0.09), 0.9, sale=((0.06, 0.06, 0.06), 0.4)),                 # la face du quai
             tunnel=mt('quai_v_tunnel', (0.11, 0.11, 0.105), 0.9, sale=((0.07, 0.07, 0.07), 0.4)),
             lampe=descente.emission('quai_v_lampe_tunnel', (1.0, 0.82, 0.55), 6.0), reglette=descente.emission('quai_v_reglette', FROID, 9.0),
             boitier=mt('quai_v_boitier', (0.10, 0.10, 0.10), 0.5),
             console=mt('quai_v_console', (0.22, 0.22, 0.21), 0.6), cable=mt('quai_v_cable', (0.035, 0.035, 0.035), 0.5),
             semelle=mt('quai_v_semelle', (0.03, 0.03, 0.03), 0.7), attache=mt('quai_v_attache', (0.16, 0.16, 0.17), 0.5))
    if var == 'A':
        M.update(dalle=mt('quai_vA_dalle', (0.10, 0.095, 0.09), 0.9, sale=((0.06, 0.057, 0.053), 0.5)),
                 traverse=mt('quai_vA_traverse', (0.27, 0.20, 0.14), 0.85, grain=(14.0, 0.5, (0.17, 0.12, 0.085)), sale=((0.16, 0.13, 0.10), 0.3)),
                 selle=mt('quai_vA_selle', (0.13, 0.10, 0.08), 0.7), isolateur=mt('quai_vA_isolateur', (0.66, 0.62, 0.52), 0.3),
                 conducteur=mt('quai_vA_conducteur', (0.24, 0.23, 0.22), 0.5),
                 planche=mt('quai_vA_planche', (0.22, 0.18, 0.13), 0.85, grain=(10.0, 0.4, (0.15, 0.12, 0.09)), sale=((0.14, 0.12, 0.09), 0.3)),
                 mur=mt('quai_vA_mur', (0.13, 0.135, 0.14), 0.9, sale=((0.085, 0.088, 0.09), 0.4), coulures=((0.08, 0.08, 0.08), 0.3)))
    elif var == 'B':
        M.update(dalle=mt('quai_vB_dalle', (0.48, 0.48, 0.46), 0.9, sale=((0.30, 0.30, 0.28), 0.45), grain=(40.0, 0.3, (0.38, 0.38, 0.36))),
                 rigole=mt('quai_vB_rigole', (0.06, 0.06, 0.06), 0.9), grille=mt('quai_vB_grille', (0.13, 0.13, 0.13), 0.5),
                 bloc=mt('quai_vB_bloc', (0.58, 0.58, 0.56), 0.85, sale=((0.40, 0.40, 0.38), 0.3)),
                 botte=mt('quai_vB_botte', (0.04, 0.04, 0.04), 0.7),
                 alu=mt('quai_vB_alu', (0.56, 0.57, 0.59), 0.35), cuivre=mt('quai_vB_cuivre', (0.42, 0.26, 0.15), 0.4),
                 isolateur=mt('quai_vB_isolateur', (0.30, 0.16, 0.09), 0.35), potence=mt('quai_vB_potence', (0.38, 0.39, 0.40), 0.5),
                 refuge=mt('quai_vB_refuge', (0.05, 0.05, 0.05), 0.9),
                 mur=mt('quai_vB_mur', (0.26, 0.26, 0.25), 0.9, sale=((0.18, 0.18, 0.17), 0.4)),
                 mur_joint=mt('quai_vB_mur_joint', (0.12, 0.12, 0.12), 0.9),
                 chemin=mt('quai_vB_chemin', (0.34, 0.35, 0.36), 0.5))
    else:
        MA = mats_mur_sol('A', Z)
        M.update(dalle=mt('quai_vC_dalle', (0.10, 0.10, 0.10), 0.9), ballast=mat_ballast('quai_vC_ballast', (0.30, 0.29, 0.27), (0.06, 0.06, 0.06)),
                 traverse=mt('quai_vC_traverse', (0.43, 0.42, 0.40), 0.85, sale=((0.28, 0.27, 0.25), 0.35)),
                 conducteur=mt('quai_vC_conducteur', (0.50, 0.51, 0.53), 0.4), isolateur=mt('quai_vC_isolateur', (0.25, 0.25, 0.26), 0.5),
                 capot=mt('quai_vC_capot', (0.62, 0.47, 0.10), 0.6, sale=((0.42, 0.33, 0.10), 0.35)),
                 carreau=MA['carreau'], autre=MA['autre'], joint=MA['joint'], pied=MA['pied'], haut=MA['haut'])
    return M

def _rail(L, M, x, y0, y1, z0):
    """Un rail le long de y, son patin à z0 ; le dessus du champignon, poli, 0,5 mm au-dessus."""
    L.prisme(M['rail'], [(x + a, y0, z0 + b) for a, b in RAIL], (0, y1 - y0, 0))
    z = z0 + H_RAIL + 0.0005
    L.face(M['champignon'], [(x - 0.022, y0, z), (x + 0.022, y0, z), (x + 0.022, y1, z), (x - 0.022, y1, z)], (0, 0, 1))

def _cylindre(L, m, x, y, z0, z1, r, k=10):
    L.prisme(m, [(x + r * math.cos(2 * math.pi * q / k), y + r * math.sin(2 * math.pi * q / k), z0) for q in range(k)], (0, 0, z1 - z0))

def _attaches(L, M, xr, y, z):
    """La voie sur béton (B, C) : la semelle de caoutchouc sous le patin (1 cm), une attache de chaque côté ; z le dessus du support."""
    L.boite(M['semelle'], xr - 0.0635, xr + 0.0635, y - 0.09, y + 0.09, z, z + 0.010)
    for s in (-1, 1):
        a, b = sorted((xr + s * 0.066, xr + s * 0.11))
        L.boite(M['attache'], a, b, y - 0.035, y + 0.035, z, z + 0.028)

def _lampes_tunnel(L, M, coll, XF, Z, ys):
    """Dans les tunnels : une lampe tous les 10 m sur le mur d'en face, à 2 m au-dessus des rails, une lumière chaude et faible."""
    for y in ys:
        z = Z - 1.10 + 2.0
        L.boite(M['boitier'], XF - 0.09, XF, y - 0.13, y + 0.13, z - 0.07, z + 0.07)
        L.face(M['lampe'], [(XF - 0.0905, y - 0.11, z - 0.05), (XF - 0.0905, y + 0.11, z - 0.05), (XF - 0.0905, y + 0.11, z + 0.05),
                            (XF - 0.0905, y - 0.11, z + 0.05)], (-1, 0, 0))
        d = bpy.data.lights.new(f'quai_tunnel_{len(coll.objects)}', 'POINT'); d.energy = 6.0; d.color = (1.0, 0.82, 0.55)
        d.shadow_soft_size = 0.05
        try: d.use_shadow = False
        except Exception: pass
        o = bpy.data.objects.new(d.name, d); coll.objects.link(o); o.location = (XF - 0.30, y, z)

def _reglettes_voie(L, M, coll, XF, Z, ys):
    """Sur le mur d'en face, au milieu de chaque travée : une réglette de 1,20 m penchée vers la voie (une vraie lampe, à 40°)."""
    zl = Z + 2.55
    for y in ys:
        L.boite(M['console'], XF - 0.10, XF, y - 0.03, y + 0.03, zl + 0.02, zl + 0.08)                 # la patte
        L.prisme(M['boitier'], [(XF - 0.02, y - 0.63, zl + 0.04), (XF - 0.02, y - 0.63, zl - 0.06), (XF - 0.17, y - 0.63, zl - 0.02),
                                (XF - 0.15, y - 0.63, zl + 0.04)], (0, 1.26, 0))
        L.face(M['reglette'], [(XF - 0.035, y - 0.60, zl - 0.0565), (XF - 0.035, y + 0.60, zl - 0.0565), (XF - 0.158, y + 0.60, zl - 0.0215),
                               (XF - 0.158, y - 0.60, zl - 0.0215)], (-0.28, 0, -0.96))
        d = bpy.data.lights.new(f'quai_voie_{len(coll.objects)}', 'AREA'); d.shape = 'RECTANGLE'; d.size = 0.12; d.size_y = 1.20
        d.energy = PUISSANCE['voie']; d.color = FROID
        try: d.use_shadow = True
        except Exception: pass
        o = bpy.data.objects.new(d.name, d); coll.objects.link(o); o.location = (XF - 0.10, y, zl - 0.06)
        o.rotation_euler = (0, math.radians(40), 0)                                                    # (vers −x, la voie, et le bas)

def la_voie(var, L, g, coll, ZB):
    """La voie, la face du quai sur la voie, le mur d'en face, l'intérieur des tunnels. Rend les matériaux (le tunnel)."""
    Y_FIN, Z, XE, XT, XF, YE, ZR = (g[k] for k in ('Y_FIN', 'Z', 'XE', 'XT', 'XF', 'YE', 'ZR'))
    M = mats_voie(var, Z); rng = random.Random(13)
    y0v, y1v = Y_FIN - 40.0, YE + 40.0
    xr_ = [XT + s * (ECART / 2 + 0.0325) for s in (-1, 1)]               # l'axe des deux rails (l'écartement entre les champignons)
    zp = ZR - H_RAIL                                                    # le dessous du patin
    x3 = XT + X3
    # ── la face du quai sur la voie (B : le refuge sous le bord) ; la dalle de la voie, sous le quai jusqu'à la face ──
    x_quai = XE - (0.90 if var == 'B' else 0.60)
    zs = ZR - 0.20 if var == 'B' else ZB                                # B : la dalle monte au ras des blocs
    if var == 'B':
        L.boite(M['refuge'], XE - 0.90, XE - 0.60, Y_FIN, YE, zs, Z - 0.40)                     # le fond du refuge
        y = Y_FIN + 1.70
        while y < YE - 0.5:                                             # ses piles, tous les 3,40 m
            L.boite(M['face'], XE - 0.60, XE - 0.003, y - 0.15, y + 0.15, zs, Z - 0.40); y += 3.40
    else:
        L.boite(M['face'], XE - 0.60, XE - 0.003, Y_FIN, YE, ZB, Z - 0.40)
    if var == 'B':                                                      # la dalle, et sa rigole au milieu (30 cm, 10 cm de creux)
        for (ya, yb, xa) in ((y0v, Y_FIN, XE), (Y_FIN, YE, x_quai), (YE, y1v, XE)):
            L.boite(M['dalle'], xa, XT - 0.15, ya, yb, ZB - 0.30, zs, murs._teinte(rng, 0.03))
            L.boite(M['dalle'], XT + 0.15, XF, ya, yb, ZB - 0.30, zs, murs._teinte(rng, 0.03))
        L.boite(M['rigole'], XT - 0.15, XT + 0.15, y0v, y1v, ZB - 0.30, zs - 0.10)
    else:
        for (ya, yb, xa) in ((y0v, Y_FIN, XE), (Y_FIN, YE, x_quai), (YE, y1v, XE)):
            L.boite(M['dalle'], xa, XF, ya, yb, ZB - 0.30, ZB)
    # ── les traverses (ou les blocs), les attaches, les rails ──
    pas = dict(A=0.55, B=0.625, C=0.60)[var]
    ys = [y0v + 0.30 + pas * i for i in range(int((y1v - y0v - 0.60) / pas) + 1)]
    for i, y in enumerate(ys):
        t = murs._teinte(rng, 0.06)
        if var == 'A':                                                  # le bois, 20 × 15 cm ; une sur cinq, longue, porte le 3e rail
            zt = zp - 0.015
            L.boite(M['traverse'], XT - 1.20, XT + (1.80 if i % 5 == 0 else 1.20), y - 0.10, y + 0.10, ZB, zt, t)
            for xr in xr_:                                              # la selle (15 mm) et ses quatre crampons
                L.boite(M['selle'], xr - 0.165, xr + 0.165, y - 0.09, y + 0.09, zt, zp)
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        L.boite(M['selle'], xr + sx * 0.10 - 0.011, xr + sx * 0.10 + 0.011, y + sy * 0.05 - 0.011, y + sy * 0.05 + 0.011,
                                zp, zp + 0.022)
            if i % 5 == 0:                                              # l'isolateur du 3e rail, le support de sa planche
                _cylindre(L, M['isolateur'], x3, y, zt, zt + 0.10, 0.055)
                L.boite(M['console'], x3 + 0.165, x3 + 0.185, y - 0.025, y + 0.025, zt, ZR + 0.142)
        elif var == 'B':                                                # deux blocs de béton dans leurs bottes, au ras de la dalle
            zb = zp - 0.010
            for xr in xr_:
                L.boite(M['bloc'], xr - 0.34, xr + 0.34, y - 0.145, y + 0.145, zs, zb, t)
                for a, b, c, d in ((xr - 0.352, xr - 0.34, y - 0.157, y + 0.157), (xr + 0.34, xr + 0.352, y - 0.157, y + 0.157),
                                   (xr - 0.34, xr + 0.34, y - 0.157, y - 0.145), (xr - 0.34, xr + 0.34, y + 0.145, y + 0.157)):
                    L.boite(M['botte'], a, b, c, d, zs, zs + 0.006)
                _attaches(L, M, xr, y, zb)
        else:                                                           # la traverse de béton, dans le ballast
            zb = zp - 0.010
            L.boite(M['traverse'], XT - 1.20, XT + 1.20, y - 0.12, y + 0.12, ZB, zb, t)
            for xr in xr_: _attaches(L, M, xr, y, zb)
    for xr in xr_: _rail(L, M, xr, y0v, y1v, zp)
    # ── le courant ──
    if var == 'A':                                                      # le 3e rail sur ses isolateurs, sa planche par-dessus
        z0 = zp - 0.015 + 0.10
        L.boite(M['conducteur'], x3 - 0.0375, x3 + 0.0375, y0v, y1v, z0, z0 + 0.13)
        L.face(M['champignon'], [(x3 - 0.03, y0v, z0 + 0.1305), (x3 + 0.03, y0v, z0 + 0.1305), (x3 + 0.03, y1v, z0 + 0.1305),
                                 (x3 - 0.03, y1v, z0 + 0.1305)], (0, 0, 1))
        L.boite(M['planche'], x3 - 0.12, x3 + 0.20, y0v, y1v, ZR + 0.142, ZR + 0.172)
    elif var == 'B':                                                    # le rail de courant rigide (aluminium), son fil de contact
        zc = ZR + 3.95
        L.prisme(M['alu'], [(XT - 0.022, y0v, zc), (XT + 0.022, y0v, zc), (XT + 0.022, y0v, zc + 0.03), (XT + 0.040, y0v, zc + 0.05),
                            (XT + 0.040, y0v, zc + 0.09), (XT - 0.040, y0v, zc + 0.09), (XT - 0.040, y0v, zc + 0.05), (XT - 0.022, y0v, zc + 0.03)],
                 (0, y1v - y0v, 0))
        L.tube(M['cuivre'], [(XT, y0v, zc - 0.006), (XT, y1v, zc - 0.006)], 0.006, 8)
        supports = [Y_FIN + 0.20] + g['piliers'] + [y for y in range(int(y0v) + 3, int(Y_FIN) - 1, 5)] + \
                   [y for y in range(int(YE) + 3, int(y1v) - 1, 5)]
        for y in supports:                                              # la suspension : sous la poutre en travers, ou sous la voûte
            haut = Z + H_TRAVERSE if Y_FIN <= y <= YE else Z + TUNNEL
            L.boite(M['potence'], XT - 0.06, XT + 0.06, y - 0.04, y + 0.04, zc + 0.09, zc + 0.11)
            if haut - (zc + 0.11) > 0.20:
                _cylindre(L, M['isolateur'], XT, y, zc + 0.11, zc + 0.23, 0.045)
                L.tube(M['potence'], [(XT, y, zc + 0.23), (XT, y, haut)], 0.024, 8)
            else:
                L.boite(M['potence'], XT - 0.03, XT + 0.03, y - 0.03, y + 0.03, zc + 0.11, haut)
    else:                                                               # le 3e rail moderne, par-dessous, sous son capot
        zb = zp - 0.010; xs = XT + 1.50
        y = y0v + 1.25
        while y < y1v - 1.0:                                            # ses supports, tous les 2,50 m, sur un plot dans le ballast
            L.boite(M['traverse'], xs - 0.10, xs + 0.10, y - 0.10, y + 0.10, zb - 0.03, zb + 0.05)
            L.boite(M['console'], xs - 0.02, xs + 0.02, y - 0.03, y + 0.03, zb + 0.05, ZR + 0.22)
            L.boite(M['console'], x3 - 0.05, xs - 0.02, y - 0.03, y + 0.03, ZR + 0.19, ZR + 0.22)
            _cylindre(L, M['isolateur'], x3, y, ZR + 0.12, ZR + 0.19, 0.035)
            y += 2.50
        L.boite(M['conducteur'], x3 - 0.04, x3 + 0.04, y0v, y1v, ZR + 0.03, ZR + 0.12)
        L.boite(M['capot'], x3 - 0.13, x3 + 0.13, y0v, y1v, ZR + 0.22, ZR + 0.232)
        L.boite(M['capot'], x3 - 0.13, x3 - 0.122, y0v, y1v, ZR + 0.10, ZR + 0.22)
        L.boite(M['capot'], x3 + 0.122, x3 + 0.13, y0v, y1v, ZR + 0.10, ZR + 0.19)
        # le ballast : entre les traverses, et ses épaulements jusqu'aux murs (3 cm sous le dessus des traverses)
        zl = zb - 0.03
        for y0, y1 in zip(ys, ys[1:]):
            L.boite(M['ballast'], XT - 1.20, XT + 1.20, y0 + 0.12, y1 - 0.12, ZB, zl)
        for (ya, yb, xa) in ((y0v, Y_FIN, XE), (Y_FIN, YE, XE - 0.003), (YE, y1v, XE)):
            L.prisme(M['ballast'], [(xa, ya, ZB), (XT - 1.20, ya, ZB), (XT - 1.20, ya, zl), (XT - 1.60, ya, zl), (xa, ya, ZB + 0.06)],
                     (0, yb - ya, 0))
            L.prisme(M['ballast'], [(XT + 1.20, ya, ZB), (XF, ya, ZB), (XF, ya, ZB + 0.08), (XT + 1.65, ya, zl), (XT + 1.20, ya, zl)],
                     (0, yb - ya, 0))
    # ── le mur d'en face ──
    if var == 'C':                                                      # carrelé comme le mur du quai, une rangée sombre au pied
        P = Plan('D', XF); zh = Z + H_CARREAUX
        def couleur(u, z):
            if z < ZB + 0.40: return M['pied']
            return M['autre'] if rng.random() < 0.012 else None
        descente.paroi(L, P, Y_FIN, YE, [(Y_FIN, ZB), (YE, ZB)], [(Y_FIN, zh), (YE, zh)], M['carreau'], M['joint'], 0.20, 0.20, 0.004,
                       Y_FIN, Z, rng, k=0.03, couleur=couleur)
        L.boite(M['tunnel'], XF + 0.006, XF + 0.30, Y_FIN, YE, ZB - 0.30, zh)
        L.boite(M['haut'], XF, XF + 0.30, Y_FIN, YE, zh, Z + H_PLAFOND)
        for ya, yb in ((y0v, Y_FIN), (YE, y1v)):
            L.boite(M['tunnel'], XF, XF + 0.30, ya, yb, ZB - 0.30, Z + H_PLAFOND)
    elif var == 'B':                                                    # des panneaux de béton de 1,80 × 0,90
        P = Plan('D', XF)
        descente.paroi(L, P, Y_FIN, YE, [(Y_FIN, zs), (YE, zs)], [(Y_FIN, Z + H_PLAFOND), (YE, Z + H_PLAFOND)], M['mur'], M['mur_joint'],
                       1.80, 0.90, 0.012, Y_FIN, zs, rng, k=0.04)
        L.boite(M['tunnel'], XF + 0.006, XF + 0.30, Y_FIN, YE, ZB - 0.30, Z + H_PLAFOND)
        for ya, yb in ((y0v, Y_FIN), (YE, y1v)):
            L.boite(M['tunnel'], XF, XF + 0.30, ya, yb, ZB - 0.30, Z + H_PLAFOND)
    else:
        L.boite(M['mur'], XF, XF + 0.30, Y_FIN, YE, ZB - 0.30, Z + H_PLAFOND)
        for ya, yb in ((y0v, Y_FIN), (YE, y1v)):
            L.boite(M['tunnel'], XF, XF + 0.30, ya, yb, ZB - 0.30, Z + H_PLAFOND)
    # ── les câbles sur le mur d'en face, d'un bout à l'autre (A : sur des consoles ; B : dans un chemin de câbles) ──
    if var in ('A', 'B'):
        niveaux = (ZR + 1.35, ZR + 1.75) if var == 'A' else (ZR + 1.60,)
        x_mur = XF
        for zl in niveaux:
            y = y0v + 0.75
            while y < y1v - 0.5:
                L.boite(M['console'], x_mur - (0.28 if var == 'A' else 0.44), x_mur, y - 0.02, y + 0.02, zl - 0.04, zl); y += 1.50
            if var == 'A':
                for dx in (0.07, 0.14, 0.21):
                    L.tube(M['cable'], [(x_mur - dx, y0v, zl + 0.025), (x_mur - dx, y1v, zl + 0.025)], 0.025, 8)
            else:
                L.boite(M['chemin'], x_mur - 0.42, x_mur - 0.04, y0v, y1v, zl, zl + 0.004)
                for a in (x_mur - 0.42, x_mur - 0.046):
                    L.boite(M['chemin'], a, a + 0.006, y0v, y1v, zl + 0.004, zl + 0.07)
                for dx in (0.10, 0.17, 0.24, 0.31):
                    L.tube(M['cable'], [(x_mur - dx, y0v, zl + 0.004 + 0.022), (x_mur - dx, y1v, zl + 0.004 + 0.022)], 0.022, 8)
    # ── les réglettes de la voie, les lampes des tunnels ──
    _reglettes_voie(L, M, coll, XF, Z, [(a + b) / 2 for a, b in zip(g['piliers'], g['piliers'][1:])])
    _lampes_tunnel(L, M, coll, XF, Z, [Y_FIN - 6.0 - 10.0 * k for k in range(4)] + [YE + 6.0 + 10.0 * k for k in range(4)])
    return M

def quai(var, coll, plafond=None, plaque=PLAQUE, voie=None, mobilier=None, fond=None, lumiere=None, rame=None, rame_nez=None,
         rame_interieur=None):
    g = geometrie(); Y_FIN, Z, XE, XT, XF, YE, ZR, XP = (g[k] for k in ('Y_FIN', 'Z', 'XE', 'XT', 'XF', 'YE', 'ZR', 'XP'))
    M = mats_gris(); L = Lot(); C = Lot()                           # C : le plafond
    ZB = ZR - 0.32                                                   # le dessus de la dalle de la voie
    gris = var not in MUR_SOL
    if not gris: mur_et_sol(var, L, g, random.Random(5))             # élément 1 : le mur carrelé et le sol
    # le quai : la dalle, la bande du bord, la face sur la voie
    if gris:
        L.boite(M['sol'], XG, XE - BANDE, Y_FIN, YE, Z - 0.40, Z)
        L.boite(M['bord'], XE - BANDE, XE, Y_FIN, YE, Z - 0.40, Z)
    y0v, y1v = Y_FIN - 40.0, YE + 40.0                              # la voie file dans les tunnels, 40 m de chaque côté
    Mt = M                                                            # (les tunnels : en gris, ou du béton sombre de la voie)
    if voie in VOIES:
        Mt = dict(M, beton=la_voie(voie, L, g, coll, ZB)['tunnel'])    # élément 3 : la voie, la face du quai, le mur d'en face
    else:                                                             # la face du quai ; la dalle de la voie, les traverses, les rails
        L.boite(M['beton'], XE - 0.60, XE, Y_FIN, YE, ZB, Z - 0.40)
        L.boite(M['voie'], XE, XF, y0v, y1v, ZB - 0.30, ZB)
        y = y0v + 0.3
        while y < y1v - 0.3:
            L.boite(M['voie'], XT - 1.20, XT + 1.20, y - 0.11, y + 0.11, ZB, ZR - 0.17); y += 0.60
        for s in (-1, 1):
            xr = XT + s * (ECART / 2 + 0.035)
            L.boite(M['rail'], xr - 0.035, xr + 0.035, y0v, y1v, ZR - 0.17, ZR)
    # les murs : le mur de gauche (il prolonge celui de la descente), sa corniche et ses gaines ; le mur d'en face, derrière la voie
    if gris:
        L.boite(M['mur'], XG - 0.30, XG, Y_FIN, YE, Z - 0.40, Z + H_PLAFOND)
        L.boite(M['mur'], XG, XG + 0.12, Y_FIN, YE, Z + 2.75, Z + 2.90)
    L.tube(M['beton'], [(XG + 0.10, Y_FIN, Z + 3.05), (XG + 0.10, YE, Z + 3.05)], 0.045)
    L.tube(M['beton'], [(XG + 0.22, Y_FIN, Z + 3.17), (XG + 0.22, YE, Z + 3.17)], 0.035)
    if voie not in VOIES: L.boite(M['beton'], XF, XF + 0.30, y0v, y1v, ZB - 0.30, Z + H_PLAFOND)
    # le bout côté escalier (y = Y_FIN) : le retour du mur de droite jusqu'au bord, le tunnel de la voie derrière
    if gris: L.boite(M['mur'], XD + 0.40, XE, Y_FIN - 0.30, Y_FIN, Z - 0.40, Z + H_PLAFOND)
    # le bout du quai (y = YE) : le mur du fond et sa sortie (3 m, fermée par une grille), le tunnel de la voie au-delà
    xs0, xs1, hs = XG + 1.20, XG + 4.20, 2.60
    for a, b, c, d in ((XG - 0.30, xs0, Z, Z + H_PLAFOND), (xs1, XE, Z, Z + H_PLAFOND), (xs0, xs1, Z + hs, Z + H_PLAFOND)):
        if gris: L.boite(M['mur'], a, b, YE, YE + 0.30, c, d)
    # derrière la grille : un vestibule et l'escalier qui remonte (12 marches), dans l'ombre (élément 5 : quai_fond.py)
    if fond not in quai_fond.FONDS:
        L.boite(M['sol'], xs0, xs1, YE + 0.30, YE + 1.80, Z - 0.40, Z)
        for k in range(12):
            L.boite(M['sol'], xs0, xs1, YE + 1.80 + 0.30 * k, YE + 2.10 + 0.30 * k, Z - 0.40, Z + 0.16 * (k + 1))
        for a, b in ((xs0 - 0.30, xs0), (xs1, xs1 + 0.30)):
            L.boite(M['mur'], a, b, YE + 0.30, YE + 5.70, Z - 0.40, Z + 4.40)
        L.boite(M['mur'], xs0, xs1, YE + 5.70, YE + 6.00, Z - 0.40, Z + 4.40)
        L.boite(M['beton'], xs0 - 0.30, xs1 + 0.30, YE + 0.30, YE + 6.00, Z + 3.40, Z + 4.40)
        L.boite(M['meuble'], xs0 + 0.05, xs1 - 0.05, YE + 0.10, YE + 0.16, Z, Z + hs - 0.02)          # la grille (un volume)
    # les tunnels de la voie, aux deux bouts : le mur au-dessus de l'ouverture, la voûte, le mur côté quai, le fond noir
    for ya, yb, yp0, yp1 in ((y0v, Y_FIN - 0.30, Y_FIN - 0.30, Y_FIN), (YE + 0.30, y1v, YE, YE + 0.30)):
        L.boite(Mt['beton'], XE, XF, yp0, yp1, Z + TUNNEL, Z + H_PLAFOND)
        L.boite(Mt['beton'], XE - 0.30, XF, ya, yb, Z + TUNNEL, Z + TUNNEL + 0.30)
        L.boite(Mt['beton'], XE - 0.30, XE, ya, yb, ZB - 0.30, Z + TUNNEL)
    L.boite(M['fonce'], XE, XF, y0v - 0.30, y0v, ZB - 0.30, Z + TUNNEL)
    L.boite(M['fonce'], XE, XF, y1v, y1v + 0.30, ZB - 0.30, Z + TUNNEL)
    dessous = lambda x, y: Z + H_PLAFOND                             # (le dessous du plafond, pour y accrocher le mobilier)
    if plafond in PLAFONDS: dessous = piliers_et_plafond(plafond, L, C, g, coll, plaque)     # élément 2 : les piliers et le plafond
    else:
        # les piliers (acier enrobé, 36 cm), la poutre qui les porte, les poutres en travers (à chaque pilier), le plafond
        for yp in g['piliers']:
            L.boite(M['meuble'], XP - 0.18, XP + 0.18, yp - 0.18, yp + 0.18, Z, Z + H_POUTRE)
        C.boite(M['beton'], XP - 0.22, XP + 0.22, Y_FIN, YE, Z + H_POUTRE, Z + H_PLAFOND)
        traverses = [Y_FIN + 0.20] + g['piliers']
        for yt in traverses:
            for a, b in ((XG, XP - 0.22), (XP + 0.22, XF)):
                C.boite(M['beton'], a, b, yt - 0.20, yt + 0.20, Z + H_TRAVERSE, Z + H_PLAFOND)
        C.boite(M['beton'], XG - 0.30, XF + 0.30, Y_FIN, YE + 0.30, Z + H_PLAFOND, Z + H_PLAFOND + 0.30)
        # les lumières : sous la poutre, des réglettes à deux tubes (4 par travée) ; dans chaque caisson, une lampe suspendue
        bords = [Y_FIN + 0.40] + g['piliers'] + [YE]
        for a, b in zip(bords, bords[1:]):
            n = max(1, round((b - a) / 1.70)); pas = (b - a) / n
            for k in range(n):
                yc = a + pas * (k + 0.5)
                L.boite(M['beton'], XP - 0.09, XP + 0.09, yc - 0.64, yc + 0.64, Z + H_POUTRE - 0.07, Z + H_POUTRE)
                L.boite(M['lampe'], XP - 0.07, XP + 0.07, yc - 0.62, yc + 0.62, Z + H_POUTRE - 0.085, Z + H_POUTRE - 0.07)
                lampe(coll, f'quai_tube_{len(coll.objects)}', (XP, yc, Z + H_POUTRE - 0.09), 1.20, 0.12, PUISSANCE['tube'])
            xm, ym = (XG + XP) / 2, (a + b) / 2
            L.boite(M['beton'], xm - 0.16, xm + 0.16, ym - 0.66, ym + 0.66, Z + 3.30, Z + 3.38)
            L.boite(M['lampe'], xm - 0.13, xm + 0.13, ym - 0.62, ym + 0.62, Z + 3.285, Z + 3.30)
            for s in (-1, 1):
                L.tube(M['beton'], [(xm, ym + s * 0.5, Z + 3.38), (xm, ym + s * 0.5, Z + H_PLAFOND)], 0.008, 6)
            lampe(coll, f'quai_caisson_{len(coll.objects)}', (xm, ym, Z + 3.28), 1.20, 0.24, PUISSANCE['caisson'])
    # le mobilier de la référence, à sa place depuis le bout du quai (élément 4 : quai_mobilier.py ; sinon en volumes)
    yr = YE - CAMERA_REF['recul']                                     # la caméra de la référence
    if mobilier in quai_mobilier.MOBILIERS: quai_mobilier.mobilier(mobilier, coll, g, dessous, yr)
    else:
        for yc in (yr + 1.92, yr + 2.71):                                 # deux téléphones au mur
            L.boite(M['meuble'], XG, XG + 0.18, yc - 0.17, yc + 0.17, Z + 0.60, Z + 1.85)
        L.boite(M['meuble'], XG + 0.05, XG + 0.85, yr + 4.57 - 0.50, yr + 4.57 + 0.50, Z, Z + 1.83)     # le distributeur
        L.boite(M['bord'], XG, XG + 0.05, yr + 6.53 - 0.90, yr + 6.53 + 0.90, Z + 1.20, Z + 2.30)      # le panneau d'affichage
        for yc, lg in ((yr + 8.25, 2.90), (yr + 12.7, 2.40)):              # deux bancs
            L.boite(M['meuble'], XG + 0.30, XG + 0.80, yc - lg / 2, yc + lg / 2, Z + 0.40, Z + 0.46)
            L.boite(M['meuble'], XG + 0.25, XG + 0.31, yc - lg / 2, yc + lg / 2, Z + 0.46, Z + 0.86)
            for s in (-1, 1):
                L.boite(M['meuble'], XG + 0.35, XG + 0.75, yc + s * (lg / 2 - 0.15) - 0.04, yc + s * (lg / 2 - 0.15) + 0.04, Z, Z + 0.40)
        L.boite(M['meuble'], XG + 0.33, XG + 0.63, yr + 2.84 - 0.20, yr + 2.84 + 0.20, Z, Z + 0.65)     # le panneau « sol glissant »
        xn = (XG + XP) / 2                                                 # le nom de la station, suspendu, face à la voie
        bas = 0.30 if plafond == 'C' else 0.0                              # (C : sous le plafond suspendu)
        L.boite(M['fonce'], xn - 0.04, xn + 0.04, yr + 7.5 - 0.90, yr + 7.5 + 0.90, Z + 2.80 - bas, Z + 3.25 - bas)
        for s in (-1, 1):
            yy = yr + 7.5 + s * 0.7
            L.tube(M['beton'], [(xn, yy, Z + 3.25 - bas), (xn, yy, dessous(xn, yy))], 0.008, 6)
        L.boite(M['fonce'], XP - 1.10, XP + 0.50, yr + 10.0 - 0.06, yr + 10.0 + 0.06, Z + 2.47, Z + 2.85)   # le tableau des départs
        for xx in (XP - 0.95, XP + 0.35):
            L.tube(M['beton'], [(xx, yr + 10.0, Z + 2.85), (xx, yr + 10.0, dessous(xx, yr + 10.0))], 0.008, 6)
        L.boite(M['bord'], XP - 1.75, XP - 1.25, yr + 13.2 - 0.04, yr + 13.2 + 0.04, Z + 2.55 - bas / 3, Z + 3.05 - bas / 3)   # l'horloge
    if fond in quai_fond.FONDS:                                       # élément 5 : le mur du fond, sa grille, l'escalier derrière
        vm = var if var in MUR_SOL else 'A'
        quai_fond.fond(fond, coll, g, L, mats_mur_sol(vm, Z), MUR_SOL[vm], dessous)
    else: L.boite(M['vert'], XE - 1.30, XE - 0.40, YE - 0.05, YE, Z + 2.55, Z + 2.78)                   # le panneau vert
    objs = L.objets(coll, f'quai_{var}') + C.objets(coll, f'quai_{var}_plafond')
    for o in coll.all_objects: o['abri'] = 1.0; o['reel'] = 1.0
    sc = bpy.context.scene
    try:                                                          # (une soixantaine de lampes : la réserve d'ombres déborde ; des
        sc.eevee.shadow_pool_size = '1024'; sc.eevee.shadow_resolution_scale = 0.5   # ombres deux fois moins fines, déjà douces)
    except Exception: pass
    sc['abri_gain_reel'] = GAIN; sc['abri_pied_reel'] = PIED                                      # (la lumière directe des lampes, ramenée à l'animé)
    sc['abri_ambiants'] = json.dumps([[Y_FIN - 3.0, [0.11, 0.14, 0.26]], [Y_FIN + 4.0, list(PENOMBRE)]])
    if lumiere in quai_lumiere.LUMIERES: quai_lumiere.lumiere(lumiere, coll, g)                    # élément 6 : la brume et la lumière
    if rame in quai_rame.RAMES:                                                                     # élément 7 : la rame
        quai_rame.rame(rame, coll, g, quai_rame.ARRET if rame_nez is None else rame_nez, interieur=rame_interieur)
    return g

def _camera(nom, loc, cible=None, lacet=None, lens=20.0, decalage_y=0.0):
    cam = bpy.data.objects.new(nom, bpy.data.cameras.new(nom)); bpy.context.scene.collection.objects.link(cam)
    cam.location = loc; cam.data.lens = lens; cam.data.sensor_fit = 'HORIZONTAL'; cam.data.sensor_width = 36
    cam.data.shift_y = decalage_y; cam.data.clip_start = 0.05; cam.data.clip_end = 300
    if lacet is not None: cam.rotation_euler = (math.radians(90), 0, math.radians(lacet))
    else: cam.rotation_euler = (Vector(cible) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return cam

def camera_reference():
    """La caméra de la référence 16 : au-dessus de l'axe de la voie, 1 m au-dessus du quai, 17 m avant le mur du fond, tournée
    de 38° de la voie vers le mur ; 90° de champ (18 mm) ; l'horizon 11 px sous le milieu (sur 414)."""
    g = geometrie(); c = CAMERA_REF
    return _camera('cam_quai_reference', (g['XT'], g['YE'] - c['recul'], g['Z'] + c['hauteur']), lacet=c['lacet'], lens=c['lens'],
                   decalage_y=c['decalage_y'])

def camera_mur():
    """Élément 1, de près : loin du mobilier, le mur carrelé de biais, à 3 m, au milieu d'une travée (sous sa lampe), et le sol."""
    g = geometrie(); p = g['piliers']; y0 = (p[1] + p[2]) / 2 - 2.6
    return _camera('cam_quai_mur', (XG + 2.6, y0, g['Z'] + 1.55), cible=(XG, y0 + 2.6, g['Z'] + 0.95), lens=26.0)

def camera_bord():
    """Élément 1, de près : vers le bord du quai, la bande d'éveil, la bordure, la voie en contrebas."""
    g = geometrie(); p = g['piliers']; y0 = (p[1] + p[2]) / 2 - 2.6
    return _camera('cam_quai_bord', (g['XE'] - 1.9, y0, g['Z'] + 1.55), cible=(g['XE'] + 0.2, y0 + 3.0, g['Z'] - 0.4), lens=26.0)

def camera_pilier():
    """Élément 2, de près : un pilier et sa plaque, de trois quarts depuis le quai, la poutre et le plafond au-dessus."""
    g = geometrie(); yp = g['piliers'][-2]                            # (le pilier 4, près du mobilier)
    return _camera('cam_quai_pilier', (g['XP'] + 2.3, yp - 3.2, g['Z'] + 1.50), cible=(g['XP'], yp, g['Z'] + 2.05), lens=22.0)

def camera_plafond():
    """Élément 2 : le plafond, en levant les yeux le long du quai (les caissons, la poutre, les lampes, le noir sur la voie)."""
    g = geometrie(); y0 = g['piliers'][1] + 1.2
    return _camera('cam_quai_plafond', (g['XP'] - 1.5, y0, g['Z'] + 1.55), cible=(g['XP'] - 0.6, y0 + 8.0, g['Z'] + 4.6), lens=16.0)

def camera_voie():
    """Élément 3, de près : du bord du quai, la voie en contrebas, le long des rails (traverses, attaches, courant)."""
    g = geometrie(); y0 = g['piliers'][3] + 1.0
    return _camera('cam_quai_voie', (g['XE'] - 0.45, y0, g['Z'] + 1.55), cible=(g['XT'] + 0.55, y0 + 3.2, g['ZR'] - 0.05), lens=22.0)

def camera_tunnel():
    """Élément 3 : au bout du quai, l'entrée du tunnel du fond, la voie qui s'y enfonce, ses lampes."""
    g = geometrie()
    return _camera('cam_quai_tunnel', (g['XE'] - 1.10, g['YE'] - 9.0, g['Z'] + 1.60), cible=(g['XT'] + 0.3, g['YE'] + 6.0, g['ZR'] + 1.2),
                   lens=24.0)

def camera_telephones():
    """Élément 4, de près : les téléphones, le panneau « sol glissant », le distributeur, depuis le quai, de biais."""
    g = geometrie(); yr = g['YE'] - CAMERA_REF['recul']
    return _camera('cam_quai_telephones', (XG + 2.9, yr + 0.3, g['Z'] + 1.55), cible=(XG + 0.2, yr + 3.7, g['Z'] + 1.05), lens=22.0)

def camera_bancs():
    """Élément 4 : le panneau d'affichage, le nom de la station suspendu, le premier banc."""
    g = geometrie(); yr = g['YE'] - CAMERA_REF['recul']
    return _camera('cam_quai_bancs', (XG + 3.6, yr + 3.9, g['Z'] + 1.50), cible=(XG + 0.5, yr + 8.6, g['Z'] + 1.75), lens=18.0)

def camera_tableau():
    """Élément 4 : le tableau des départs, l'horloge, la poubelle, le second banc, en levant un peu les yeux."""
    g = geometrie(); yr = g['YE'] - CAMERA_REF['recul']
    return _camera('cam_quai_tableau', (XG + 2.4, yr + 6.6, g['Z'] + 1.50), cible=(g['XP'] - 0.9, yr + 11.8, g['Z'] + 2.25), lens=20.0)

def camera_fond():
    """Élément 5 : le mur du fond à 7 m, la grille, le trumeau et son matériel d'incendie, le panneau vert (à gauche du pilier)."""
    g = geometrie()
    return _camera('cam_quai_fond', (XG + 1.75, g['YE'] - 7.0, g['Z'] + 1.60), cible=(XG + 3.9, g['YE'], g['Z'] + 1.55), lens=28.0)

def camera_grille():
    """Élément 5 : devant la grille, à 2,3 m : sa serrure, l'avis, et à travers elle le vestibule et l'escalier éclairés."""
    g = geometrie(); xc = XG + 2.70
    return _camera('cam_quai_grille', (xc - 0.9, g['YE'] - 2.3, g['Z'] + 1.55), cible=(xc + 0.35, g['YE'] + 3.0, g['Z'] + 1.70), lens=24.0)

def camera_incendie():
    """Élément 5, B : devant l'armoire du dévidoir, à 2,5 m, un peu de biais (comme la vignette du modèle qu'elle imite)."""
    g = geometrie(); xa = XG + 4.90                                            # (le milieu de l'armoire : la baie + 0,70 m)
    return _camera('cam_quai_incendie', (xa - 0.95, g['YE'] - 2.45, g['Z'] + 1.25), cible=(xa - 0.02, g['YE'], g['Z'] + 0.98), lens=28.0)

def camera_rame():
    """Élément 7 : la rame à l'arrêt, de trois quarts avant, depuis le quai près de l'escalier (sa cabine, sa girouette, son flanc)."""
    g = geometrie()
    return _camera('cam_quai_rame', (g['XE'] - 1.7, g['Y_FIN'] + 0.3, g['Z'] + 1.60), cible=(g['XT'] - 0.4, g['Y_FIN'] + 7.5, g['Z'] + 1.05),
                   lens=20.0)

def camera_rame_dedans():
    """Élément 7 : dans la voiture de tête à l'arrêt (le trajet se fera de là, ville/plan.md) : de l'arrière de la salle vers la
    cabine, debout au milieu de l'allée ; à gauche, le quai par les vitres."""
    g = geometrie(); y0 = g['Y_FIN'] + quai_rame.ARRET
    return _camera('cam_quai_rame_dedans', (g['XT'] + 0.25, y0 + 12.6, g['Z'] + 1.58), cible=(g['XT'] - 0.35, y0 + 3.0, g['Z'] + 1.20),
                   lens=16.0)

def camera_rame_portes():
    """Élément 7 : dans la voiture de tête, face à la porte du milieu côté quai (le cadrage de l'image donnée par l'utilisateur) :
    la porte, les banquettes de part et d'autre, le quai par ses vitres."""
    g = geometrie(); y = g['Y_FIN'] + quai_rame.ARRET + 7.705
    return _camera('cam_quai_rame_portes', (g['XT'] + 1.0, y, g['Z'] + 1.30), cible=(g['XT'] - 1.6, y, g['Z'] + 1.12), lens=22.0)

def camera_arrivee():
    """Au pied de l'escalier, sur le dernier plat : le quai s'ouvre, la voie à droite, le fond au loin."""
    g = geometrie()
    return _camera('cam_quai_arrivee', (XC + 0.3, g['Y_FIN'] - 2.4, g['Z'] + 1.60), cible=(XC + 2.2, g['Y_FIN'] + 40.0, g['Z'] + 1.1), lens=20.0)
