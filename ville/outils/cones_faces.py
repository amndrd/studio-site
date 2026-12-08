# Les panneaux sur cône de la variante C (scène 1), dessinés en HTML et exportés en PNG (1 px = 1 mm, ×2). Les textes sont
# inventés, en anglais (comme les panneaux de la station) ; les pictogrammes suivent les panneaux japonais (le stationnement
# interdit : le disque bleu, l'anneau et la barre rouges), sans personnage.
#   parking  devant l'entrée, sur la route : NO PARKING, la sortie 4 de la station.
#   velo     sur le trottoir : NO BICYCLE PARKING, la direction du parking à vélos.
# Écrit ville/textures/cones/C/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/cones_faces.py
# Retenu le 08/12 : A, les cônes orange unis, qui n'ont pas de panneau (ceux de C restent dans le kit).
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
D, H = "'DIN Alternate'", "'Helvetica Neue'"
ROUGE, BLEU = '#D2232A', '#1F4FA0'

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def centre(y, s, taille, couleur, l, police=D, poids=700, style=''):
    return ab(0, y, s, f'width:{l}px;text-align:center;font-family:{police};font-size:{taille}px;font-weight:{poids};color:{couleur};line-height:1.05;{style}')

def plaque(l, h, picto, titre, lignes):
    c = ab(0, 0, '', f'width:{l}px;height:{h}px;background:#F7F7F4')
    c += ab(7, 7, '', f'width:{l - 20}px;height:{h - 20}px;border:3px solid {ROUGE};border-radius:10px')
    c += centre(20, titre, 25, ROUGE, l, D, 700, 'letter-spacing:1px')
    c += ab((l - 120) // 2, 56, picto.replace('width="150" height="150"', 'width="120" height="120"'))
    y = 188
    for t, taille, coul in lignes: c += centre(y, t, taille, coul, l, H, 600); y += taille + 7
    return c

STATIONNEMENT = (f'<svg width="150" height="150" viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="{BLEU}" stroke="{ROUGE}" stroke-width="8"/>'
                 f'<path d="M20 20 L80 80" stroke="{ROUGE}" stroke-width="9"/></svg>')
VELO = (f'<svg width="150" height="150" viewBox="0 0 100 100"><circle cx="50" cy="50" r="45" fill="#fff" stroke="{ROUGE}" stroke-width="8"/>'
        '<g fill="none" stroke="#1a1a1a" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="31" cy="60" r="12"/><circle cx="69" cy="60" r="12"/><path d="M31 60 L44 38 L62 38 L69 60 M44 38 L52 60 L62 38 M40 32 H50 M58 32 L62 38"/></g>'
        f'<path d="M21 21 L79 79" stroke="{ROUGE}" stroke-width="8"/></svg>')

faces = {
    'C': [('parking', 220, 270, plaque(220, 270, STATIONNEMENT, 'NO PARKING',
                                       [('Station entrance', 20, '#222'), ('Hakoniwa Sta. · Exit 4', 15, '#444')])),
          ('velo', 220, 270, plaque(220, 270, VELO, 'NO BICYCLES',
                                    [('Bicycle parking', 20, '#222'), ('this way, 50 m  →', 15, '#444')]))],
}

for v, fs in faces.items():
    corps = ''.join(f'<div data-face="{n}" class="face" style="width:{w}px;height:{h}px">{c}</div>' for n, w, h, c in fs)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;display:flex;gap:20px;align-items:flex-start}'
            '.face{position:relative;overflow:hidden;flex:none}</style></head><body>' + corps + '</body></html>')
    out = RACINE / 'ville/textures/cones' / v; out.mkdir(parents=True, exist_ok=True)
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
