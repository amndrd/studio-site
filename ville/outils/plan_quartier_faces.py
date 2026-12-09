# Les faces du plan du quartier (scène 1, l'entrée du métro), dessinées en SVG et exportées en PNG, 1 px = 1 mm (×1,5) :
# 2,30 × 0,89 m, l'image vue dans le cadre.
# Le plan des alentours de la station Hakoniwa (H07, ligne Hotaru ; correspondance ligne Kaigan, K12), vu depuis la sortie 4 :
# les rues, la station et ses sorties, les lieux numérotés et leur index. Tout est inventé, en anglais, et reprend les lieux déjà
# posés dans la scène (Kawase Cycle, Kissa Akane, Sora Arcade, Torimaru, Hoshi Dental, Drug Sakura, Hakoniwa Realty…).
#   A  le plan de la vitrine (comme la référence) : le bandeau sombre, la carte, l'index ; le haut de la carte est la direction
#      dans laquelle on regarde.
#   B  le même plan pour le totem lumineux, et la face du socle (le nom de la station, la sortie 4).
#   C  le vieux plan peint de l'association du quartier : les îlots en couleurs tendres, les petites maisons, les plaques des
#      commerçants qui l'ont payé en bas ; passé et usé.
# Écrit ville/textures/plan_quartier/<variante>/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/plan_quartier_faces.py
# Retenu le 08/12 : A, le plan sous la vitre (les faces de B et C restent dans le kit).
# Le 09/12, les prototypes du plan éloigné de l'angle : A a aussi un plan compact de 1,25 × 0,925 m (carte_compacte : la carte
# recadrée autour de la station, l'index de ce qu'elle montre) et la face basse du totem (socle_compact, 1,25 × 0,91 m).
# usage : python3 ville/outils/plan_quartier_faces.py [A B C]  (sans rien : les trois)
import math, random, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tags as tg

RACINE = Path(__file__).resolve().parents[2]
W, H = 2300, 890                                              # l'image visible du plan, dans le cadre (mm)
D, HN, AV = "DIN Alternate", "Helvetica Neue", "Avenir Next"
MARINE, HOTARU, KAIGAN, JAUNE, ROUGE = '#1D2B4F', '#2E8B6E', '#1E88E5', '#F2C230', '#D7262F'

def t(x, y, s, taille, couleur='#222', police=HN, poids=500, ancre='start', extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{police}" font-size="{taille}" font-weight="{poids}" fill="{couleur}" '
            f'text-anchor="{ancre}" {extra}>{s}</text>')

def face(nom, w, h, corps, fond='none'):
    return (f'<div data-face="{nom}" style="position:relative;width:{w}px;height:{h}px;overflow:hidden;flex:none;background:{fond}">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;left:0;top:0">{corps}</svg></div>')

def pastille(x, y, lettre, num, couleur, r=34):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{couleur}" stroke-width="{r * 0.22:.1f}"/>'
            + t(x, y - r * 0.08, lettre, r * 0.62, '#1A1A1A', D, 700, 'middle') + t(x, y + r * 0.55, num, r * 0.5, '#1A1A1A', D, 700, 'middle'))

# ── la carte : les rues (axes, largeur), les îlots, les lieux. Repère de la carte : 1860 × 760 mm.
MW, MH = 1860, 760
RUES = [  # (points, largeur, nom)
    ([(0, 380), (MW, 380)], 70, 'Hakoniwa-dori'),
    ([(1000, 0), (1000, MH)], 54, 'Kaigan-dori'),
    ([(0, 130), (MW, 130)], 30, ''), ([(0, 600), (1000, 600)], 30, ''),
    ([(180, 0), (180, MH)], 26, ''), ([(430, 0), (430, MH)], 26, ''), ([(700, 0), (700, MH)], 24, ''),
    ([(1300, 0), (1300, MH)], 26, ''), ([(1580, 0), (1580, MH)], 26, ''),
    ([(0, 560), (430, 395)], 24, 'Shiomachi-dori'),
    ([(430, 250), (700, 250)], 12, ''), ([(430, 500), (1000, 500)], 12, ''), ([(860, 380), (860, 600)], 12, ''),
    ([(1300, 520), (1580, 520)], 12, ''),
]
ILOTS = [  # (x0, x1, y0, y1, type) ; type '' = des bâtiments
    (0, 180, 0, 130, ''), (180, 430, 0, 130, ''), (430, 700, 0, 130, ''), (700, 1000, 0, 130, ''), (1000, 1300, 0, 130, ''),
    (1300, 1580, 0, 130, ''), (1580, MW, 0, 130, ''),
    (0, 180, 130, 380, ''), (180, 430, 130, 380, 'parc'), (430, 700, 130, 250, ''), (430, 700, 250, 380, ''), (700, 1000, 130, 380, 'public'),
    (1000, 1300, 130, 250, ''), (1000, 1300, 250, 380, ''), (1300, 1580, 130, 250, ''), (1300, 1580, 250, 380, ''), (1580, MW, 130, 380, 'sanctuaire'),
    (0, 180, 380, 600, ''), (180, 430, 380, 600, ''), (430, 700, 380, 500, ''), (430, 700, 500, 600, ''),
    (700, 860, 380, 500, ''), (860, 1000, 380, 500, ''), (700, 860, 500, 600, ''), (860, 1000, 500, 600, ''),
    (1000, 1300, 380, MH, ''), (1300, 1580, 380, 520, 'public'), (1300, 1580, 520, MH, ''), (1580, MW, 380, MH, ''),
    (0, 180, 600, MH, ''), (180, 430, 600, MH, ''), (430, 700, 600, MH, 'ecole'), (700, 1000, 600, MH, ''),
]
RIVIERE = 'M 1120 790 C 1260 700, 1420 650, 1560 640 S 1780 610, 1900 600'
COULEURS = {'': '#ECE6D8', 'parc': '#CFE3BE', 'sanctuaire': '#D9E7C9', 'public': '#E6E0F0', 'ecole': '#F3E2CC'}

