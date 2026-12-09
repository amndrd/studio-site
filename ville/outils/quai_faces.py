# Les plaques numérotées des piliers du quai (scène 5, élément 2 : les piliers et le plafond), dans la charte des panneaux de la
# station (police DIN, fond brun-noir, crème, vert de la ligne Hotaru). 1 px = 1 mm (exportées ×2). Un numéro par pilier,
# de 1 (au pied de l'escalier) à 12 (au fond), comme le « 5 » des piliers de la référence 16.
#   A  comme la référence : une plaque sombre de 200 × 260 mm, le numéro en vert Hotaru, un filet crème ;
#   B  l'acier ancien : une plaque émaillée blanche de 220 × 220 mm, le numéro noir, quatre rivets ;
#   C  le Japon moderne : une plaque vert Hotaru de 220 × 220 mm aux coins arrondis, le numéro blanc.
# Écrit ville/textures/quai/<A|B|C>/pilier_NN.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/quai_faces.py
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
F = "'DIN Alternate'"; FOND, CREME, LIGNE = '#15110e', '#EFE3C4', '#2E8B6E'
N = 12

def plaque(var, n):
    if var == 'A':
        return (f'<div data-face="pilier_{n:02d}" class="face" style="width:200px;height:260px;background:{FOND};font-family:{F};'
                f'display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 0 10px {FOND},inset 0 0 0 14px {CREME}">'
                f'<span style="font-size:{190 if n < 10 else 132}px;font-weight:700;color:#3FBF8A;line-height:1;margin-top:14px">{n}</span></div>')
    if var == 'B':
        rivets = ''.join(f'<div style="position:absolute;{a}:14px;{b}:14px;width:16px;height:16px;border-radius:50%;'
                         f'background:radial-gradient(circle at 35% 35%,#fff,#9a968c)"></div>' for a in ('left', 'right') for b in ('top', 'bottom'))
        return (f'<div data-face="pilier_{n:02d}" class="face" style="width:220px;height:220px;background:#EEEAE0;font-family:{F};position:relative;'
                f'display:flex;align-items:center;justify-content:center;box-shadow:inset 0 0 0 22px #EEEAE0,inset 0 0 0 28px #1a1a1a">'
                f'{rivets}<span style="font-size:{150 if n < 10 else 118}px;font-weight:700;color:#141414;line-height:1;margin-top:12px">{n}</span></div>')
    return (f'<div data-face="pilier_{n:02d}" class="face" style="width:220px;height:220px;background:{LIGNE};border-radius:22px;font-family:{F};'
            f'display:flex;align-items:center;justify-content:center" data-transparent>'
            f'<span style="font-size:150px;font-weight:700;color:#FFFFFF;line-height:1;margin-top:12px">{n}</span></div>')

for var in 'ABC':
    out = RACINE / f'ville/textures/quai/{var}'; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:#888;display:flex;flex-wrap:wrap;'
            'gap:20px;width:1600px}.face{position:relative;overflow:hidden;box-sizing:border-box;flex:none}</style></head><body>'
            + ''.join(plaque(var, n) for n in range(1, N + 1)) + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
