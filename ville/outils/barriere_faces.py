# Les plaques des barrières de la scène 1, dessinées en HTML et exportées en PNG (1 px = 1 mm, ×2). Le quartier, les numéros
# et les consignes sont inventés, en anglais (comme les panneaux de la station).
#   B  la plaque de l'arrondissement accrochée à la barrière verte, à la manière des barrières de Tokyo : l'emblème (une feuille
#      de camphrier inventée), le nom du quartier, la consigne pour les vélos, le numéro de la barrière.
# Écrit ville/textures/barriere/<variante>/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/barriere_faces.py
# Retenu le 08/12 : A, qui n'a pas de plaque (celle de B reste dans le kit).
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
D, H = "'DIN Alternate'", "'Helvetica Neue'"
VERT = '#1F5A3A'

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def txt(x, y, s, taille, couleur, police=D, poids=700, style=''):
    return ab(x, y, s, f'font-family:{police};font-size:{taille}px;font-weight:{poids};color:{couleur};white-space:nowrap;line-height:1.1;{style}')

EMBLEME = ('<svg width="96" height="96" viewBox="0 0 100 100" style="display:block"><circle cx="50" cy="50" r="46" fill="none" stroke="#fff" stroke-width="6"/>'
           '<path d="M50 18 C70 30 74 52 54 74 L50 84 L46 74 C26 52 30 30 50 18 Z" fill="#fff"/><path d="M50 30 V80" stroke="' + VERT + '" stroke-width="4"/></svg>')

faces = {'B': [('plaque', 450, 180,
                ab(0, 0, '', f'width:450px;height:180px;background:{VERT}')
                + ab(10, 10, '', 'width:426px;height:156px;border:2px solid #E9F0EA;border-radius:6px')
                + ab(28, 42, EMBLEME)
                + txt(140, 30, 'HAKONIWA WARD', 34, '#fff') + txt(142, 74, 'Cyclists: please walk your bike', 19, '#E9F0EA', H, 600)
                + txt(142, 100, 'on this sidewalk', 19, '#E9F0EA', H, 600) + txt(142, 136, 'Road Section · railing No. 4-112', 13, '#B9D3C1', D, 700))]}

for v, fs in faces.items():
    corps = ''.join(f'<div data-face="{n}" class="face" style="width:{w}px;height:{h}px">{c}</div>' for n, w, h, c in fs)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;display:flex;gap:20px;align-items:flex-start}'
            '.face{position:relative;overflow:hidden;flex:none}</style></head><body>' + corps + '</body></html>')
    out = RACINE / 'ville/textures/barriere' / v; out.mkdir(parents=True, exist_ok=True)
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