LIEUX = [  # (numéro, x, y, nom, groupe, détail)
    (1, 850, 225, 'Ward Branch Office', 'public', 'C2 · 3 min'), (2, 1060, 470, 'Police box', 'public', 'D3 · 1 min'),
    (3, 565, 190, 'Post office', 'public', 'B2 · 4 min'), (4, 90, 470, 'Hakoniwa Fire Station', 'public', 'A3 · 7 min'),
    (5, 1440, 450, 'Hakoniwa Library', 'public', 'F3 · 4 min'), (6, 565, 680, 'Hakoniwa Elementary School', 'public', 'B4 · 6 min'),
    (7, 305, 255, 'Hakoniwa Park', 'public', 'A2 · 5 min'), (8, 1720, 255, 'Hotaru Shrine', 'public', 'G2 · 6 min'),
    (9, 640, 345, 'Bus stops', 'transport', 'B3, E3'), (10, 1130, 420, 'Taxi stand', 'transport', 'D3'),
    (11, 1150, 560, 'Cycle parking', 'transport', 'D4 · 2 min'), (12, 930, 300, 'Hakoniwa Lockers', 'transport', 'C3'),
    (13, 1220, 200, 'Hoshi Dental Clinic', 'sante', 'E2 · 2 min'), (14, 1100, 200, 'Drug Sakura', 'sante', 'D2 · 2 min'),
    (15, 300, 660, 'Hakoniwa Clinic', 'sante', 'A4 · 7 min'),
    (16, 1268, 300, 'Kissa Akane', 'boutiques', 'E3 · 1 min'), (17, 1150, 300, 'Kawase Cycle', 'boutiques', 'D3 · 1 min'),
    (18, 1440, 250, 'Sora Arcade', 'boutiques', 'D2–F2'), (19, 780, 550, 'Izakaya Torimaru', 'boutiques', 'C3 · 2 min'),
    (20, 1440, 195, 'Curry Hinata', 'boutiques', 'F2 · 3 min'), (21, 1500, 305, 'Coin Laundry', 'boutiques', 'F3 · 3 min'),
    (22, 565, 440, 'Hibi Mart', 'boutiques', 'B3 · 3 min'), (23, 1045, 300, 'Hakoniwa Realty', 'boutiques', 'D3 · 1 min'),
]
GROUPES = [('public', 'Public facilities', MARINE), ('transport', 'Transport', HOTARU), ('sante', 'Medical', '#1F8A8A'),
           ('boutiques', 'Shops & food', '#C8632A')]
TEINTE = {g: c for g, _, c in GROUPES}
SORTIES = [(1, 772, 318), (2, 905, 442), (3, 1062, 318), (4, 1215, 318), (5, 1085, 442), (6, 772, 442)]

def lots(x0, x1, y0, y1, rnd, out):
    """Un îlot découpé en parcelles, comme les bâtiments d'un vrai plan."""
    w, h = x1 - x0, y1 - y0
    if w > 110 and (w >= h or h < 90):
        k = x0 + w * rnd.uniform(0.35, 0.65); lots(x0, k, y0, y1, rnd, out); lots(k, x1, y0, y1, rnd, out)
    elif h > 90:
        k = y0 + h * rnd.uniform(0.35, 0.65); lots(x0, x1, y0, k, rnd, out); lots(x0, x1, k, y1, rnd, out)
    else:
        out.append((x0 + 3, x1 - 3, y0 + 3, y1 - 3))

