# Les graffitis de la ville, dessinés en SVG pour les peintures (rideau_faces.py), 1 px = 1 mm :
#   - le trait de bombe : la main qui tremble, un bord flou, le halo et les gouttelettes autour du trait ;
#   - l'usure (le soleil, la pluie, le temps) ; coulure() reste dans la boîte, mais on n'en dessine plus (elles font faux) ;
#   - les throw-ups : des lettres en bulles, gonflées à partir de leur squelette, remplies d'abord, puis cernées lettre par
#     lettre (le trait d'une lettre s'arrête où la suivante passe par-dessus), avec leurs fentes et leurs reflets ;
#   - les tags : une écriture à main levée, penchée, chaque lettre un peu de travers, avec ses fioritures.
# Tous les noms sont inventés.
import math, random

def courbe(P, ferme=False, lisse=True):
    """Le chemin SVG qui passe par les points : lissé (Catmull-Rom → Bézier) ou en lignes droites."""
    n = len(P)
    if not lisse:
        return 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in P) + (' Z' if ferme else '')
    def at(k): return P[k % n] if ferme else P[max(0, min(n - 1, k))]
    d = f'M{P[0][0]:.2f} {P[0][1]:.2f}'
    for k in (range(n) if ferme else range(n - 1)):
        p0, p1, p2, p3 = at(k - 1), at(k), at(k + 1), at(k + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}'
    return d + (' Z' if ferme else '')

def ellipse(cx, cy, rx, ry, n=14, rot=0.0):
    a0 = math.radians(rot)
    return [(cx + rx * math.cos(a0 + 2 * math.pi * k / n), cy + ry * math.sin(a0 + 2 * math.pi * k / n)) for k in range(n)]

# ── le trait de bombe ──
def f_bombe(id, W, H, net=1.4, halo=7.0, halo_a=0.28, gouttes=1.0, dep=6, freq=0.02, graine=1):
    """La main (un déplacement doux), le bord du trait un peu flou, le halo de la bombe et ses gouttelettes."""
    return f'''<filter id="{id}" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
  <feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="2" seed="{graine}" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="{dep}" xChannelSelector="R" yChannelSelector="G" result="d"/>
  <feGaussianBlur in="d" stdDeviation="{net}" result="c"/>
  <feGaussianBlur in="d" stdDeviation="{halo}" result="h"/>
  <feComponentTransfer in="h" result="h2"><feFuncA type="linear" slope="{halo_a}"/></feComponentTransfer>
  <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="1" seed="{graine + 7}" result="g"/>
  <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  14 0 0 0 -8.6" result="gd"/>
  <feGaussianBlur in="d" stdDeviation="{halo * 1.9:.1f}" result="h3"/>
  <feComponentTransfer in="h3" result="h4"><feFuncA type="linear" slope="{gouttes}"/></feComponentTransfer>
  <feComposite in="h4" in2="gd" operator="in" result="dots"/>
  <feMerge><feMergeNode in="h2"/><feMergeNode in="dots"/><feMergeNode in="c"/></feMerge>
</filter>'''

def f_usure(id, W, H, graine=3, fond=0.3, contraste=0.8, grain=0.45, freq='0.006 0.012'):
    """L'usure : une peinture partie par plaques (bruit large) et piquée (bruit fin)."""
    return f'''<filter id="{id}" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
  <feTurbulence type="fractalNoise" baseFrequency="{freq}" numOctaves="3" seed="{graine}" result="p"/>
  <feColorMatrix in="p" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  {contraste} 0 0 0 {fond}" result="pm"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.5" numOctaves="1" seed="{graine + 5}" result="g"/>
  <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0.9 0 0 0 {grain}" result="gm"/>
  <feComposite in="SourceGraphic" in2="pm" operator="in" result="s1"/>
  <feComposite in="s1" in2="gm" operator="in"/>
</filter>'''

def f_flou(id, W, H, s):
    return f'<filter id="{id}" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><feGaussianBlur stdDeviation="{s}"/></filter>'

