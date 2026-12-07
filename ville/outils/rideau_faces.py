# Les peintures des deux travées du grand rideau de fer de l'immeuble de droite (scène 1), dessinées en HTML et exportées en PNG
# à fond transparent, 1 px = 1 mm : chaque image couvre une travée entière (1,73 × 2,54 m), posée sur les lames.
# Les graffitis, les noms et les numéros sont inventés.
#   A  retenu le 07/12 : le message A4, DON'T DIE / WONDERING à la bombe blanche (recopié d'une photo donnée par l'utilisateur),
#      sur la travée de gauche ; la travée de droite est propre. Les autres graffitis essayés restent dans le kit :
#      A1 le throw-up de la référence relevé sur l'image, très effacé ; A2 un throw-up argent (NORA) ; A3 un rideau vécu
#      (repeints au rouleau, anciens graffitis en fantôme, tags, autocollants). Sans coulures : elles font faux ;
#   B  le même mot, rempli : un dégradé orange-rose, un contour noir, un relief bleu nuit, des reflets ; une affiche
#      « For rent » scotchée et des autocollants sur la travée de droite ;
#   C  une peinture de rideau (comme celles des commerçants japonais) sur les deux travées : le nom de la quincaillerie,
#      un coucher de soleil sur la mer, un train sur un pont ; une petite signature dans un coin.
# Écrit ville/textures/rideau/<variante>/{b1,b2}.png (avec faces.html), par ville/outils/faces.mjs (data-transparent).
# usage : python3 ville/outils/rideau_faces.py [A,B,C]
import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tags as tg

RACINE = Path(__file__).resolve().parents[2]
VARS = (sys.argv[1] if len(sys.argv) > 1 else 'A,B,C').split(',')
W, H, POTEAU = 1730, 2540, 120          # une travée, et le poteau du milieu (pour la peinture continue de C)
D, R, F = "'DIN Alternate'", "'Arial Rounded MT Bold'", "'Futura'"

def face(nom, corps):
    return f'<div data-face="{nom}" data-transparent style="position:relative;width:{W}px;height:{H}px;overflow:hidden;flex:none">{corps}</div>'

# les lettres en bulles : (lettre, x, y de la ligne de base, rotation)
# mesuré sur la référence : le graffiti couvre x = 5,42–6,87 m et z = 1,32–2,16 m, soit ici x = 170–1 620, y = 630–1 470
LETTRES = [('M', 225, 1380, -5), ('O', 600, 1345, 3), ('G', 900, 1395, -4), ('U', 1215, 1335, 6)]
TAILLE, GONFLE, TRAIT = 800, 36, 20
POLICE = "'Futura-CondensedMedium'"

def defs_lettres(pre):
    out = []
    for k, (l, x, y, r) in enumerate(LETTRES):
        out.append(f'<text id="{pre}{k}" x="{x}" y="{y}" transform="rotate({r} {x + 170} {y - 300})" font-family={POLICE} font-size="{TAILLE}">{l}</text>')
    return ''.join(out)

def bulles_contour(pre, couleur='#14110E'):
    """Le contour seul : chaque lettre gonflée, son trait caché là où une lettre suivante passe par-dessus."""
    n = len(LETTRES); masques = []; traits = []
    for i in range(n):
        cache = f'<use href="#{pre}{i}" fill="black" stroke="black" stroke-width="{2 * GONFLE}" stroke-linejoin="round"/>'
        cache += ''.join(f'<use href="#{pre}{j}" fill="black" stroke="black" stroke-width="{2 * (GONFLE + TRAIT)}" stroke-linejoin="round"/>' for j in range(i + 1, n))
        masques.append(f'<mask id="{pre}m{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="white"/>{cache}</mask>')
        traits.append(f'<use href="#{pre}{i}" fill="{couleur}" stroke="{couleur}" stroke-width="{2 * (GONFLE + TRAIT)}" stroke-linejoin="round" mask="url(#{pre}m{i})"/>')
    return ''.join(masques), ''.join(traits)