def icone(nom, x, y, c='#333', s=1.0):
    """Les petits pictogrammes de la carte (dessinés ici, à la façon des plans de gare)."""
    g = f'<g transform="translate({x} {y}) scale({s})">'
    if nom == 'bus':
        g += (f'<rect x="-15" y="-13" width="30" height="24" rx="5" fill="{c}"/><rect x="-11" y="-9" width="22" height="9" rx="2" fill="#fff"/>'
              f'<circle cx="-8" cy="13" r="3.5" fill="{c}"/><circle cx="8" cy="13" r="3.5" fill="{c}"/>')
    elif nom == 'taxi':
        g += (f'<rect x="-15" y="-6" width="30" height="15" rx="4" fill="{c}"/><path d="M -10 -6 L -6 -14 L 6 -14 L 10 -6 Z" fill="{c}"/>'
              f'<rect x="-5" y="-19" width="10" height="5" fill="{JAUNE}"/><circle cx="-8" cy="11" r="3.5" fill="{c}"/><circle cx="8" cy="11" r="3.5" fill="{c}"/>')
    elif nom == 'velo':
        g += (f'<g fill="none" stroke="{c}" stroke-width="3"><circle cx="-9" cy="5" r="7"/><circle cx="9" cy="5" r="7"/>'
              f'<path d="M -9 5 L -2 -8 L 7 -8 L 9 5 M -2 -8 L 1 5 L 7 -8 M -5 -12 L 1 -12"/></g>')
    elif nom == 'police':
        g += f'<circle r="14" fill="#fff" stroke="{c}" stroke-width="3"/><path d="M -7 -7 L 7 7 M 7 -7 L -7 7" stroke="{c}" stroke-width="3.5"/>'
    elif nom == 'poste':
        g += f'<rect x="-15" y="-10" width="30" height="21" rx="2" fill="#fff" stroke="{c}" stroke-width="3"/><path d="M -15 -9 L 0 3 L 15 -9" fill="none" stroke="{c}" stroke-width="3"/>'
    elif nom == 'croix':
        g += f'<circle r="14" fill="#fff" stroke="{c}" stroke-width="3"/><path d="M 0 -8 V 8 M -8 0 H 8" stroke="{c}" stroke-width="4.5"/>'
    elif nom == 'torii':
        g += (f'<g fill="{c}"><rect x="-17" y="-14" width="34" height="5" rx="2"/><rect x="-13" y="-6" width="26" height="3.5"/>'
              f'<rect x="-10" y="-11" width="4" height="25"/><rect x="6" y="-11" width="4" height="25"/></g>')
    elif nom == 'livre':
        g += f'<path d="M 0 -8 Q -8 -13 -16 -10 V 10 Q -8 7 0 12 Q 8 7 16 10 V -10 Q 8 -13 0 -8 Z M 0 -8 V 12" fill="#fff" stroke="{c}" stroke-width="3"/>'
    elif nom == 'ecole':
        g += f'<path d="M -16 12 V -2 L 0 -13 L 16 -2 V 12 Z" fill="#fff" stroke="{c}" stroke-width="3"/><rect x="-4" y="2" width="8" height="10" fill="{c}"/>'
    elif nom == 'feu':
        g += f'<path d="M 0 -15 Q 12 -2 9 6 Q 6 14 0 14 Q -6 14 -9 6 Q -11 -2 0 -15 Z" fill="{ROUGE}"/><path d="M 0 -2 Q 5 4 3 8 Q 0 11 -3 8 Q -4 5 0 -2 Z" fill="#fff"/>'
    elif nom == 'arbre':
        g += f'<circle r="9" fill="#9DC584"/><circle cx="-3" cy="-3" r="4" fill="#B5D69F"/>'
    elif nom == 'casier':
        g += f'<rect x="-13" y="-13" width="26" height="26" rx="2" fill="#fff" stroke="{c}" stroke-width="3"/><path d="M 0 -13 V 13 M -13 0 H 13" stroke="{c}" stroke-width="2.5"/>'
    elif nom == 'ascenseur':
        g += (f'<rect x="-13" y="-15" width="26" height="30" rx="3" fill="{c}"/><path d="M -6 -3 L -2 -9 L 2 -3 Z M -6 3 L -2 9 L 2 3 Z" fill="#fff"/>'
              f'<rect x="4" y="-9" width="4" height="18" fill="#fff"/>')
    elif nom == 'toilettes':
        g += (f'<rect x="-16" y="-15" width="32" height="30" rx="3" fill="{c}"/><circle cx="-7" cy="-8" r="3" fill="#fff"/><circle cx="7" cy="-8" r="3" fill="#fff"/>'
              f'<rect x="-10" y="-4" width="6" height="14" fill="#fff"/><path d="M 7 -4 L 12 8 L 2 8 Z" fill="#fff"/><rect x="-0.8" y="-12" width="1.6" height="24" fill="#fff"/>')
    return g + '</g>'

