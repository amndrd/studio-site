# Les faces imprimées des boîtiers du mur de gauche (scène 1), dessinées en HTML et exportées en PNG (1 px = 1 mm, ×2). Les
# marques, les noms et les numéros sont inventés, en anglais (comme les panneaux de la station).
#   A  comme la référence : l'étiquette d'aluminium du gestionnaire sur chaque coffret.
#   B  les compteurs électriques : le cadran des deux compteurs communicants (Minato Keiki), l'étiquette du tableau, le danger.
#   C  le gaz : la face du chauffe-eau (Nagi), le cadran du compteur de gaz (Hotaru Gas), l'étiquette jaune du tuyau.
# Écrit ville/textures/compteurs/<variante>/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/compteurs_faces.py
# Retenu le 08/12 : A, l'étiquette d'aluminium du gestionnaire (les faces de B et C restent dans le kit).
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
D, H = "'DIN Alternate'", "'Helvetica Neue'"

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def txt(x, y, s, taille, couleur, police=H, poids=600, style=''):
    return ab(x, y, s, f'font-family:{police};font-size:{taille}px;font-weight:{poids};color:{couleur};white-space:nowrap;line-height:1.05;{style}')

def boite(x, y, w, h, style):
    return ab(x, y, '', f'width:{w}px;height:{h}px;{style}')

def code_barre(x, y, w, h, graine=3):
    import random
    rnd = random.Random(graine); c = ''; k = 0
    while k < w:
        e = rnd.choice((1, 1, 2, 3)); c += boite(x + k, y, e, h, 'background:#222'); k += e + rnd.choice((1, 2, 2, 3))
    return c

def etiquette(w, h, titre, lignes, graine):
    """Une étiquette d'alu gravée : le nom du gestionnaire, le numéro, un code-barres."""
    c = boite(0, 0, w, h, 'background:#D9DAD6;border:2px solid #8E908C;box-sizing:border-box;border-radius:4px')
    c += txt(8, 7, titre, 11, '#1D3E6E', D, 700, 'letter-spacing:0.5px')
    y = 24
    for s in lignes: c += txt(8, y, s, 9, '#333'); y += 12
    c += code_barre(8, h - 20, w - 16, 13, graine)
    return c

def danger(w=80, h=90):
    c = boite(0, 0, w, h, 'background:#F2C230;border-radius:5px')
    c += ab(10, 6, f'<svg width="{w - 20}" height="52" viewBox="0 0 60 52"><path d="M30 3 L57 49 L3 49 Z" fill="none" stroke="#111" stroke-width="5" stroke-linejoin="round"/>'
                   '<path d="M33 15 L24 31 L31 31 L26 44 L38 26 L31 26 Z" fill="#111"/></svg>')
    c += txt(0, 62, 'DANGER', 13, '#111', D, 700, f'width:{w}px;text-align:center')
    c += txt(0, 76, 'Keep out', 9, '#111', H, 600, f'width:{w}px;text-align:center')
    return c

def compteur(w=170, h=240, num='04271.3', serie='MK-17 0482 335'):
    """Le cadran d'un compteur communicant : la marque, l'afficheur, les voyants, les plaques."""
    c = boite(0, 0, w, h, 'background:#EDEEEA')
    c += txt(12, 12, 'MINATO KEIKI', 12, '#2A4A7A', D, 700, 'letter-spacing:1px')
    c += txt(12, 28, 'Smart meter · 100 V 30 A · 50 Hz', 8, '#444')
    c += boite(14, 50, w - 28, 50, 'background:#9FB09A;border:3px solid #333;box-sizing:border-box;border-radius:3px')
    c += txt(22, 60, num, 26, '#1B231B', D, 700, 'letter-spacing:2px')
    c += txt(w - 52, 84, 'kWh', 9, '#1B231B', H, 700)
    c += boite(18, 112, 8, 8, 'background:#C8272D;border-radius:50%') + txt(30, 111, '1000 imp/kWh', 8, '#444')
    c += boite(w - 40, 108, 22, 14, 'background:#333;border-radius:2px')
    c += boite(14, 134, w - 28, 54, 'background:#F7F7F4;border:1px solid #999')
    for k, s in enumerate(('Hakoniwa Bldg. 1F', serie, 'Verified 2024 · valid to 2034')): c += txt(20, 140 + 15 * k, s, 9, '#333')
    c += boite(0, h - 36, w, 36, 'background:#D6D7D2') + txt(12, h - 26, 'Minato Power · Meter No. 7', 10, '#333', H, 700)
    return c

def tableau(w=300, h=90):
    c = boite(0, 0, w, h, 'background:#F4F3EE;border:2px solid #777;box-sizing:border-box')
    c += txt(12, 10, 'DISTRIBUTION BOARD', 15, '#222', D, 700, 'letter-spacing:1px')
    c += txt(12, 32, 'Hakoniwa Bldg. · 1F shops · 3φ 200 V / 1φ 100 V', 10, '#333')
    c += txt(12, 48, 'Main breaker inside · Do not open', 10, '#C8272D', H, 700)
    c += txt(12, 66, 'In case of trouble : Minato Power  0120-417-552', 9, '#333')
    return c

