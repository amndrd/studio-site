# Les plaques du poteau de la scène 1, dessinées en HTML et exportées en PNG (1 px = 1 mm, ×2). Les noms, les numéros et les
# consignes sont inventés, en anglais (comme les panneaux de la station).
#   A  la plaque du lampadaire : le numéro du lampadaire de l'arrondissement, sous l'emblème (la feuille de camphrier de B des
#      barrières), à appeler en cas de panne.
#   B  l'enseigne de la rue commerçante, accrochée au mât (Ekimae Ginza-dori, à lire des deux côtés), et la plaque de l'association.
#   C  la plaque du poteau d'arrivée (Hakoniwa Power, son numéro) et la plaque jaune « danger, haute tension ».
# Écrit ville/textures/poteau/<variante>/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/poteau_faces.py
# Retenu le 08/12 : A, la plaque du lampadaire (les faces de B et C restent dans le kit).
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
D, H, F = "'DIN Alternate'", "'Helvetica Neue'", "'Futura'"
VERT = '#1F5A3A'

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def txt(x, y, s, taille, couleur, police=D, poids=700, style=''):
    return ab(x, y, s, f'font-family:{police};font-size:{taille}px;font-weight:{poids};color:{couleur};white-space:nowrap;line-height:1.05;{style}')

def centre(y, s, taille, couleur, l, police=D, poids=700, style=''):
    return ab(0, y, s, f'width:{l}px;text-align:center;font-family:{police};font-size:{taille}px;font-weight:{poids};color:{couleur};line-height:1.05;{style}')

FEUILLE = ('<svg width="{t}" height="{t}" viewBox="0 0 100 100" style="display:block"><circle cx="50" cy="50" r="46" fill="none" stroke="{c}" stroke-width="7"/>'
           '<path d="M50 18 C70 30 74 52 54 74 L50 84 L46 74 C26 52 30 30 50 18 Z" fill="{c}"/><path d="M50 30 V80" stroke="{f}" stroke-width="5"/></svg>')

def plaque_numero(l, h, haut, lignes, numero, pied):
    """Une plaque d'aluminium blanc, son bandeau de couleur en haut, le numéro en grand."""
    c = ab(0, 0, '', f'width:{l}px;height:{h}px;background:#EEF0EC')
    c += ab(0, 0, '', f'width:{l}px;height:58px;background:{haut}')
    c += ab((l - 40) // 2, 9, FEUILLE.format(t=40, c='#fff', f=haut))
    y = 68
    for s in lignes: c += centre(y, s, 11, '#2B2F2C', l); y += 13
    c += centre(y + 6, numero, 22, '#141615', l, D, 700, 'letter-spacing:-0.5px')
    c += centre(h - 40, pied[0], 8, '#4A504C', l, H, 600)
    c += centre(h - 28, pied[1], 9, '#2B2F2C', l, D, 700)
    c += ab(3, 3, '', f'width:{l - 10}px;height:{h - 10}px;border:2px solid rgba(0,0,0,0.18);border-radius:4px')
    return c

ENSEIGNE = ('<svg width="150" height="150" viewBox="0 0 100 100" style="display:block">'
            '<path d="M30 22 H70 L66 30 H34 Z" fill="#E9C46A"/><rect x="28" y="30" width="44" height="46" rx="16" fill="#E9C46A"/>'
            '<path d="M30 44 H70 M30 54 H70 M30 64 H70" stroke="#5A2E1C" stroke-width="3"/><path d="M34 76 H66 L70 84 H30 Z" fill="#E9C46A"/>'
            '<path d="M50 10 V22 M50 84 V92" stroke="#E9C46A" stroke-width="4"/></svg>')

def enseigne(l, h):
    """L'enseigne verticale de la rue commerçante : brun, la lanterne, le nom en travers (à lire en penchant la tête)."""
    c = ab(0, 0, '', f'width:{l}px;height:{h}px;background:#4A2416')
    c += ab(10, 10, '', f'width:{l - 24}px;height:{h - 24}px;border:2px solid #C9A25A;border-radius:10px')
    c += ab((l - 150) // 2, 34, ENSEIGNE)
    nom = (f'<div style="font-family:{F};font-weight:700;font-size:76px;color:#F6EBD3;letter-spacing:3px;white-space:nowrap;line-height:1">'
           'EKIMAE GINZA</div>')
    c += ab(l // 2 + 44, 222, nom, 'transform-origin:0 0;transform:rotate(90deg)')
    c += ab(l // 2 - 58, 222, f'<div style="font-family:{F};font-weight:500;font-size:36px;color:#E9C46A;letter-spacing:5px;white-space:nowrap;line-height:1">'
            'SHOPPING STREET</div>', 'transform-origin:0 0;transform:rotate(90deg)')
    c += centre(h - 84, 'since 1958', 26, '#E9C46A', l, F, 500, 'font-style:italic')
    return c

def danger(l, h):
    c = ab(0, 0, '', f'width:{l}px;height:{h}px;background:#F2C318')
    c += ab(8, 8, '', f'width:{l - 20}px;height:{h - 20}px;border:2px solid #111;border-radius:4px')
    c += ab((l - 64) // 2, 16, '<svg width="64" height="58" viewBox="0 0 100 90"><path d="M50 4 L96 86 H4 Z" fill="#111"/>'
            '<path d="M56 22 L36 56 H50 L42 80 L66 44 H52 Z" fill="#F2C318"/></svg>')
    c += centre(80, 'DANGER', 22, '#111', l, D, 700)
    c += centre(106, 'HIGH VOLTAGE', 11, '#111', l, D, 700)
    c += centre(124, 'Do not climb', 11, '#111', l, H, 700)
    c += centre(144, 'HAKONIWA POWER', 8, '#111', l, D, 700)
    return c

faces = {
    'A': [('plaque', 80, 220, plaque_numero(80, 220, VERT, ['HAKONIWA', 'WARD', 'STREET LIGHT'], '4-038', ('IF OUT, CALL', '03-1192-0438')))],
    'B': [('enseigne', 300, 960, enseigne(300, 960)),
          ('plaque', 80, 220, plaque_numero(80, 220, '#6B2E1A', ['EKIMAE', 'GINZA', 'ASSOC.'], 'No. 12', ('IF OUT, CALL', '03-1192-5512')))],
    'C': [('plaque', 80, 220, plaque_numero(80, 220, '#1D3E6E', ['HAKONIWA', 'POWER', 'SERVICE POLE'], '4-112-1', ('EMERGENCY', '0120-58-110'))),
          ('danger', 120, 170, danger(120, 170))],
}

for v, fs in faces.items():
    corps = ''.join(f'<div data-face="{n}" class="face" style="width:{w}px;height:{h}px">{c}</div>' for n, w, h, c in fs)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;display:flex;gap:20px;align-items:flex-start}'
            '.face{position:relative;overflow:hidden;flex:none}</style></head><body>' + corps + '</body></html>')
    out = RACINE / 'ville/textures/poteau' / v; out.mkdir(parents=True, exist_ok=True)
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