def coulures(pts, couleur, ep=7):
    return ''.join(f'<path d="M{x} {y} L{x + 2} {y + l}" stroke="{couleur}" stroke-width="{ep}" stroke-linecap="round" fill="none" opacity="0.9"/>' for x, y, l in pts)

def signature(x, y, mot, couleur, taille=150, rot=-8):
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" font-family={R} font-size="{taille}" fill="none" stroke="{couleur}" '
            f'stroke-width="12" stroke-linejoin="round" stroke-linecap="round" font-style="italic">{mot}</text>')

def svg(corps, defs=''):
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg"><defs>{defs}</defs>{corps}</svg>'

def rainures(pre, force=0.3):
    """Les joints entre les lames (pas de 75 mm) : la bombe y dépose un peu moins."""
    lignes = ''.join(f'<rect x="0" y="{2397.5 - 75 * k - 4:.1f}" width="{W}" height="8" fill="black" opacity="{force}"/>' for k in range(32))
    return (f'<filter id="{pre}rf"><feGaussianBlur stdDeviation="2.5"/></filter>'
            f'<mask id="{pre}rain" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="white"/>'
            f'<g filter="url(#{pre}rf)">{lignes}</g></mask>')

# Le throw-up de A, relevé trait par trait sur la référence (en pixels de l'image, 736 × 345), puis projeté sur la travée de
# gauche (le mur est de face, à 12 m : 1 px de l'image = 19,6 mm). Les lettres se fondent en un seul nuage : un contour
# extérieur, quelques traits intérieurs (la séparation des lettres, la fente du U, l'œil du O). Derrière le poteau électrique,
# que la référence cache, le trait est prolongé.
TU_CONTOUR = [(632.3, 146), (632.8, 142.5), (634.2, 139.3), (636.5, 137.6), (638.8, 137.9), (640.6, 139.4),
              (641.8, 135), (643.4, 132.3), (646.5, 130.8), (648.8, 131.2), (650.3, 134.6),
              (652, 131.5), (654.5, 129.2), (657.5, 128), (661, 127.5), (663.5, 128.3), (665.2, 129.6),
              (666, 126), (668, 123), (671, 121), (675, 119.8), (679, 119.5), (683, 120.4), (687, 122), (691, 124.3),
              (695, 126.8), (698.5, 130), (701, 134.5), (702.5, 139.5), (701.5, 144), (698.5, 147), (694.5, 148.5),
              (695.6, 150.8), (696, 153.5), (694.5, 156), (691.5, 157), (687.5, 156.6), (684.6, 154.6), (681, 152.6),
              (676.5, 151.9), (672.6, 152.2), (672.3, 155), (671.8, 158), (670.3, 161.2), (667.5, 163.3), (664.6, 162.6),
              (661.6, 160.4), (657.6, 159.4), (653, 160.2), (648, 162), (643, 163.7), (639, 164.3), (635.5, 163),
              (633, 160), (632, 155.5), (631.9, 150)]
TU_TRAITS = [
    [(650.3, 134.6), (650.9, 138.5), (650.7, 143), (651.2, 147.5), (652.8, 150.3), (655.8, 151.3), (659, 150.6),
     (662, 149.4), (665.5, 149.3), (668.5, 150.4), (670.8, 151.6)],                               # le bas du O
    [(665.2, 129.6), (666, 133), (666.2, 137), (665.4, 140.4), (664.2, 142.1), (667, 141.9), (670, 142.8),
     (672, 145), (672.7, 148.2), (672.6, 152.2)],                                                 # le O, puis le haut du G
    [(676.1, 131.4), (676.3, 136), (676.6, 141.2)],                                               # la fente du U
    [(657.2, 137.4), (657.4, 140.3)],                                                             # l'œil du O
    [(640.6, 139.4), (640.8, 141.4)],                                                             # entre les deux bosses du M
]
def tu_xy(px, py):
    """Un point de la référence → un pixel de la travée de gauche (x de 5,25 à 6,98 m, z de 2,79 à 0,25 m)."""
    x = (px - 354) / 613.3 * 12; z = 1.15 + (172.5 - py) / 613.3 * 12
    return (x - 5.25) * 1000, (2.79 - z) * 1000