def coulure(x, y, l, e, couleur, op=1.0):
    """Une coulure : un filet qui s'amincit en descendant, une goutte au bout."""
    return (f'<path d="M{x - e * 0.6:.1f} {y} Q{x:.1f} {y + l * 0.15:.1f} {x + 0.6:.1f} {y + l * 0.45:.1f} T{x - 0.5:.1f} {y + l:.1f}" stroke="{couleur}" '
            f'stroke-width="{e:.1f}" stroke-linecap="round" fill="none" opacity="{op}"/>'
            f'<ellipse cx="{x - 0.5:.1f}" cy="{y + l + e * 0.2:.1f}" rx="{e * 0.75:.1f}" ry="{e * 0.95:.1f}" fill="{couleur}" opacity="{op}"/>')

# ── les throw-ups : chaque lettre, son squelette (des traits en unités de hauteur : 0 en haut, 1 sur la ligne de base),
#    une liste de (points, fermé, lissé) ; puis ses fentes (des traits fins, dans la lettre) ──
BULLES = {
    'N': (0.62, [([(0.0, 1.0), (0.02, 0.0), (0.6, 1.0), (0.62, 0.0)], False, False)], []),
    'O': (0.6, [(ellipse(0.3, 0.5, 0.3, 0.5), True, True)], []),
    'R': (0.6, [([(0.0, 1.0), (0.0, 0.0), (0.3, 0.0), (0.52, 0.13), (0.52, 0.35), (0.3, 0.48), (0.02, 0.48)], False, True),
                ([(0.2, 0.5), (0.6, 1.0)], False, False)], [[(0.2, 0.2), (0.24, 0.28)]]),
    'A': (0.62, [([(0.0, 1.0), (0.31, 0.0), (0.62, 1.0)], False, False), ([(0.14, 0.64), (0.48, 0.64)], False, False)],
          [[(0.31, 0.3), (0.31, 0.44)]]),
    'U': (0.6, [([(0.0, 0.0), (0.0, 0.66), (0.3, 1.0), (0.6, 0.66), (0.6, 0.0)], False, True)], [[(0.3, -0.1), (0.3, 0.5)]]),
    'M': (0.72, [([(0.0, 1.0), (0.02, 0.0), (0.36, 0.56), (0.7, 0.0), (0.72, 1.0)], False, False)], []),
    'I': (0.0, [([(0.0, 0.0), (0.0, 1.0)], False, False)], []),
}

def throwup(pre, mot, x0, y0, u, corps=0.3, trait=0.045, espace=0.55, poses=None, fond='#C9CCD0', ligne='#121012',
            reflet='#FFFFFF', reflets=True):
    """Un throw-up : renvoie (defs, remplissage, contours) en coordonnées de la travée.
    poses : par lettre (dy, rotation, échelle). Les lettres se chevauchent : chacune passe par-dessus la précédente."""
    poses = poses or [(0, 0, 1)] * len(mot)
    T = []; x = x0
    for k, l in enumerate(mot):
        larg = BULLES[l][0]; dy, rot, ech = poses[k]; s = u * ech
        cx, cy = larg * s / 2, s / 2
        T.append(f'translate({x + cx:.1f} {y0 + dy * u + cy:.1f}) rotate({rot}) translate({-cx:.1f} {-cy:.1f}) scale({s:.2f})')
        x += (larg + corps * espace) * s
    def chemins(l, larg_trait, couleur, extra=''):
        return ''.join(f'<path d="{courbe(P, f, li)}" fill="none" stroke="{couleur}" stroke-width="{larg_trait:.3f}" '
                       f'stroke-linecap="round" stroke-linejoin="round"{extra}/>' for P, f, li in BULLES[l][1])
    n = len(mot); defs = []; contours = []; fentes = []
    for i, l in enumerate(mot):
        caches = ''.join(f'<g transform="{T[j]}">{chemins(mot[j], corps + 2 * trait, "black")}</g>' for j in range(i + 1, n))
        defs.append(f'<mask id="{pre}m{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="4000" height="4000"><rect width="4000" height="4000" fill="white"/>'
                    f'<g transform="{T[i]}">{chemins(l, corps, "black")}</g>{caches}</mask>')
        defs.append(f'<mask id="{pre}f{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="4000" height="4000"><rect width="4000" height="4000" fill="white"/>{caches}</mask>')
        contours.append(f'<g mask="url(#{pre}m{i})"><g transform="{T[i]}">{chemins(l, corps + 2 * trait, ligne)}</g></g>')
        if BULLES[l][2]:
            f = ''.join(f'<path d="{courbe(P, False, False)}" stroke="{ligne}" stroke-width="{trait * 0.9:.3f}" stroke-linecap="round" fill="none"/>' for P in BULLES[l][2])
            fentes.append(f'<g mask="url(#{pre}f{i})"><g transform="{T[i]}">{f}</g></g>')
    remplissage = ''.join(f'<g transform="{T[i]}">{chemins(l, corps, fond)}</g>' for i, l in enumerate(mot))
    brillants = ''
    if reflets:
        brillants = ''.join(f'<g transform="{T[i]}"><path d="M{-0.04:.2f} {0.16:.2f} Q {0.0:.2f} {0.0:.2f} {0.14:.2f} {-0.06:.2f}" stroke="{reflet}" '
                            f'stroke-width="0.045" stroke-linecap="round" fill="none"/></g>' for i, l in enumerate(mot) if l != 'I')
    return ''.join(defs), remplissage + brillants, ''.join(contours) + ''.join(fentes), T

