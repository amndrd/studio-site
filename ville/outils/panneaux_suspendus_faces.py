# Les faces des enseignes suspendues de l'immeuble de gauche (scène 1, l'entrée du métro), 1 px = 1 mm (× l'échelle).
# Trois enseignes perpendiculaires à la façade, une par locataire des étages (tout est inventé) :
#   1  Karaoke Utage, au 2e (l'enseigne la plus proche de l'entrée du métro) ;
#   2  Bar Kurage, au sous-sol (B1F, la flèche vers le bas de la référence) ;
#   3  Mahjong Haku, au 3e (hors de l'image de la référence, à gauche).
#   A  comme la référence : des afficheurs à LED cyan, pas de 8 mm (262 × 32 points), une police de 5 × 7 points (doublée pour
#      les grandes lignes), les pare-soleil noirs au-dessus de chaque rangée. Dessinés point par point (PIL), 2 px par mm.
#   B  des caissons lumineux : l'acrylique imprimé, éclairé de l'intérieur (SVG, exporté par ville/outils/faces.mjs).
#   C  de vieilles enseignes de tôle peinte, sans lumière : la peinture lettrée à la main, passée, la rouille (SVG).
# Écrit ville/textures/panneaux_suspendus/<variante>/<face>.png.
# usage : python3 ville/outils/panneaux_suspendus_faces.py
# Retenu le 08/12 : A, les afficheurs à LED (les faces de B et C restent dans le kit).
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tags as tg

RACINE = Path(__file__).resolve().parents[2]
SORTIE = RACINE / 'ville/textures/panneaux_suspendus'

# ── A : les afficheurs à LED ──────────────────────────────────────────────────────────────────────────────────────────
POLICE = {                                                    # 5 × 7 points, ligne par ligne
    'A': '01110 10001 10001 11111 10001 10001 10001', 'B': '11110 10001 10001 11110 10001 10001 11110',
    'C': '01110 10001 10000 10000 10000 10001 01110', 'D': '11100 10010 10001 10001 10001 10010 11100',
    'E': '11111 10000 10000 11110 10000 10000 11111', 'F': '11111 10000 10000 11110 10000 10000 10000',
    'G': '01110 10001 10000 10111 10001 10001 01111', 'H': '10001 10001 10001 11111 10001 10001 10001',
    'I': '01110 00100 00100 00100 00100 00100 01110', 'J': '00111 00010 00010 00010 00010 10010 01100',
    'K': '10001 10010 10100 11000 10100 10010 10001', 'L': '10000 10000 10000 10000 10000 10000 11111',
    'M': '10001 11011 10101 10101 10001 10001 10001', 'N': '10001 10001 11001 10101 10011 10001 10001',
    'O': '01110 10001 10001 10001 10001 10001 01110', 'P': '11110 10001 10001 11110 10000 10000 10000',
    'Q': '01110 10001 10001 10001 10101 10010 01101', 'R': '11110 10001 10001 11110 10100 10010 10001',
    'S': '01111 10000 10000 01110 00001 00001 11110', 'T': '11111 00100 00100 00100 00100 00100 00100',
    'U': '10001 10001 10001 10001 10001 10001 01110', 'V': '10001 10001 10001 10001 10001 01010 00100',
    'W': '10001 10001 10001 10101 10101 10101 01010', 'X': '10001 10001 01010 00100 01010 10001 10001',
    'Y': '10001 10001 10001 01010 00100 00100 00100', 'Z': '11111 00001 00010 00100 01000 10000 11111',
    '0': '01110 10001 10011 10101 11001 10001 01110', '1': '00100 01100 00100 00100 00100 00100 01110',
    '2': '01110 10001 00001 00010 00100 01000 11111', '3': '11111 00010 00100 00010 00001 10001 01110',
    '4': '00010 00110 01010 10010 11111 00010 00010', '5': '11111 10000 11110 00001 00001 10001 01110',
    '6': '00110 01000 10000 11110 10001 10001 01110', '7': '11111 00001 00010 00100 01000 01000 01000',
    '8': '01110 10001 10001 01110 10001 10001 01110', '9': '01110 10001 10001 01111 00001 00010 01100',
    ' ': '00000 00000 00000 00000 00000 00000 00000', '.': '00000 00000 00000 00000 00000 01100 01100',
    ':': '00000 01100 01100 00000 01100 01100 00000', '-': '00000 00000 00000 11111 00000 00000 00000',
    '/': '00000 00001 00010 00100 01000 10000 00000', '¥': '10001 01010 11111 00100 11111 00100 00100',
    '▼': '00000 11111 11111 01110 01110 00100 00000', '↓': '00100 00100 00100 00100 10101 01110 00100',
    '·': '00000 00000 00000 01100 01100 00000 00000', '&': '01100 10010 10100 01000 10101 10010 01101',
    '!': '00100 00100 00100 00100 00100 00000 00100', '♪': '00110 00101 00100 00100 01100 11100 11000',
}
COLS, RANGS, PAS = 262, 32, 8                                  # les points, le pas (mm)
LW, LH = 2100, 260                                             # la fenêtre de l'afficheur (mm)
CYAN = (70, 236, 232)

