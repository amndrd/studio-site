# Les faces imprimées de la rame du quai (scène 5, élément 7) : la girouette de la cabine (la destination, en diodes), celle
# du flanc, et l'insigne de la ligne sur la face avant. 1 px = 1 mm (exportées ×2). La rame va vers Kazemori (le tableau des
# départs : « Hotaru Line · for Kazemori »), ligne Hotaru (H), son vert. Des textes à nous, en lettres latines.
#   A  inox et bande verte : les diodes orange d'une girouette des années 1990, l'omnibus dans sa case verte ;
#   B  Tokyo : les diodes blanches en couleurs, LOCAL en blanc sur le vert de la ligne ;
#   C  Hong Kong : les diodes ambrées, la case carrée de la ligne, « To Kazemori ».
# Écrit ville/textures/quai_rame/<A|B|C>/*.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/quai_rame_faces.py
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
F = "'DIN Alternate'"; LIGNE = '#2E8B6E'

def face(nom, w, h, style, contenu):
    return f'<div data-face="{nom}" class="face" style="width:{w}px;height:{h}px;font-family:{F};{style}">{contenu}</div>'

def pos(x, y, w, h, style='', contenu=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{contenu}</div>'

def diodes(pas):
    """La trame des diodes : une grille sombre posée sur le texte."""
    t = f'rgba(0,0,0,0.62) 0 {pas * 0.34:.1f}px, transparent {pas * 0.34:.1f}px {pas}px'
    return (f'<div style="position:absolute;left:0;top:0;width:100%;height:100%;'
            f'background:repeating-linear-gradient(90deg,{t}),repeating-linear-gradient(0deg,{t})"></div>')

def girouette(var, w, h):
    """La destination : la case du type de train, Kazemori, la trame."""
    k = h / 170
    fd = min(118 * k, (w - 300 * k) / 5.4)                         # la destination tient dans la place qui reste
    if var == 'A':
        case = pos(round(14 * k), round(22 * k), round(250 * k), round(126 * k), f'background:#1FA05A;color:#111;text-align:center;'
                   f'font-size:{round(70 * k)}px;line-height:{round(126 * k)}px;font-weight:700', 'LOCAL')
        dest = pos(round(290 * k), 0, w - round(300 * k), h, f'color:#FF8A1E;text-align:center;font-size:{round(fd)}px;'
                   f'line-height:{h}px;font-weight:700;letter-spacing:{round(6 * k)}px', 'KAZEMORI')
    elif var == 'B':
        case = pos(round(14 * k), round(22 * k), round(250 * k), round(126 * k), f'background:{LIGNE};color:#fff;text-align:center;'
                   f'font-size:{round(70 * k)}px;line-height:{round(126 * k)}px;font-weight:700', 'LOCAL')
        dest = pos(round(290 * k), 0, w - round(300 * k), h, f'color:#F4F6F8;text-align:center;font-size:{round(fd)}px;'
                   f'line-height:{h}px;font-weight:700;letter-spacing:{round(6 * k)}px', 'Kazemori')
    else:
        case = pos(round(30 * k), round(30 * k), round(110 * k), round(110 * k), f'background:{LIGNE};color:#fff;text-align:center;'
                   f'font-size:{round(84 * k)}px;line-height:{round(110 * k)}px;font-weight:700', 'H')
        dest = pos(round(170 * k), 0, w - round(180 * k), h, f'color:#FFB21E;text-align:center;font-size:{round(min(104 * k, (w - 180 * k) / 6.6))}px;'
                   f'line-height:{h}px;font-weight:700;letter-spacing:{round(3 * k)}px', 'To Kazemori')
    return face(f'girouette{"" if w > 800 else "_flanc"}', w, h, 'position:relative;background:#050505', case + dest + diodes(6))

def insigne(var):
    """L'insigne de la ligne, sur la face avant : le rond vert, H et le numéro de la voiture."""
    fond = '#F2F2EE' if var != 'C' else LIGNE
    encre = LIGNE if var != 'C' else '#fff'
    return face('insigne', 200, 200, f'position:relative;background:transparent;border-radius:50%;border:18px solid {encre};'
                f'box-sizing:border-box;background:{fond}',
                pos(0, 22, 164, 100, f'text-align:center;font-size:96px;font-weight:700;color:{encre}', 'H') +
                pos(0, 112, 164, 40, f'text-align:center;font-size:30px;font-weight:700;color:{encre};letter-spacing:2px', '07'))

def numero(var):
    """Le numéro de la voiture, peint sous la vitre de la cabine."""
    encre = '#1A1A1A'
    return face('numero', 360, 90, 'position:relative;background:transparent',
                pos(0, 0, 360, 90, f'text-align:center;font-size:72px;font-weight:700;color:{encre};letter-spacing:4px;line-height:90px',
                    {'A': '7104', 'B': '7104', 'C': 'H104'}[var]))

for var in 'ABC':
    out = RACINE / f'ville/textures/quai_rame/{var}'; out.mkdir(parents=True, exist_ok=True)
    faces = [girouette(var, 1100, 170), girouette(var, 540, 130), insigne(var), numero(var)]
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:transparent;display:flex;flex-wrap:wrap;'
            'gap:20px;width:4200px}.face{position:relative;overflow:hidden;box-sizing:border-box;flex:none}</style></head><body>'
            + ''.join(faces) + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