def carte(rnd, peinte=False, recadree=False):
    """La carte du quartier (dans son repère MW × MH) ; recadree : sans le nord, l'échelle et le nom de la rivière (le plan compact
    les redessine dans son cadre)."""
    o = f'<rect width="{MW}" height="{MH}" fill="#FAF8F3"/>'
    for x0, x1, y0, y1, ty in ILOTS:
        o += f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{COULEURS[ty]}"/>'
        if ty == '':
            L = []; lots(x0 + 18, x1 - 18, y0 + 18, y1 - 18, rnd, L)
            o += ''.join(f'<rect x="{a:.1f}" y="{c:.1f}" width="{b - a:.1f}" height="{d - c:.1f}" fill="#E0D8C6" stroke="#CFC6B2" stroke-width="1.2"/>'
                         for a, b, c, d in L if b - a > 8 and d - c > 8)
        elif ty == 'parc':
            for k in range(26): o += icone('arbre', rnd.uniform(x0 + 30, x1 - 30), rnd.uniform(y0 + 30, y1 - 30))
        elif ty == 'sanctuaire':
            for k in range(14): o += icone('arbre', rnd.uniform(x0 + 30, x1 - 30), rnd.uniform(y0 + 30, y1 - 30))
    o += f'<path d="{RIVIERE}" fill="none" stroke="#BFDDF0" stroke-width="64"/><path d="{RIVIERE}" fill="none" stroke="#A9CFE8" stroke-width="2" stroke-dasharray="1 0"/>'
    pts = lambda P: ' '.join(f'{x},{y}' for x, y in P)
    o += ''.join(f'<polyline points="{pts(P)}" fill="none" stroke="#C9C2B4" stroke-width="{w + 5}" stroke-linecap="square"/>' for P, w, _ in RUES)
    o += ''.join(f'<polyline points="{pts(P)}" fill="none" stroke="#FFFFFF" stroke-width="{w}" stroke-linecap="square"/>' for P, w, _ in RUES)
    for x in (1300, 1580):                                        # les ponts
        o += f'<rect x="{x - 19}" y="560" width="38" height="190" fill="none" stroke="#8F8A80" stroke-width="2.5" clip-path="url(#riv)"/>'
    o += (f'<polyline points="1000,{180} 1580,{180}" fill="none" stroke="#F3DE8E" stroke-width="40"/>'      # la galerie couverte
          f'<polyline points="1000,{180} 1580,{180}" fill="none" stroke="#C9A93E" stroke-width="2" stroke-dasharray="6 6" transform="translate(0 -20)"/>'
          f'<polyline points="1000,{180} 1580,{180}" fill="none" stroke="#C9A93E" stroke-width="2" stroke-dasharray="6 6" transform="translate(0 20)"/>')
    # les lignes de métro (souterraines), la station et ses sorties
    o += f'<polyline points="0,396 {MW},396" fill="none" stroke="{HOTARU}" stroke-width="9" stroke-dasharray="34 14" opacity="0.85"/>'
    o += f'<polyline points="1012,0 1012,{MH}" fill="none" stroke="{KAIGAN}" stroke-width="9" stroke-dasharray="34 14" opacity="0.85"/>'
    o += f'<rect x="760" y="335" width="480" height="90" rx="8" fill="#D6EBE2" fill-opacity="0.85" stroke="{HOTARU}" stroke-width="4" stroke-dasharray="14 7"/>'
    o += t(1000, 368, 'Hakoniwa Station', 30, '#16543F', D, 700, 'middle') + t(1000, 400, 'concourse B1F · gates', 17, '#16543F', HN, 500, 'middle')
    o += pastille(806, 380, 'H', '07', HOTARU, 21) + pastille(1194, 380, 'K', '12', KAIGAN, 21)
    for n, x, y in SORTIES:
        c = ROUGE if n == 4 else '#1A1A1A'
        o += f'<rect x="{x - 17}" y="{y - 17}" width="34" height="34" rx="4" fill="{JAUNE}" stroke="{c}" stroke-width="{4 if n == 4 else 2}"/>' + t(x, y + 9, str(n), 25, '#1A1A1A', D, 700, 'middle')
    o += icone('ascenseur', 905, 478, '#1A1A1A', 0.8) + icone('ascenseur', 1085, 478, '#1A1A1A', 0.8)
    # les noms des rues, de la rivière, des lignes
    o += t(250, 378, 'HAKONIWA-DORI', 21, '#8A8578', D, 700, 'middle', 'letter-spacing="6"') + t(1450, 378, 'HAKONIWA-DORI', 21, '#8A8578', D, 700, 'middle', 'letter-spacing="6"')
    o += t(999, 650, 'KAIGAN-DORI', 19, '#8A8578', D, 700, 'middle', 'letter-spacing="5" transform="rotate(-90 999 650)"') + t(999, 110, 'KAIGAN-DORI', 19, '#8A8578', D, 700, 'middle', 'letter-spacing="5" transform="rotate(-90 999 110)"')
    o += t(215, 485, 'SHIOMACHI-DORI', 17, '#8A8578', D, 700, 'middle', 'letter-spacing="4" transform="rotate(-21 215 485)"')
    o += t(1290, 188, 'SORA ARCADE', 20, '#8C6A12', D, 700, 'middle', 'letter-spacing="6"')
    if recadree: o += t(1385, 676, 'Hotaru River', 24, '#4E86AE', AV, 500, 'middle', 'font-style="italic" transform="rotate(-11 1385 676)"')
    else: o += t(1660, 640, 'Hotaru River', 24, '#4E86AE', AV, 500, 'middle', 'font-style="italic" transform="rotate(-5 1660 640)"')
    o += t(160, 412, 'Hotaru Line (underground)', 16, HOTARU, HN, 600) + t(1020, 740, 'Kaigan Line (underground)', 16, KAIGAN, HN, 600)
    # les lieux : le pictogramme ou le numéro, le nom
    pictos = {2: 'police', 3: 'poste', 4: 'feu', 5: 'livre', 6: 'ecole', 8: 'torii', 9: 'bus', 10: 'taxi', 11: 'velo', 12: 'casier', 15: 'croix', 13: 'croix'}
    noms = {1: ('Ward Branch', 'Office'), 5: ('Hakoniwa', 'Library'), 6: ('Hakoniwa Elementary', 'School'), 7: ('Hakoniwa', 'Park'), 8: ('Hotaru', 'Shrine'), 4: ('Fire', 'Station')}
    for n, x, y, nom, g, _ in LIEUX:
        if n in pictos: o += icone(pictos[n], x - 34, y, TEINTE[g], 1.0)
        o += f'<circle cx="{x}" cy="{y}" r="15" fill="{TEINTE[g]}"/>' + t(x, y + 6.5, str(n), 17, '#fff', D, 700, 'middle')
        if n in noms:
            a, b = noms[n]; o += t(x, y + 40, a, 18, '#4A4A4A', HN, 600, 'middle') + t(x, y + 61, b, 18, '#4A4A4A', HN, 600, 'middle')
    o += icone('bus', 1380, 418, HOTARU)
    # vous êtes ici : la sortie 4, le cône de la vue
    yx, yy = 1215, 288
    o += f'<path d="M {yx} {yy} L {yx - 46} {yy - 120} A 124 124 0 0 1 {yx + 46} {yy - 120} Z" fill="{ROUGE}" fill-opacity="0.18"/>'
    o += f'<circle cx="{yx}" cy="{yy}" r="22" fill="{ROUGE}" fill-opacity="0.25"/><circle cx="{yx}" cy="{yy}" r="12" fill="{ROUGE}" stroke="#fff" stroke-width="3"/>'
    o += f'<rect x="{yx + 22}" y="{yy - 74}" width="150" height="40" rx="6" fill="{ROUGE}"/>' + t(yx + 97, yy - 46, 'You are here', 21, '#fff', HN, 700, 'middle')
    # le quadrillage de repérage (A–G, 1–4)
    for k in range(7):
        x = k * MW / 7; o += t(x + MW / 14, 22, 'ABCDEFG'[k], 18, '#9A9488', D, 700, 'middle')
        if k: o += f'<line x1="{x:.0f}" y1="0" x2="{x:.0f}" y2="{MH}" stroke="#9A9488" stroke-width="1" stroke-dasharray="4 10" opacity="0.6"/>'
    for k in range(4):
        y = k * MH / 4; o += t(14, y + MH / 8 + 6, str(k + 1), 18, '#9A9488', D, 700, 'middle')
        if k: o += f'<line x1="0" y1="{y:.0f}" x2="{MW}" y2="{y:.0f}" stroke="#9A9488" stroke-width="1" stroke-dasharray="4 10" opacity="0.6"/>'
    # le nord, l'échelle
    if not recadree: o += (f'<g transform="translate(1790 75) rotate(-35)"><circle r="34" fill="#fff" stroke="#555" stroke-width="2.5"/><path d="M 0 -26 L 10 8 L 0 2 L -10 8 Z" fill="#333"/></g>'
          + t(1790, 31, 'N', 20, '#333', D, 700, 'middle', 'transform="rotate(-35 1790 75)"'))
    if not recadree: o += (f'<g transform="translate(1590 735)"><rect width="78" height="9" fill="#333"/><rect x="78" width="78" height="9" fill="#fff" stroke="#333" stroke-width="2"/>'
          + t(0, -8, '0', 15, '#333', HN, 600, 'middle') + t(78, -8, '50', 15, '#333', HN, 600, 'middle') + t(156, -8, '100 m', 15, '#333', HN, 600, 'middle') + '</g>')
    return (f'<defs><clipPath id="riv"><path d="{RIVIERE}" fill="none" stroke="#000" stroke-width="64"/></clipPath>'
            f'<clipPath id="cadre"><rect width="{MW}" height="{MH}"/></clipPath></defs><g clip-path="url(#cadre)">{o}</g>')