def ecrit(grille, texte, c0, r0, k=1, esp=1):
    """Écrit le texte dans la grille à partir de la colonne c0 et de la rangée r0, à l'échelle k ; rend la colonne de fin."""
    c = c0
    for ch in texte:
        g = POLICE[ch].split()
        for j, ligne in enumerate(g):
            for i, b in enumerate(ligne):
                if b == '1':
                    for a in range(k):
                        for d in range(k):
                            cc, rr = c + i * k + a, r0 + j * k + d
                            if 0 <= cc < COLS and 0 <= rr < RANGS: grille[rr][cc] = 1
        c += 5 * k + esp * k
    return c

def afficheur(lignes, s=2, ss=2):
    """Les points allumés et éteints, les pare-soleil ; s px par mm, suréchantillonné ss fois."""
    grille = [[0] * COLS for _ in range(RANGS)]
    for texte, c0, r0, k in lignes: ecrit(grille, texte, c0, r0, k)
    q = s * ss; im = Image.new('RGB', (LW * q, LH * q), (6, 6, 7)); d = ImageDraw.Draw(im)
    ox, oy = (LW - COLS * PAS) / 2, (LH - RANGS * PAS) / 2
    for r in range(RANGS):
        y = (oy + r * PAS) * q
        d.rectangle((0, y, LW * q, y + 1.4 * q), fill=(17, 17, 19))                 # le pare-soleil au-dessus de la rangée
        for c in range(COLS):
            x, yc = (ox + (c + 0.5) * PAS) * q, (oy + (r + 0.5) * PAS) * q
            if grille[r][c]:
                R = 2.9 * q; d.ellipse((x - R, yc - R, x + R, yc + R), fill=CYAN)
                R = 1.4 * q; d.ellipse((x - R, yc - R, x + R, yc + R), fill=(200, 255, 252))
            else:
                R = 2.4 * q; d.ellipse((x - R, yc - R, x + R, yc + R), fill=(24, 26, 28))
    return im.resize((LW * s, LH * s), Image.LANCZOS)

LED = {                                                        # (texte, colonne, rangée, échelle)
    1: [('▼', 3, 8, 1), ('KARAOKE UTAGE', 12, 4, 2), ('2F  1H ¥600  OPEN TILL 5:00', 12, 21, 1)],
    2: [('BAR KURAGE', 3, 2, 2), ('B1F  19:00-3:00', 3, 18, 2), ('↓', 186, 2, 4)],
    3: [('▼', 3, 8, 1), ('MAHJONG HAKU', 12, 4, 2), ('3F  NON-SMOKING  OPEN 24H', 12, 21, 1)],
}

# ── B et C : le SVG ───────────────────────────────────────────────────────────────────────────────────────────────────
HN, FU, DI, BR, RO = 'Helvetica Neue', 'Futura', 'Didot', 'Brush Script MT', 'Arial Rounded MT Bold'

def t(x, y, s, taille, couleur, police=HN, poids=700, ancre='start', extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{police}" font-size="{taille}" font-weight="{poids}" fill="{couleur}" '
            f'text-anchor="{ancre}" {extra}>{s}</text>')

def deux(x, y, a, b, taille_a, taille_b, ca, cb, pa, pb, wa=700, wb=400, ecart=44, extra_a='', extra_b=''):
    """Deux mots à la suite sur la même ligne de base (le second suit le premier, quelle que soit sa largeur)."""
    return (f'<text x="{x}" y="{y}"><tspan font-family="{pa}" font-size="{taille_a}" font-weight="{wa}" fill="{ca}" {extra_a}>{a}</tspan>'
            f'<tspan dx="{ecart}" font-family="{pb}" font-size="{taille_b}" font-weight="{wb}" fill="{cb}" {extra_b}>{b}</tspan></text>')