def avance(mot, u, corps=0.3, espace=0.55, poses=None):
    """La largeur d'un throw-up (les squelettes et le chevauchement), pour le placer."""
    poses = poses or [(0, 0, 1)] * len(mot)
    return sum((BULLES[l][0] + corps * espace) * u * p[2] for l, p in zip(mot, poses)) - corps * espace * u * poses[-1][2]

# ── les tags : une écriture à main levée (hauteur 1, 0 en haut, 1 sur la ligne de base) ──
MAIN = {
    'T': (0.62, [[(0.0, 0.04), (0.64, -0.03)], [(0.32, 0.0), (0.28, 1.0), (0.12, 1.12)]]),
    'E': (0.5, [[(0.52, 0.0), (0.04, 0.04), (0.0, 1.0), (0.52, 0.95)], [(0.02, 0.5), (0.42, 0.46)]]),
    'N': (0.52, [[(0.0, 1.02), (0.04, 0.0), (0.48, 1.0), (0.52, -0.08)]]),
    'H': (0.5, [[(0.02, -0.05), (0.0, 1.02)], [(0.48, -0.06), (0.5, 1.04)], [(0.0, 0.54), (0.5, 0.46)]]),
    'B': (0.46, [[(0.0, 1.0), (0.0, 0.0), (0.3, 0.02), (0.42, 0.2), (0.06, 0.46), (0.46, 0.62), (0.42, 0.92), (0.0, 1.0)]]),
    'I': (0.04, [[(0.02, -0.04), (0.0, 1.04)]]),
    'S': (0.48, [[(0.48, 0.08), (0.24, -0.02), (0.02, 0.16), (0.2, 0.46), (0.46, 0.7), (0.32, 1.0), (-0.04, 0.9)]]),
    'A': (0.54, [[(0.0, 1.02), (0.27, -0.06), (0.54, 1.0)], [(0.1, 0.64), (0.48, 0.58)]]),
    'K': (0.5, [[(0.0, -0.04), (0.0, 1.04)], [(0.48, -0.02), (0.04, 0.56), (0.52, 1.06)]]),
    'U': (0.5, [[(0.0, -0.04), (0.02, 0.74), (0.25, 1.0), (0.48, 0.74), (0.5, -0.06)]]),
    'M': (0.62, [[(0.0, 1.02), (0.04, 0.0), (0.31, 0.62), (0.58, -0.04), (0.62, 1.02)]]),
    'O': (0.5, [ellipse(0.25, 0.5, 0.26, 0.52, 12, -80) + [ellipse(0.25, 0.5, 0.26, 0.52, 12, -80)[0], (0.28, -0.08)]]),
    'R': (0.5, [[(0.0, 1.04), (0.02, 0.0), (0.36, 0.04), (0.44, 0.24), (0.06, 0.48), (0.52, 1.06)]]),
    'C': (0.5, [[(0.5, 0.1), (0.28, -0.02), (0.04, 0.2), (0.0, 0.55), (0.12, 0.88), (0.32, 1.0), (0.52, 0.9)]]),
    'L': (0.44, [[(0.02, -0.04), (0.0, 1.0), (0.46, 0.98)]]),
    'D': (0.5, [[(0.02, -0.02), (0.0, 1.02)], [(0.0, 0.0), (0.3, 0.04), (0.5, 0.35), (0.48, 0.72), (0.3, 0.97), (0.0, 1.0)]]),
    'J': (0.46, [[(0.08, -0.02), (0.5, -0.05)], [(0.34, -0.02), (0.36, 0.75), (0.22, 1.0), (0.02, 0.86)]]),
    'G': (0.52, [[(0.52, 0.12), (0.3, -0.02), (0.05, 0.18), (0.0, 0.55), (0.14, 0.9), (0.34, 1.0), (0.52, 0.85), (0.52, 0.58), (0.3, 0.58)]]),
    ',': (0.04, [[(0.03, 0.9), (-0.05, 1.14)]]),
    "'": (0.04, [[(0.02, -0.04), (-0.02, 0.22)]]),
}
LISSES = set('BSUORCDJG')