def index_lieux(w=700, garde=None, h=760):
    """L'index des lieux ; garde : les numéros à garder (ceux que la carte montre)."""
    o = f'<rect width="{w}" height="{h}" fill="#FFFFFF"/>' + t(24, 40, 'Index', 32, MARINE, D, 700)
    o += t(w - 24, 40, 'grid · walking time from Exit 4', 15, '#777', HN, 500, 'end')
    y = 78
    for g, titre, c in GROUPES:
        o += f'<rect x="16" y="{y - 21}" width="{w - 32}" height="29" fill="{c}"/>' + t(30, y, titre, 19, '#fff', D, 700)
        y += 30
        for n, _, _, nom, gg, det in LIEUX:
            if gg != g or (garde is not None and n not in garde): continue
            o += f'<circle cx="38" cy="{y - 6}" r="11" fill="{c}"/>' + t(38, y - 0.5, str(n), 13, '#fff', D, 700, 'middle')
            o += t(60, y, nom, 17, '#1F1F1F', HN, 500) + t(w - 24, y, det, 15, '#666', HN, 500, 'end')
            y += 21.5
        y += 13
    return o

def entete(w=W):
    o = f'<rect width="{w}" height="120" fill="{MARINE}"/>'
    o += pastille(70, 60, 'H', '07', HOTARU, 40) + pastille(166, 60, 'K', '12', KAIGAN, 40)
    o += t(232, 78, 'Hakoniwa Station', 60, '#fff', D, 700) + t(750, 78, 'Area Map', 46, '#BFD0E8', AV, 500)
    o += t(1010, 58, 'Hotaru Line · Kaigan Line', 24, '#BFD0E8', HN, 500) + t(1010, 90, 'Hakoniwa 1-chome · 2-chome', 22, '#8FA3C4', HN, 500)
    o += f'<rect x="{w - 420}" y="22" width="190" height="76" rx="8" fill="{JAUNE}"/>' + t(w - 325, 77, 'Exit 4', 44, '#1A1A1A', D, 700, 'middle')
    o += t(w - 200, 56, 'You are at', 22, '#BFD0E8', HN, 500) + t(w - 200, 88, 'Exit 4', 30, '#fff', D, 700)
    return o

def pied(y0):
    o = f'<rect y="{y0}" width="{W}" height="{H - y0}" fill="#EEF1F5"/>'
    o += icone('toilettes', 40, y0 + 27, MARINE, 0.85) + icone('ascenseur', 84, y0 + 27, MARINE, 0.85) + icone('casier', 124, y0 + 27, MARINE, 0.85)
    o += t(150, y0 + 34, 'Toilets inside the gates · Elevators at Exits 2 and 5 · Coin lockers by Exit 3', 19, '#33415C', HN, 500)
    o += t(960, y0 + 34, 'The top of this map is the direction you are facing.', 19, '#33415C', HN, 600)
    o += t(W - 24, y0 + 34, 'Hakoniwa Ward · City Transport Bureau · revised 10/2025 · H07-4-02', 16, '#6B7690', HN, 500, 'end')
    return o

def plan_moderne(graine=7):
    rnd = random.Random(graine)
    k, e = 0.926, 106 / 120                                       # la carte et l'index à 92,6 %, le bandeau à 88 %
    o = f'<rect width="{W}" height="{H}" fill="#FFFFFF"/><g transform="scale({e:.4f})">{entete(W / e)}</g>'
    o += f'<g transform="translate(20 118) scale({k})">{carte(rnd)}<rect width="{MW}" height="{MH}" fill="none" stroke="#B9B2A4" stroke-width="2"/></g>'
    xi = 20 + MW * k + 14
    o += f'<g transform="translate({xi:.1f} 118) scale({k})">{index_lieux((W - 16 - xi) / k)}</g>'
    o += pied(832)
    return o

# ── le plan compact (le prototype du 09/12) : la carte recadrée autour de la station, l'index de ses seuls lieux
WC, HC = 1250, 925                                            # l'image visible du plan compact, dans son cadre (mm)
CX0, CX1 = 736, 1620                                          # le recadrage de la carte (en x, toute sa hauteur)

def entete_compacte(w):
    o = f'<rect width="{w}" height="120" fill="{MARINE}"/>'
    o += pastille(70, 60, 'H', '07', HOTARU, 40) + pastille(166, 60, 'K', '12', KAIGAN, 40)
    o += t(232, 78, 'Hakoniwa Station', 60, '#fff', D, 700) + t(770, 78, 'Area Map', 46, '#BFD0E8', AV, 500)
    o += f'<rect x="{w - 230}" y="22" width="190" height="76" rx="8" fill="{JAUNE}"/>' + t(w - 135, 77, 'Exit 4', 44, '#1A1A1A', D, 700, 'middle')
    return o