def face(nom, w, h, corps):
    return (f'<div data-face="{nom}" style="position:relative;width:{w}px;height:{h}px;overflow:hidden;flex:none">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{corps}</svg></div>')

def note(x, y, s, c):
    """Une double croche (le karaoké)."""
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{c}"><ellipse cx="-30" cy="40" rx="22" ry="16" transform="rotate(-20 -30 40)"/>'
            f'<ellipse cx="40" cy="26" rx="22" ry="16" transform="rotate(-20 40 26)"/><rect x="-12" y="-70" width="9" height="110"/>'
            f'<rect x="58" y="-84" width="9" height="110"/><path d="M -12 -70 L 67 -84 L 67 -58 L -12 -44 Z"/></g>')

def meduse(x, y, s, c):
    """Une méduse (kurage) : la cloche, les tentacules."""
    tent = ''.join(f'<path d="M {a} 8 C {a + 14} 40 {a - 14} 70 {a + 6} 104" stroke="{c}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                   for a in (-38, -16, 6, 28))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M -62 10 C -62 -60 62 -60 62 10 C 40 2 20 14 0 6 C -20 14 -40 2 -62 10 Z" fill="{c}"/>'
            f'{tent}</g>')

def tuile(x, y, s, c, fond):
    """Une tuile de mahjong : le rond (pin)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-46" y="-62" width="92" height="124" rx="12" fill="{fond}" stroke="{c}" stroke-width="7"/>'
            f'<circle r="30" fill="none" stroke="{c}" stroke-width="9"/><circle r="12" fill="{c}"/></g>')

BW, BH = 2110, 270                                             # l'acrylique visible des caissons (mm)

def caisson(n):
    if n == 1:
        o = f'<rect width="{BW}" height="{BH}" fill="#C8152D"/><rect x="0" y="0" width="300" height="{BH}" fill="#F7D417"/>'
        o += note(150, 135, 1.25, '#C8152D')
        o += deux(350, 172, 'KARAOKE', 'Utage', 118, 140, '#FFFFFF', '#F7D417', FU, BR, extra_a='letter-spacing="6"')
        o += f'<rect x="1560" y="62" width="150" height="146" rx="14" fill="#FFFFFF"/>' + t(1635, 168, '2F', 96, '#C8152D', FU, 700, 'middle')
        o += t(1750, 112, '1H ¥600', 54, '#FFFFFF', HN, 700) + t(1750, 186, 'till 5:00', 54, '#FFFFFF', HN, 500)
    elif n == 2:
        o = f'<rect width="{BW}" height="{BH}" fill="#14233F"/>' + meduse(170, 128, 1.15, '#9FD3E8')
        o += t(330, 178, 'Bar', 120, '#E9EEF2', DI, 400, extra='font-style="italic"') + t(560, 178, 'Kurage', 140, '#E9EEF2', DI, 400)
        o += f'<line x1="1170" y1="60" x2="1170" y2="210" stroke="#9FD3E8" stroke-width="4"/>'
        o += t(1230, 128, 'B1F', 74, '#9FD3E8', FU, 500, extra='letter-spacing="6"') + t(1230, 202, '19:00 – 3:00', 56, '#E9EEF2', HN, 400)
        o += f'<path d="M 1820 60 V 180 M 1770 132 L 1820 186 L 1870 132" stroke="#9FD3E8" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    else:
        o = f'<rect width="{BW}" height="{BH}" fill="#F6F5EF"/><rect x="0" y="{BH - 34}" width="{BW}" height="34" fill="#127A4B"/>'
        o += tuile(150, 120, 1.2, '#127A4B', '#FFFFFF')
        o += deux(290, 172, 'MAHJONG', 'Haku', 120, 128, '#127A4B', '#1B1B1B', FU, FU, wb=500, ecart=36, extra_a='letter-spacing="4"')
        o += f'<rect x="1440" y="54" width="150" height="146" rx="14" fill="#127A4B"/>' + t(1515, 160, '3F', 96, '#FFFFFF', FU, 700, 'middle')
        o += t(1640, 112, 'non-smoking', 50, '#127A4B', HN, 700) + t(1640, 182, 'open 24h', 54, '#1B1B1B', HN, 500)
    return o

CW, CH = 2150, 310                                             # la face entière de la tôle (mm)

def peinte(n):
    """La tôle peinte : le fond crème, le filet, les lettres à la main ; passée par le soleil, piquée, des coulures de rouille."""
    fond, filet = '#ECE3CC', '#2B2A28'
    o = f'<rect width="{CW}" height="{CH}" fill="{fond}"/><rect x="22" y="22" width="{CW - 44}" height="{CH - 44}" fill="none" stroke="{filet}" stroke-width="7"/>'
    if n == 1:
        o += f'<rect x="40" y="40" width="330" height="{CH - 80}" fill="#B3261C"/>' + t(205, 196, 'snack', 92, '#ECE3CC', BR, 400, 'middle')
        o += t(420, 222, 'Utage', 210, '#B3261C', BR, 400) + t(1120, 214, 'KARAOKE', 96, '#2B2A28', FU, 700, extra='letter-spacing="8"')
        o += t(2060, 214, '2F', 118, '#B3261C', FU, 700, 'end')
    elif n == 2:
        o += f'<rect x="40" y="40" width="330" height="{CH - 80}" fill="#1F3557"/>' + meduse(205, 150, 0.95, '#ECE3CC')
        o += t(430, 216, 'Bar Kurage', 168, '#1F3557', DI, 400, extra='font-style="italic"')
        o += t(1330, 214, 'whisky · highball', 54, '#2B2A28', HN, 600) + t(2060, 214, 'B1', 118, '#B3261C', FU, 700, 'end')
    else:
        o += f'<rect x="40" y="40" width="330" height="{CH - 80}" fill="#1E5E3E"/>' + tuile(205, 155, 1.2, '#1E5E3E', '#ECE3CC')
        o += t(430, 214, 'Mahjong Haku', 158, '#1E5E3E', RO, 700) + t(2060, 214, '3F', 118, '#B3261C', FU, 700, 'end')
    rouille = ''.join(f'<path d="M {x} {y} C {x + 6} {y + 30} {x - 4} {y + 60} {x + 3} {y + l}" stroke="#6E3A1A" stroke-width="{w}" fill="none" opacity="0.4" filter="url(#r{n})"/>'
                      for x, y, l, w in ((46, 34, 130, 12), (CW - 50, 34, 170, 14), (CW // 2 + 40 * n, 30, 60, 8), (CW - 46, 250, 40, 10), (46, 262, 30, 9)))
    defs = (tg.f_usure(f'u{n}', CW, CH, graine=7 + n, fond=0.68, contraste=0.7, grain=0.55)
            + f'<filter id="d{n}" filterUnits="userSpaceOnUse" x="0" y="0" width="{CW}" height="{CH}"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="{n}" result="n"/>'
              f'<feDisplacementMap in="SourceGraphic" in2="n" scale="4" xChannelSelector="R" yChannelSelector="G"/></filter>'
            f'<filter id="r{n}" x="-50%" y="-20%" width="200%" height="140%"><feGaussianBlur stdDeviation="4"/></filter>')
    return (f'<defs>{defs}</defs><rect width="{CW}" height="{CH}" fill="#8E8576"/><g filter="url(#u{n})"><g filter="url(#d{n})">{o}</g></g>'
            f'{rouille}<rect width="{CW}" height="{CH}" fill="#F2EBDA" opacity="0.18"/>')

if __name__ == '__main__':
    out = SORTIE / 'A'; out.mkdir(parents=True, exist_ok=True)
    for n, lignes in LED.items():
        afficheur(lignes).save(out / f'led_{n}.png'); print('face', f'A/led_{n}')
    for v, w, h, fn, nom in (('B', BW, BH, caisson, 'caisson'), ('C', CW, CH, peinte, 'peinte')):
        out = SORTIE / v; out.mkdir(parents=True, exist_ok=True)
        corps = ''.join(face(f'{nom}_{n}', w, h, fn(n)) for n in (1, 2, 3))
        page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;display:flex;flex-direction:column;gap:20px;width:max-content}</style></head><body>'
                + corps + '</body></html>')
        (out / 'faces.html').write_text(page)
        subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '1.5'], check=True)