def tag(mot, x, y, h, ep, couleur, pente=-14, espace=0.14, graine=1, fiorit=(), extra='', rot_max=6, h_var=(0.92, 1.14), glyphes=None, lisses=''):
    """Un tag : le mot à main levée, posé à (x, y) (le haut de la première lettre), h de haut, trait de ep (mm).
    fiorit : 'souligne', 'couronne', 'etoile', 'fleche', 'points'."""
    rnd = random.Random(graine); out = []; cx = 0.0; bouts = []
    for l in mot:
        if l == ' ':
            cx += 0.4; continue
        larg, traits = (glyphes or {}).get(l) or MAIN[l]
        rot = rnd.uniform(-rot_max, rot_max); hy = rnd.uniform(*h_var); dy = rnd.uniform(-0.07, 0.07)
        g = []
        for P in traits:
            droit = isinstance(P, tuple) and P[0] == 'L'          # ('L', points) : un trait droit dans une lettre lissée
            if droit: P = P[1]
            Q = [(cx + px * 1.0, dy + (py - 0.5) * hy + 0.5) for px, py in P]
            g.append(f'<path d="{courbe(Q, False, (l in LISSES or l in lisses) and not droit)}"/>')
            bouts.append(Q[-1])
        out.append(f'<g transform="rotate({rot:.1f} {cx + larg / 2:.2f} 0.5)">{"".join(g)}</g>')
        cx += larg + espace
    fin = cx - espace
    if 'souligne' in fiorit:
        out.append(f'<path d="{courbe([(-0.1, 1.28), (fin * 0.4, 1.36), (fin * 0.85, 1.22), (fin + 0.35, 0.95)], False, True)}"/>')
    if 'fleche' in fiorit:
        out.append(f'<path d="{courbe([(fin + 0.14, 0.9), (fin + 0.35, 0.95), (fin + 0.26, 1.16)], False, False)}"/>')
    if 'couronne' in fiorit:
        cxr = rnd.uniform(0.1, 0.5)
        out.append(f'<path d="{courbe([(cxr, -0.18), (cxr + 0.02, -0.52), (cxr + 0.17, -0.32), (cxr + 0.3, -0.6), (cxr + 0.42, -0.32), (cxr + 0.58, -0.5), (cxr + 0.56, -0.16), (cxr, -0.18)], False, False)}"/>')
    if 'etoile' in fiorit:
        sx, sy, r = fin + 0.3, -0.15, 0.16
        pts = [(sx + r * math.sin(4 * math.pi * k / 5), sy - r * math.cos(4 * math.pi * k / 5)) for k in range(6)]
        out.append(f'<path d="{courbe(pts, False, False)}"/>')
    if 'points' in fiorit:
        out.append(f'<path d="M{fin + 0.22:.2f} 0.82 l0.001 0"/><path d="M{fin + 0.38:.2f} 0.8 l0.001 0"/>')
    s = h
    return (f'<g transform="translate({x:.1f} {y:.1f}) skewX({pente}) scale({s:.1f})" fill="none" stroke="{couleur}" stroke-width="{ep:.1f}" '
            f'stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"{extra}>'
            + ''.join(o.replace('<path ', '<path vector-effect="non-scaling-stroke" ') for o in out) + '</g>'), fin * h