def plan_compact(graine=7):
    rnd = random.Random(graine)
    k, e, s = 0.95, 106 / 120, 0.78                               # la carte, le bandeau, l'index
    mw, mh = (CX1 - CX0) * k, MH * k
    o = f'<rect width="{WC}" height="{HC}" fill="#FFFFFF"/><g transform="scale({e:.4f})">{entete_compacte(WC / e)}</g>'
    o += (f'<svg x="20" y="118" width="{mw:.1f}" height="{mh:.1f}" viewBox="{CX0} 0 {CX1 - CX0} {MH}">{carte(rnd, recadree=True)}'
          # le nord et l'échelle, que le recadrage a laissés dehors
          f'<g transform="translate({CX1 - 70} 70) rotate(-35)"><circle r="30" fill="#fff" stroke="#555" stroke-width="2.5"/><path d="M 0 -23 L 9 7 L 0 2 L -9 7 Z" fill="#333"/></g>'
          + t(CX1 - 70, 30, 'N', 18, '#333', D, 700, 'middle', f'transform="rotate(-35 {CX1 - 70} 70)"')
          + f'<g transform="translate({CX1 - 190} 735)"><rect width="78" height="9" fill="#333"/><rect x="78" width="78" height="9" fill="#fff" stroke="#333" stroke-width="2"/>'
          + t(0, -8, '0', 15, '#333', HN, 600, 'middle') + t(78, -8, '50', 15, '#333', HN, 600, 'middle') + t(156, -8, '100 m', 15, '#333', HN, 600, 'middle') + '</g>'
          f'<rect x="{CX0}" width="{CX1 - CX0}" height="{MH}" fill="none" stroke="#B9B2A4" stroke-width="3"/></svg>')
    garde = {n for n, x, y, *_ in LIEUX if CX0 + 20 < x < CX1 - 20}
    xi = 20 + mw + 14
    wi = (WC - 16 - xi) / s
    o += f'<g transform="translate({xi:.1f} 118) scale({s})">{index_lieux(wi, garde, mh / s)}'
    y = 78 + sum(43 + 21.5 * sum(1 for n, *_, g2, _ in LIEUX if g2 == g and n in garde) for g, _, _ in GROUPES) + 14
    o += f'<rect x="16" y="{y - 21}" width="{wi - 32}" height="29" fill="#1A1A1A"/>' + t(30, y, 'Station exits', 19, '#fff', D, 700)
    y += 34
    for n, lieux in ((1, 'Ward Branch Office · Hakoniwa Park'), (2, 'Police box · Elevator'), (3, 'Hakoniwa Realty · Coin lockers'),
                     (4, 'Sora Arcade · Kissa Akane'), (5, 'Taxi · Bus · Elevator'), (6, 'Izakaya Torimaru · School')):
        o += (f'<rect x="26" y="{y - 19}" width="26" height="26" rx="3" fill="{JAUNE}" stroke="{ROUGE if n == 4 else "#1A1A1A"}" stroke-width="{3 if n == 4 else 1.5}"/>'
              + t(39, y + 0.5, str(n), 18, '#1A1A1A', D, 700, 'middle') + t(64, y, lieux, 17, '#1F1F1F', HN, 500))
        y += 27
    o += '</g>'
    y0 = 118 + mh + 8
    o += f'<rect y="{y0:.1f}" width="{WC}" height="{HC - y0:.1f}" fill="#EEF1F5"/>'
    o += t(20, y0 + 32, 'The top of this map is the direction you are facing.', 19, '#33415C', HN, 600)
    o += t(WC - 20, y0 + 32, 'Hakoniwa Ward · City Transport Bureau · H07-4-02', 15, '#6B7690', HN, 500, 'end')
    return o