def chauffe_eau(w=460, h=200):
    """La face du chauffe-eau, sous la grille d'évacuation : la marque, le modèle, le voyant."""
    c = txt(24, 22, 'nagi', 34, '#5B6A72', "'Avenir Next'", 700, 'letter-spacing:1px')
    c += txt(26, 66, 'GAS WATER HEATER · 24', 12, '#5B6A72', D, 700, 'letter-spacing:2px')
    c += boite(w - 70, 30, 40, 40, 'border:3px solid #6FA35A;border-radius:50%;box-sizing:border-box')
    c += txt(w - 64, 42, 'eco', 13, '#6FA35A', "'Avenir Next'", 700)
    c += boite(24, 100, w - 48, 2, 'background:rgba(90,100,110,0.4)')
    c += txt(24, 112, 'Outdoor type · City gas 13A · Do not cover the exhaust', 10, '#5B6A72')
    c += txt(24, 128, 'NG-2421AW · No. 24-118035', 10, '#5B6A72')
    return c

def gaz(w=200, h=220):
    """Le cadran du compteur de gaz : la marque, le totalisateur, la touche de réarmement, les plaques."""
    c = boite(0, 0, w, h, 'background:#E6E7E3')
    c += txt(14, 12, 'HOTARU GAS', 15, '#B3262B', D, 700, 'letter-spacing:1px')
    c += txt(14, 32, 'Microcomputer gas meter · N2.5', 9, '#333')
    c += boite(14, 50, w - 28, 44, 'background:#111;border-radius:3px')
    for k, ch in enumerate('03812'):
        c += boite(20 + k * 24, 56, 20, 32, 'background:#F4F4F0;border-radius:2px') + txt(23 + k * 24, 58, ch, 25, '#111', D, 700)
    c += boite(20 + 5 * 24, 56, 20, 32, 'background:#C8272D;border-radius:2px') + txt(23 + 5 * 24, 58, '4', 25, '#FFF', D, 700)
    c += txt(w - 34, 72, 'm³', 12, '#EEE', H, 700)
    c += boite(18, 108, 54, 54, 'background:#F2C230;border:3px solid #333;border-radius:50%;box-sizing:border-box')
    c += txt(84, 112, 'Shut-off reset', 10, '#222', H, 700) + txt(84, 126, 'Press and hold', 9, '#333') + txt(84, 139, 'for 3 seconds', 9, '#333')
    c += boite(14, 174, w - 28, 34, 'background:#F7F7F4;border:1px solid #999')
    c += txt(20, 180, 'Hakoniwa Bldg. · Kissa 1F', 9, '#333') + txt(20, 193, 'No. HG 2219 4471', 9, '#333')
    return c

def ruban_gaz(w=110, h=40):
    c = boite(0, 0, w, h, 'background:#F2C230')
    c += txt(0, 8, 'GAS', 18, '#111', D, 700, f'width:{w}px;text-align:center;letter-spacing:3px')
    c += txt(0, 27, 'Hotaru Gas', 8, '#111', H, 600, f'width:{w}px;text-align:center')
    return c

faces = {
    'A': [('etiquette_haut', 150, 86, etiquette(150, 86, 'MINATO POWER', ('Telecom relay · No. 4-07-118', 'Hakoniwa Bldg. · east wall', 'Inspected 03/2026'), 3)),
          ('etiquette_bas', 150, 86, etiquette(150, 86, 'MINATO POWER', ('Controller · No. 4-07-121', 'Hakoniwa Bldg. · east wall', 'Inspected 03/2026'), 5))],
    'B': [('compteur_1', 170, 240, compteur(170, 240, '04271.3', 'MK-17 0482 335')), ('compteur_2', 170, 240, compteur(170, 240, '18839.6', 'MK-17 0482 341')),
          ('tableau', 300, 90, tableau()), ('danger', 80, 90, danger())],
    'C': [('chauffe_eau', 460, 200, chauffe_eau()), ('gaz', 200, 220, gaz()), ('ruban', 110, 40, ruban_gaz()),
          ('etiquette_bas', 150, 86, etiquette(150, 86, 'MINATO POWER', ('Controller · No. 4-07-121', 'Hakoniwa Bldg. · east wall', 'Inspected 03/2026'), 5))],
}
TRANSPARENTES = {('C', 'chauffe_eau')}                                # imprimée sur la tôle du chauffe-eau

for v, fs in faces.items():
    transp = lambda n: ' data-transparent' if (v, n) in TRANSPARENTES else ''
    corps = ''.join(f'<div data-face="{n}"{transp(n)} class="face" style="width:{w}px;height:{h}px">{c}</div>' for n, w, h, c in fs)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;display:flex;gap:20px;align-items:flex-start}'
            '.face{position:relative;overflow:hidden;flex:none}</style></head><body>' + corps + '</body></html>')
    out = RACINE / 'ville/textures/compteurs' / v; out.mkdir(parents=True, exist_ok=True)
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