def lisse(pts, ferme=False):
    """Une courbe qui passe par les points (Catmull-Rom → Bézier)."""
    P = [tu_xy(*q) for q in pts]; n = len(P)
    seg = range(n) if ferme else range(n - 1)
    def at(k): return P[k % n] if ferme else P[max(0, min(n - 1, k))]
    d = f'M{P[0][0]:.1f} {P[0][1]:.1f}'
    for k in seg:
        p0, p1, p2, p3 = at(k - 1), at(k), at(k + 1), at(k + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d + (' Z' if ferme else '')

NOIR, CREME, ARGENT = '#141113', '#EFE5CF', '#B4B8BD'

def variante_A1():
    """Le nuage : le throw-up de la référence, blanc cerné de noir, passé au soleil et à moitié parti."""
    nuage = lisse(TU_CONTOUR, True)
    traits = [nuage] + [lisse(t) for t in TU_TRAITS]
    defs = (tg.f_bombe('a1b', W, H, net=1.3, halo=6, halo_a=0.22, gouttes=0.5, dep=6, graine=5) + tg.f_flou('a1f', W, H, 9)
            + tg.f_usure('a1u', W, H, graine=21, fond=0.45, contraste=0.6, grain=0.5) + rainures('a1'))
    fond = f'<path d="{nuage}" fill="{CREME}" filter="url(#a1f)"/>'
    contour = ''.join(f'<path d="{d}" fill="none" stroke="{NOIR}" stroke-width="{e}" stroke-linecap="round" stroke-linejoin="round"/>'
                      for d, e in zip(traits, (17, 16, 16, 15, 14, 14)))
    corps = (f'<g mask="url(#a1rain)" filter="url(#a1u)"><g opacity="0.17">{fond}</g>'
             f'<g filter="url(#a1b)" opacity="0.8">{contour}</g></g>')
    return [face('b1', svg(corps, defs)), face('b2', svg(''))]

def variante_A2():
    """Le chrome : un throw-up argent cerné de noir (NORA), avec ses reflets, signé, un peu passé."""
    mot, u, corps_, trait = 'NORA', 440, 0.3, 0.06
    poses = [(0.05, -5, 1.0), (-0.07, 4, 1.05), (0.03, -3, 0.97), (-0.05, 6, 1.03)]
    larg = tg.avance(mot, u, corps_, 0.55, poses)
    x0, y0 = 870 - larg / 2, 790
    d, rempl, cont, T = tg.throwup('a2', mot, x0, y0, u, corps_, trait, 0.55, poses, fond=ARGENT, ligne=NOIR)
    xs = []; x = x0                                     # les lettres : leur gauche, leur droite, leur bas (pour la signature)
    for l, p in zip(mot, poses):
        xs.append((x, x + tg.BULLES[l][0] * u * p[2], y0 + p[0] * u + u * p[2])); x += (tg.BULLES[l][0] + corps_ * 0.55) * u * p[2]
    bas = lambda k: xs[k][2] + (corps_ / 2 + trait) * u - 6
    sig, lsig = tg.tag('NORA', xs[0][0] + 170, bas(0) + 120, 105, 9, NOIR, graine=4, fiorit=('souligne',))
    crew, _ = tg.tag('HKN', xs[0][0] + 170 + lsig + 30, bas(0) + 145, 70, 7, NOIR, graine=9)
    etoile = (f'<path d="M{xs[1][1] - 40} {y0 - 40} l0 70 M{xs[1][1] - 75} {y0 - 5} l70 0" stroke="white" stroke-width="9" stroke-linecap="round"/>'
              f'<path d="M{xs[1][1] - 62} {y0 - 27} l44 44 M{xs[1][1] - 18} {y0 - 27} l-44 44" stroke="white" stroke-width="5" stroke-linecap="round"/>')
    defs = (d + tg.f_bombe('a2r', W, H, net=2, halo=13, halo_a=0.33, gouttes=0.9, dep=8, graine=3)
            + tg.f_bombe('a2c', W, H, net=1.2, halo=6, halo_a=0.25, gouttes=0.6, dep=8, graine=3)
            + tg.f_bombe('a2s', W, H, net=0.9, halo=4, halo_a=0.2, gouttes=0.4, dep=3, graine=8)
            + tg.f_usure('a2p', W, H, graine=13, fond=0.62, contraste=0.45, grain=0.8, freq='0.0015 0.03')
            + tg.f_usure('a2u', W, H, graine=31, fond=0.55, contraste=0.55, grain=0.55) + rainures('a2', 0.25))
    corps = (f'<g mask="url(#a2rain)" filter="url(#a2u)" opacity="0.93">'
             f'<g filter="url(#a2p)"><g filter="url(#a2r)">{rempl}</g></g>'
             f'<g filter="url(#a2c)">{cont}</g>'
             f'<g filter="url(#a2s)">{etoile}{sig}{crew}</g></g>')
    return [face('b1', svg(corps, defs)), face('b2', svg(''))]

def buff(id_, x0, x1, y0, y1, couleur, graine, rouleau=230):
    """Un repeint du commerçant au rouleau : des passes verticales qui se chevauchent, chacune un peu plus ou moins chargée,
    aux bouts irréguliers ; une teinte qui ne colle pas tout à fait à celle du rideau."""
    import random
    rnd = random.Random(graine); passes = []; x = x0
    while x < x1:
        w = min(rouleau, x1 - x + 40)
        a, b = y0 + rnd.uniform(-45, 45), y1 + rnd.uniform(-45, 45)
        k = rnd.uniform(0.93, 1.07); r, g, b_ = (int(couleur[i:i + 2], 16) for i in (1, 3, 5))
        teinte = '#%02X%02X%02X' % tuple(min(255, round(c * k)) for c in (r, g, b_))
        passes.append(f'<rect x="{x:.0f}" y="{a:.0f}" width="{w:.0f}" height="{b - a:.0f}" rx="18" fill="{teinte}"/>')
        x += rouleau - rnd.uniform(30, 70)
    return (f'<filter id="{id_}" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="{graine}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="10" xChannelSelector="R" yChannelSelector="G" result="d"/>'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.09 0.05" numOctaves="2" seed="{graine + 3}" result="r"/>'
            f'<feColorMatrix in="r" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0.2 0 0 0 0.93" result="rm"/>'
            f'<feComposite in="d" in2="rm" operator="in"/></filter>',
            f'<g filter="url(#{id_})">{"".join(passes)}</g>')

def variante_A3():
    """Le rideau vécu : de vieux graffitis repeints par le commerçant (une plaque d'un brun qui ne colle pas), de nouveaux tags
    par-dessus, un petit throw-up argent en bas, deux autocollants."""
    BRUN = '#684431'
    # les vieux : le throw-up de la référence, deux tags ; ils restent en fantôme sous le repeint
    nuage = lisse(TU_CONTOUR, True)
    vieux = (f'<g opacity="0.2"><path d="{nuage}" fill="{CREME}"/></g><g opacity="0.75">'
             + ''.join(f'<path d="{dd}" fill="none" stroke="{NOIR}" stroke-width="16" stroke-linecap="round"/>' for dd in [nuage] + [lisse(t) for t in TU_TRAITS]) + '</g>')
    v2, _ = tg.tag('SAKU', 260, 1560, 170, 13, '#8E1E22', graine=2, fiorit=('souligne',))
    fb1, buff1 = buff('a3f1', 120, 1490, 600, 1540, BRUN, 7)
    fb2, buff2 = buff('a3f2', 1190, 1680, 330, 650, '#6E4A35', 17)
    # les nouveaux
    ten, lten = tg.tag('TEN', 330, 840, 380, 32, NOIR, pente=-12, graine=11, fiorit=('couronne', 'souligne'))
    hebi, _ = tg.tag('HEBI', 1040, 1430, 125, 8, '#B3262B', pente=-10, graine=5, fiorit=('etoile',))
    saku, _ = tg.tag('SAKU', 1250, 410, 150, 12, NOIR, graine=3, fiorit=('points',))
    d, rempl, cont, T = tg.throwup('a3', 'UMI', 230, 1700, 230, 0.3, 0.05, 0.55, [(0.03, -4, 1.0), (-0.05, 3, 1.04), (0.02, 5, 1.0)],
                                  fond=ARGENT, ligne=NOIR, reflets=True)
    defs1 = (fb1 + fb2 + d + tg.f_bombe('a3n', W, H, net=1.3, halo=7, halo_a=0.28, gouttes=0.8, dep=5, graine=6)
             + tg.f_bombe('a3m', W, H, net=0.8, halo=3, halo_a=0.15, gouttes=0.2, dep=3, graine=9)
             + tg.f_bombe('a3r', W, H, net=1.8, halo=10, halo_a=0.3, gouttes=0.8, dep=6, graine=4)
             + tg.f_usure('a3v', W, H, graine=41, fond=0.35, contraste=0.7, grain=0.45)
             + tg.f_usure('a3u', W, H, graine=43, fond=0.7, contraste=0.4, grain=0.7) + rainures('a3', 0.25))
    b1 = (f'<g mask="url(#a3rain)">'
          f'<g filter="url(#a3v)"><g filter="url(#a3n)">{vieux}{v2}</g></g>'
          f'{buff1}{buff2}<g opacity="0.07" filter="url(#a3v)">{vieux}{v2}</g>'
          f'<g filter="url(#a3u)"><g filter="url(#a3r)">{rempl}</g><g filter="url(#a3n)">{cont}{ten}</g>'
          f'<g filter="url(#a3m)">{hebi}{saku}</g></g></g>')
    # la travée de droite : un vieux tag argent passé, un tag noir frais, deux autocollants
    nora, _ = tg.tag('NORA', 180, 980, 300, 24, ARGENT, pente=-16, graine=7, fiorit=('souligne',))
    hkn, _ = tg.tag('HKN', 950, 1500, 210, 16, NOIR, pente=-12, graine=12, fiorit=('fleche',))
    marq, _ = tg.tag('TEN', 30, 40, 70, 7, NOIR, graine=11)
    coll1 = (f'<g transform="translate(560 1560) rotate(-7)"><rect width="300" height="200" rx="8" fill="#F4F1EA"/>'
             f'<rect y="0" width="300" height="56" rx="8" fill="#C8272D"/><rect y="40" width="300" height="16" fill="#C8272D"/>'
             f'<g transform="translate(40 80)">{marq}</g></g>')
    coll2 = (f'<g transform="translate(1270 1220) rotate(12)"><circle r="95" fill="#F2C230"/><circle r="70" fill="none" stroke="#141113" stroke-width="6"/>'
             f'<text x="0" y="22" text-anchor="middle" font-family={D} font-size="64" fill="#141113">HKN</text></g>')
    defs2 = (tg.f_bombe('a3n', W, H, net=1.3, halo=7, halo_a=0.28, gouttes=0.8, dep=5, graine=6)
             + tg.f_usure('a3v', W, H, graine=47, fond=0.3, contraste=0.7, grain=0.45)
             + tg.f_usure('a3s', W, H, graine=49, fond=0.85, contraste=0.3, grain=0.9) + rainures('a3', 0.25))
    b2 = (f'<g mask="url(#a3rain)"><g filter="url(#a3v)" opacity="0.6"><g filter="url(#a3n)">{nora}</g></g>'
          f'<g filter="url(#a3n)">{hkn}</g>'
          f'<g filter="url(#a3s)">{coll1}{coll2}</g></g>')
    return [face('b1', svg(b1, defs1)), face('b2', svg(b2, defs2))]

# le message : les lettres comme sur la photo (des capitales rondes et larges, tracées d'un geste), en unités de hauteur
MESSAGE = {
    'D': (0.62, [('L', [(0.02, -0.02), (0.0, 1.02)]), [(0.0, 0.0), (0.32, 0.02), (0.6, 0.3), (0.6, 0.7), (0.34, 0.98), (0.0, 1.0)]]),
    'O': (0.62, [tg.ellipse(0.31, 0.5, 0.31, 0.5, 12, -80) + [tg.ellipse(0.31, 0.5, 0.31, 0.5, 12, -80)[0], (0.33, -0.06)]]),
    'N': (0.56, [('L', [(0.0, 1.02), (0.02, 0.0), (0.54, 1.0), (0.56, -0.04)])]),
    'T': (0.6, [('L', [(0.0, 0.03), (0.62, -0.02)]), ('L', [(0.31, 0.0), (0.3, 1.02)])]),
    'I': (0.04, [('L', [(0.0, -0.02), (0.0, 1.02)])]),
    'E': (0.48, [('L', [(0.5, 0.0), (0.02, 0.02), (0.0, 1.0), (0.5, 0.98)]), ('L', [(0.02, 0.5), (0.4, 0.49)])]),
    'W': (0.8, [('L', [(0.0, -0.02), (0.18, 1.0), (0.4, 0.3), (0.6, 1.0), (0.8, -0.04)])]),
    'R': (0.52, [('L', [(0.02, 1.04), (0.02, 0.0)]), [(0.02, 0.0), (0.36, 0.04), (0.5, 0.24), (0.36, 0.46), (0.04, 0.5)], ('L', [(0.2, 0.5), (0.54, 1.04)])]),
    'G': (0.62, [[(0.6, 0.14), (0.34, -0.02), (0.06, 0.18), (0.0, 0.55), (0.16, 0.9), (0.38, 1.0), (0.6, 0.84), (0.6, 0.56), (0.36, 0.56)]]),
    "'": (0.04, [('L', [(0.02, -0.04), (-0.02, 0.24)])]),
    '|': (0.04, [('L', [(0.03, -0.02), (0.0, 0.4)])]),          # le I de WONDERING, écrit court et haut, comme sur la photo
}

def variante_A4():
    """Le message de la photo : DON'T DIE / WONDERING, à la bombe blanche, en capitales rondes tracées vite, en deux lignes qui
    descendent un peu vers la droite ; le I de WONDERING écrit court. Sans coulures."""
    BLANC = '#F3F1EC'; h, ep = 210, 32
    l1, _ = tg.tag("DON'T DIE", 150, 760, h, ep, BLANC, pente=-2, espace=0.22, graine=31, rot_max=3, h_var=(0.95, 1.07), glyphes=MESSAGE, lisses='DOG')
    l2, _ = tg.tag('WONDER|NG', 130, 760 + h * 1.55, h, ep, BLANC, pente=-2, espace=0.22, graine=32, rot_max=3, h_var=(0.95, 1.07), glyphes=MESSAGE, lisses='DOG')
    defs = (tg.f_bombe('a4b', W, H, net=2.8, halo=11, halo_a=0.35, gouttes=1.0, dep=7, freq=0.015, graine=12)
            + tg.f_usure('a4u', W, H, graine=55, fond=0.7, contraste=0.45, grain=0.7) + rainures('a4', 0.3))
    corps = (f'<g mask="url(#a4rain)" filter="url(#a4u)" opacity="0.92"><g filter="url(#a4b)">'
             f'<g transform="rotate(4 150 760)">{l1}</g><g transform="rotate(5 130 {760 + h * 1.55:.0f})">{l2}</g></g></g>')
    return [face('b1', svg(corps, defs)), face('b2', svg(''))]

def variante_B():
    d = defs_lettres('b') + ('<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox">'
                             '<stop offset="0" stop-color="#FFB13B"/><stop offset="0.55" stop-color="#FF5E7E"/><stop offset="1" stop-color="#C2338F"/></linearGradient>')
    corps = []
    for k in range(len(LETTRES)):          # chaque lettre : son relief, son contour, son remplissage (la suivante passe dessus)
        corps.append(f'<use href="#b{k}" transform="translate(26 30)" fill="#1C2A5C" stroke="#1C2A5C" stroke-width="{2 * (GONFLE + TRAIT)}" stroke-linejoin="round"/>')
        corps.append(f'<use href="#b{k}" fill="#111" stroke="#111" stroke-width="{2 * (GONFLE + TRAIT)}" stroke-linejoin="round"/>')
        corps.append(f'<use href="#b{k}" fill="url(#bg)" stroke="url(#bg)" stroke-width="{2 * GONFLE}" stroke-linejoin="round"/>')
        corps.append(f'<use href="#b{k}" fill="none" stroke="#7A1E55" stroke-width="8" stroke-linejoin="round" opacity="0.7"/>')
    for x, y in ((230, 1050), (660, 1020), (1010, 1060), (1350, 1030)):   # les reflets
        corps.append(f'<path d="M{x} {y} q 40 -30 90 -20" stroke="white" stroke-width="16" stroke-linecap="round" fill="none"/><circle cx="{x + 120}" cy="{y - 14}" r="9" fill="white"/>')
    b1 = svg(''.join(corps) + coulures([(400, 1460, 110), (1090, 1470, 70)], '#C2338F', 9) + signature(1250, 1660, 'mg', '#111', 110), d)
    affiche = (f'<div style="position:absolute;left:520px;top:880px;width:594px;height:840px;background:#F7F5EE;transform:rotate(-1.5deg);box-shadow:0 0 0 1px #ddd">'
               f'<div style="margin:60px 50px 0;font-family:{D};font-size:120px;color:#1D3F8F;line-height:1">FOR RENT</div>'
               f'<div style="margin:24px 50px 0;font-family:{D};font-size:46px;color:#222;letter-spacing:2px">TENANT WANTED · 1F</div>'
               f'<div style="margin:50px 50px 0;width:494px;height:4px;background:#1D3F8F"></div>'
               f'<div style="margin:40px 50px 0;font-family:{D};font-size:50px;color:#222;line-height:1.35;white-space:nowrap">Shop · 42 m²<br>Hakoniwa Sta. · 1 min</div>'
               f'<div style="position:absolute;left:50px;bottom:60px;font-family:{D};font-size:44px;color:#1D3F8F">Hakoniwa Realty<br><span style="font-size:52px">03-0000-4721</span></div></div>')
    scotch = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:150px;height:46px;background:rgba(235,225,190,0.75);transform:rotate({r}deg)"></div>'
                     for x, y, r in ((470, 870, -40), (1050, 860, 38), (470, 1690, 40), (1050, 1700, -38)))
    autocollants = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};border-radius:{br};transform:rotate({r}deg);'
                           f'font-family:{D};font-size:{fs}px;color:{tc};display:flex;align-items:center;justify-content:center">{t}</div>'
                           for x, y, w, h, c, br, r, fs, tc, t in (
                               (230, 1240, 160, 160, '#F2D23A', '50%', 0, 46, '#111', 'mg'),
                               (300, 1460, 220, 90, '#E8E8E8', '8px', -7, 40, '#C23', 'NO PARKING'),
                               (1290, 1300, 190, 120, '#111', '6px', 9, 54, '#7CF', 'Kumo'),
                               (1330, 1500, 130, 130, '#D84B8B', '50%', 0, 40, '#fff', '★')))
    b2 = svg(signature(1180, 640, 'mogu', '#1B1714', 140, -5)).replace('<svg ', '<svg style="position:absolute;left:0;top:0" ')
    return [face('b1', b1), face('b2', b2 + affiche + scotch + autocollants)]