def socle_compact(w=1250, h=910):
    """La face basse du totem compact (le prototype C du 09/12) : le nom de la station, la sortie, les services."""
    o = f'<rect width="{w}" height="{h}" fill="#2B2F35"/><rect width="{w}" height="12" fill="{HOTARU}"/>'
    o += pastille(80, 112, 'H', '07', HOTARU, 44) + pastille(186, 112, 'K', '12', KAIGAN, 44)
    o += t(256, 136, 'Hakoniwa Station', 66, '#F4F4F2', D, 700)
    o += t(256, 186, 'Hotaru Line · Kaigan Line', 30, '#A9B2BE', HN, 500)
    o += f'<rect x="{w - 290}" y="62" width="230" height="100" rx="10" fill="{JAUNE}"/>' + t(w - 175, 134, 'Exit 4', 60, '#1A1A1A', D, 700, 'middle')
    o += f'<rect x="60" y="248" width="{w - 120}" height="2" fill="#4A5059"/>'
    for k, (ic, lab) in enumerate((('ascenseur', 'Elevator · Exits 2, 5'), ('toilettes', 'Toilets · inside the gates'),
                                    ('casier', 'Coin lockers · Exit 3'), ('bus', 'Bus · Hakoniwa-dori'), ('taxi', 'Taxi · Exit 5'),
                                    ('velo', 'Cycle parking · Exit 4'))):
        x, y = 110 + (k % 2) * 560, 340 + (k // 2) * 140
        o += icone(ic, x, y, '#E9ECEF', 2.0) + t(x + 58, y + 11, lab, 30, '#C9CED5', HN, 500)
    o += f'<rect x="60" y="{h - 110}" width="{w - 120}" height="2" fill="#4A5059"/>'
    o += t(60, h - 58, 'Hakoniwa Ward · City Transport Bureau', 26, '#7E8792', HN, 500)
    return o

def socle(w=2370, h=1050):
    """La face du socle du totem (B) : le nom de la station, la sortie, sous le plan."""
    o = f'<rect width="{w}" height="{h}" fill="#2B2F35"/>'
    o += f'<rect y="0" width="{w}" height="14" fill="{HOTARU}"/>'
    o += pastille(90, 120, 'H', '07', HOTARU, 52) + pastille(214, 120, 'K', '12', KAIGAN, 52)
    o += t(300, 148, 'Hakoniwa Station', 84, '#F4F4F2', D, 700) + t(1060, 148, 'Area Map', 58, '#A9B2BE', AV, 500)
    o += f'<rect x="{w - 370}" y="62" width="290" height="116" rx="10" fill="{JAUNE}"/>' + t(w - 225, 145, 'Exit 4', 70, '#1A1A1A', D, 700, 'middle')
    o += t(300, 220, 'Hotaru Line · Kaigan Line · Hakoniwa 1-chome', 34, '#A9B2BE', HN, 500)
    for k, (ic, lab) in enumerate((('ascenseur', 'Elevator · Exits 2, 5'), ('toilettes', 'Toilets · inside the gates'), ('casier', 'Coin lockers · Exit 3'),
                                    ('bus', 'Bus · Hakoniwa-dori'), ('taxi', 'Taxi · Exit 5'))):
        x = 100 + k * 455
        o += icone(ic, x, 440, '#E9ECEF', 2.2) + t(x + 60, 452, lab, 30, '#C9CED5', HN, 500)
    o += f'<rect x="60" y="{h - 120}" width="{w - 120}" height="2" fill="#4A5059"/>'
    o += t(60, h - 70, 'Hakoniwa Ward · City Transport Bureau', 28, '#7E8792', HN, 500)
    return o

# ── C : le vieux plan peint de l'association du quartier
def plan_peint(graine=11):
    rnd = random.Random(graine)
    CREME, ROUGE_P, VERT_P, ROSE, JAUNE_P, BLEU_P, BRUN = '#F1E9D2', '#B8382E', '#9CC08A', '#EBC4BF', '#EDD98F', '#9CC6DE', '#6E5A44'
    R = "Arial Rounded MT Bold"
    kx, ky, ox, oy = 1.19, 0.74, 36, 132                          # la carte peinte, un peu tassée en hauteur
    P = lambda x, y: (ox + kx * x, oy + ky * y)
    o = f'<rect width="{W}" height="{H}" fill="{CREME}"/>'
    o += f'<rect width="{W}" height="116" fill="{ROUGE_P}"/>' + t(W / 2, 82, 'Hakoniwa 2-chome · Neighbourhood Map', 62, '#FBF3E3', R, 700, 'middle', 'letter-spacing="3"')
    NOMS = [(305, 210, 'Park'), (1720, 210, 'Shrine'), (1440, 470, 'Library'), (565, 660, 'School'), (850, 215, 'Ward Office'),
            (565, 175, 'Post Office'), (90, 455, 'Fire Station')]
    BOUT = [(17, 'Kawase Cycle', -1), (16, 'Kissa Akane', -1), (20, 'Curry Hinata', -1), (21, 'Coin Laundry', 1), (19, 'Izakaya Torimaru', 1),
            (22, 'Hibi Mart', 1), (15, 'Hakoniwa Clinic', 1)]                     # (lieu, nom, au-dessus −1 / au-dessous 1)
    pos = {n: (x, y) for n, x, y, *_ in LIEUX}
    evite = [P(x, y) for x, y, _ in NOMS] + [P(*pos[n]) for n, _, _ in BOUT] + [P(1215, 300), P(1215, 230), P(1290, 250), P(1450, 250)]
    libre = lambda a, b: all((a - u) ** 2 + (b - v) ** 2 > 115 ** 2 for u, v in evite)
    g = ''
    for x0, x1, y0, y1, ty in ILOTS:
        c = {'parc': VERT_P, 'sanctuaire': VERT_P, 'public': '#D7CDE6', 'ecole': JAUNE_P}.get(ty, rnd.choice((ROSE, '#E9DFC4', '#E3D3B4', '#F0D9A8')))
        (a0, b0), (a1, b1) = P(x0 + 14, y0 + 14), P(x1 - 14, y1 - 14)
        g += f'<rect x="{a0:.0f}" y="{b0:.0f}" width="{a1 - a0:.0f}" height="{b1 - b0:.0f}" rx="12" fill="{c}"/>'
        if ty == '':
            for k in range(max(1, int((a1 - a0) * (b1 - b0) / 26000))):
                hx, hy = rnd.uniform(a0 + 30, a1 - 30), rnd.uniform(b0 + 26, b1 - 20)
                if not libre(hx, hy): continue
                g += (f'<path d="M {hx - 15} {hy + 13} V {hy - 2} L {hx} {hy - 15} L {hx + 15} {hy - 2} V {hy + 13} Z" fill="#FBF3E3" stroke="#8A6E4E" stroke-width="2.5"/>'
                      f'<path d="M {hx - 20} {hy} L {hx} {hy - 20} L {hx + 20} {hy}" fill="none" stroke="{ROUGE_P}" stroke-width="5" stroke-linecap="round"/>')
        elif ty in ('parc', 'sanctuaire'):
            for k in range(10): g += f'<circle cx="{rnd.uniform(a0 + 30, a1 - 30):.0f}" cy="{rnd.uniform(b0 + 26, b1 - 26):.0f}" r="13" fill="#6FA35A"/>'
    riv = f'<path d="{RIVIERE}" fill="none" stroke="{BLEU_P}" stroke-width="56" transform="translate({ox} {oy}) scale({kx} {ky})"/>'
    g += riv
    (a0, b0), (a1, b1) = P(760, 335), P(1240, 425)
    g += f'<rect x="{a0:.0f}" y="{b0:.0f}" width="{a1 - a0:.0f}" height="{b1 - b0:.0f}" rx="22" fill="{HOTARU}"/>' + t((a0 + a1) / 2, b1 - 22, 'STATION', 40, '#FBF3E3', R, 700, 'middle', 'letter-spacing="8"')
    # les noms peints dans les îlots, les rues
    for x, y, nom in NOMS:
        a, b = P(x, y); g += t(a, b, nom, 30, BRUN, R, 700, 'middle')
    a, b = P(250, 392); g += t(a, b + 4, 'Hakoniwa-dori', 30, '#8A7B66', R, 700, 'middle', 'letter-spacing="4"')
    a, b = P(1520, 392); g += t(a, b + 4, 'Hakoniwa-dori', 30, '#8A7B66', R, 700, 'middle', 'letter-spacing="4"')
    a, b = P(1450, 250); g += t(a, b + 10, 'Sora Arcade', 30, '#8A7B66', R, 700, 'middle', 'letter-spacing="4"')
    a, b = P(1640, 660); g += t(a, b, 'Hotaru River', 28, '#4E86AE', R, 700, 'middle', 'transform="rotate(-4 %.0f %.0f)"' % (a, b))
    for n, nom, cote in BOUT:                                      # les commerçants : un point rouge, le nom au-dessus ou dessous
        a, b = P(*pos[n]); g += f'<circle cx="{a:.0f}" cy="{b:.0f}" r="11" fill="{ROUGE_P}"/>'
        ancre, dx = {17: ('end', 14), 16: ('start', -14)}.get(n, ('middle', 0))        # les deux voisins de la sortie, écartés
        g += t(a + dx, b + (34 if cote > 0 else -20), nom, 21, BRUN, R, 700, ancre)
    a, b = P(1215, 300)
    g += f'<path d="M {a:.0f} {b - 22:.0f} V {b - 62:.0f}" stroke="#B8382E" stroke-width="5"/><rect x="{a - 105:.0f}" y="{b - 110:.0f}" width="210" height="50" rx="10" fill="#B8382E"/>'
    g += t(a, b - 75, 'You are here', 29, '#FBF3E3', R, 700, 'middle')
    g += f'<circle cx="{a:.0f}" cy="{b:.0f}" r="21" fill="#E8352B" stroke="#FBF3E3" stroke-width="5"/>'
    g += (f'<g transform="translate({W - 90} 230)"><circle r="48" fill="#FBF3E3" stroke="{BRUN}" stroke-width="5"/>'
          f'<path d="M 0 -36 L 14 10 L 0 2 L -14 10 Z" fill="{ROUGE_P}"/></g>' + t(W - 90, 310, 'N', 32, BRUN, R, 700, 'middle'))
    o += f'<defs><clipPath id="cc"><rect x="20" y="126" width="{W - 40}" height="580"/></clipPath></defs><g clip-path="url(#cc)">{g}</g>'
    # les plaques des commerçants, en bas
    plaques = [('Kawase Cycle', '03-1192-4721', '#1E4D3A', '#ECE6D6'), ('Kissa Akane', 'coffee · since 1968', '#8E1F24', '#F6E9D2'),
               ('Hoshi Dental', 'Mon–Sat 9–18', '#2C6FB7', '#FFFFFF'), ('Hakoniwa Realty', '03-1192-0805', '#3B3B3B', '#F2C230'),
               ('Drug Sakura', 'open till 21:00', '#1F8A4C', '#F7F7F4'), ('Torimaru', 'yakitori · sake', '#B3261C', '#F6EFE3'),
               ('Coin Laundry', 'open 24h', '#1D5FA8', '#FFFFFF'), ('Ishii Tabako', 'cigarettes · stamps', '#C8241C', '#FFFFFF')]
    pw = (W - 80 - 7 * 14) / 8
    for k, (nom, sous, fond, enc) in enumerate(plaques):
        x = 40 + k * (pw + 14)
        o += f'<rect x="{x:.0f}" y="742" width="{pw:.0f}" height="112" rx="6" fill="{fond}"/>'
        o += t(x + pw / 2, 792, nom, 33, enc, R, 700, 'middle') + t(x + pw / 2, 830, sous, 21, enc, HN, 500, 'middle')
    o += t(W - 44, 730, "Hakoniwa 2-chome Residents' Association · 1994", 22, BRUN, HN, 600, 'end')
    o += f'<rect width="{W}" height="{H}" fill="#F4EEDC" opacity="0.22"/>'                     # le soleil a pâli les couleurs
    defs = (tg.f_usure('pu', W, H, graine=31, fond=0.62, contraste=0.75, grain=0.6)
            + f'<filter id="pp" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="5" result="n"/>'
              f'<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>')
    return f'<defs>{defs}</defs><rect width="{W}" height="{H}" fill="#C9C3B5"/><g filter="url(#pu)"><g filter="url(#pp)">{o}</g></g>'

FACES = {
    'A': [('carte', W, H, plan_moderne()), ('carte_compacte', WC, HC, plan_compact()), ('socle_compact', 1250, 910, socle_compact())],
    'B': [('carte', W, H, plan_moderne()), ('socle', 2370, 1050, socle())],
    'C': [('carte', W, H, plan_peint())],
}

if __name__ == '__main__':
    for v, fs in FACES.items():
        if len(sys.argv) > 1 and v not in sys.argv[1:]: continue
        out = RACINE / 'ville/textures/plan_quartier' / v; out.mkdir(parents=True, exist_ok=True)
        corps = ''.join(face(n, w, h, c) for n, w, h, c in fs)
        page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;display:flex;gap:20px;width:max-content;align-items:flex-start}</style></head><body>'
                + corps + '</body></html>')
        (out / 'faces.html').write_text(page)
        subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '1.5'], check=True)