def scene_C():
    """La peinture continue des deux travées (3 580 × 2 540), le poteau du milieu compris."""
    L = 2 * W + POTEAU
    vagues = ''.join(f'<path d="M0 {y} ' + ''.join(f'q {60} {-a} {120} 0 t {120} 0 ' for _ in range(L // 240 + 1)) + f'" stroke="{c}" stroke-width="{ep}" fill="none"/>'
                     for y, a, c, ep in ((1780, 18, '#9ED3E0', 10), (1900, 22, '#7BBBD0', 12), (2040, 26, '#5DA0BE', 14), (2200, 30, '#4A86A8', 16)))
    pont = ''.join(f'<rect x="{x}" y="1500" width="40" height="300" fill="#3D2A3A"/>' for x in range(1500, 3300, 260))
    train = (f'<rect x="1880" y="1385" width="820" height="100" rx="40" fill="#F4EBDD"/><rect x="1880" y="1455" width="820" height="18" fill="#2E8B6E"/>'
             + ''.join(f'<rect x="{x}" y="1405" width="70" height="38" rx="6" fill="#3D2A3A"/>' for x in range(1930, 2650, 110)))
    return f'''<svg width="{L}" height="{H}" viewBox="0 0 {L} {H}" xmlns="http://www.w3.org/2000/svg">
      <defs><linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6E7C8"/><stop offset="0.45" stop-color="#F7B77A"/><stop offset="0.75" stop-color="#EE7F68"/></linearGradient>
      <linearGradient id="mer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9E4E8"/><stop offset="1" stop-color="#3E7FA3"/></linearGradient></defs>
      <rect width="{L}" height="{H}" fill="url(#ciel)"/>
      <circle cx="{L * 0.30:.0f}" cy="1560" r="330" fill="#FFF1C9" opacity="0.95"/>
      <path d="M0 1560 Q 500 1380 1000 1520 T 2100 1500 T 3580 1470 V 1700 H 0 Z" fill="#B8697A"/>
      <rect x="0" y="1700" width="{L}" height="840" fill="url(#mer)"/>
      {vagues}
      <rect x="1400" y="1485" width="2180" height="30" fill="#3D2A3A"/>{pont}{train}
      <path d="M150 700 q 40 -40 80 0 q 40 -40 80 0" stroke="#7A3B3B" stroke-width="12" fill="none"/>
      <path d="M520 860 q 30 -30 60 0 q 30 -30 60 0" stroke="#7A3B3B" stroke-width="10" fill="none"/>
      <text x="{W / 2:.0f}" y="420" text-anchor="middle" font-family={F} font-weight="700" font-size="250" fill="#7A2E1F" letter-spacing="8">Mori</text>
      <text x="{W + POTEAU + W / 2:.0f}" y="420" text-anchor="middle" font-family={F} font-weight="700" font-size="250" fill="#7A2E1F" letter-spacing="8">Hardware</text>
      <text x="{W / 2:.0f}" y="560" text-anchor="middle" font-family={D} font-size="100" fill="#7A2E1F" letter-spacing="20">TOOLS · KEYS</text>
      <text x="{W + POTEAU + W / 2:.0f}" y="560" text-anchor="middle" font-family={D} font-size="100" fill="#7A2E1F" letter-spacing="20">PAINT · SINCE 1962</text>
      <text x="{L - 120}" y="2440" text-anchor="end" font-family={D} font-size="80" fill="#F6E7C8" letter-spacing="6">CLOSED ON SUNDAYS · OPEN 9–19</text>
      <text x="180" y="2380" transform="rotate(-6 180 2380)" font-family={R} font-size="130" font-style="italic" fill="none" stroke="#1B1714" stroke-width="11" stroke-linejoin="round">mogu</text>
    </svg>'''

def variante_C():
    s = scene_C()
    return [face('b1', f'<div style="position:absolute;left:0;top:0">{s}</div>'),
            face('b2', f'<div style="position:absolute;left:-{W + POTEAU}px;top:0">{s}</div>')]

GEN = dict(A=variante_A4, A1=variante_A1, A2=variante_A2, A3=variante_A3, A4=variante_A4, B=variante_B, C=variante_C)
for v in VARS:
    out = RACINE / 'ville/textures/rideau' / v; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;display:flex;gap:20px;width:max-content}</style></head><body>'
            + ''.join(GEN[v]()) + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '1'], check=True)
