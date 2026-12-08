# Les faces imprimées de l'armoire brune de l'immeuble de droite (scène 1), dessinées en HTML et exportées en PNG (1 px = 1 mm, ×2).
# Chaque face a la taille de la pièce qui la porte (ville/outils/blender/armoire.py) : une face transparente est imprimée sur la
# peinture (la peinture passe là où l'image est vide), une face opaque est une plaque.
# Les noms, les numéros et les marques sont inventés, en anglais (comme les panneaux de la station).
#   A  le distributeur du parking à vélos de la gare : la plaque de la visière, l'écran au fond de la niche, la porte (le triangle
#      rouge START, le clavier à membrane, les boutons, les étiquettes, la plaque de l'exploitant), l'autocollant du flanc.
#   B  le téléphone public : la plaque de la visière, le fond de la niche (le mode d'emploi), la façade du téléphone, la porte de
#      service, l'autocollant du flanc.
#   C  l'armoire à incendie : la plaque de la visière, la porte (le triangle rouge, FIRE HOSE, la vignette de contrôle, la plaque),
#      le numéro peint au pochoir sur le flanc.
# Écrit ville/textures/armoire/<variante>/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/armoire_faces.py [A,B,C]
# Retenu le 08/12 : A (B et C restent dans le kit).
import subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
VARS = (sys.argv[1] if len(sys.argv) > 1 else 'A,B,C').split(',')
D, H = "'DIN Alternate'", "'Helvetica Neue'"
ROUGE, CREME, BRUN = '#C9261D', '#EFE6D2', '#3A2416'

def face(nom, w, h, corps, fond='transparent'):
    t = ' data-transparent' if fond == 'transparent' else ''
    return f'<div data-face="{nom}"{t} class="face" style="width:{w}px;height:{h}px;background:{fond}">{corps}</div>'

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def txt(x, y, s, taille, couleur, police=D, poids=700, style=''):
    return ab(x, y, s, f'font-family:{police};font-size:{taille}px;font-weight:{poids};color:{couleur};white-space:nowrap;line-height:1.1;{style}')

def use(id_, graine, force):
    """Une usure : la peinture imprimée s'écaille par endroits, des éclats nets (un bruit seuillé) ; force de 0 (neuve) à 1."""
    return (f'<svg width="0" height="0" style="position:absolute"><filter id="{id_}" x="0" y="0" width="100%" height="100%">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.018 0.05" numOctaves="4" seed="{graine}" result="b"/>'
            f'<feColorMatrix in="b" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -40 0 0 0 {40 * (0.8 - 0.3 * force):.2f}" result="m"/>'
            f'<feComposite in="SourceGraphic" in2="m" operator="in"/></filter></svg>')

def usee(id_, graine, force, corps):
    return use(id_, graine, force) + f'<div style="position:absolute;inset:0;filter:url(#{id_})">{corps}</div>'

VELO = ('<svg width="S" height="S" viewBox="0 0 100 100" style="display:block"><g fill="none" stroke="C0" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="24" cy="66" r="18"/><circle cx="76" cy="66" r="18"/><path d="M24 66 L42 36 L66 36 L76 66 M42 36 L54 66 L66 36 M36 26 H50 M62 26 L66 36"/></g></svg>')
COMBINE = ('<svg width="S" height="S" viewBox="0 0 100 100" style="display:block"><path d="M22 30 C22 22 30 16 38 20 L46 36 C48 40 46 44 42 46 L38 48 C42 58 48 64 56 68 L58 64 '
           'C60 60 64 58 68 60 L82 68 C86 76 80 84 72 84 C42 82 20 60 22 30 Z" fill="C0"/></svg>')
def icone(svg, s, c): return svg.replace('"S"', f'"{s}"').replace('C0', c)

def triangle(x, y, w, h, mot=''):
    t = (f'<text x="{w / 2}" y="{h * 0.4}" text-anchor="middle" font-family="DIN Alternate" font-weight="700" font-size="{w * 0.2:.0f}" '
         f'fill="#F7F1E4">{mot}</text>') if mot else ''
    return ab(x, y, f'<svg width="{w}" height="{h}" style="display:block"><path d="M4 4 H{w - 4} L{w / 2} {h - 4} Z" fill="{ROUGE}" '
                    f'stroke="#F2EBDD" stroke-width="5" stroke-linejoin="round"/>{t}</svg>')

def clavier(x0, y0, touches, w, h, px, py, fond, ok=True):
    out = ''
    for k, c in enumerate(touches):
        coul = '#3FA34D' if (ok and c == 'OK') else '#E8B630' if (ok and c == 'C') else fond
        out += ab(x0 + (k % 3) * px, y0 + (k // 3) * py, txt(0, 0, c, h * 0.6, '#151515', D, 700, f'width:{w}px;text-align:center;top:{h * 0.18:.0f}px'),
                  f'width:{w}px;height:{h}px;border-radius:5px;background:{coul};box-shadow:0 2px 0 rgba(0,0,0,.35)')
    return out

def plaque_exploitant(x, y, l1, l2, l3, w=320, h=70):
    return ab(x, y, txt(12, 9, l1, 15, '#222') + txt(12, 31, l2, 12, '#333', H, 500) + txt(12, 49, l3, 12, '#333', H, 500),
              f'width:{w}px;height:{h}px;background:#E9E7E0')

# ── A : le distributeur du parking à vélos ──
def faces_A():
    t = []
    # la plaque de la visière (440 × 120)
    t.append(face('capot', 440, 120, ab(22, 18, txt(10, -6, 'P', 64, '#fff') + ab(44, 34, icone(VELO, 40, '#fff')), 'width:84px;height:84px;background:#2C5E9E;border-radius:6px')
                  + txt(124, 22, 'CYCLE PARKING', 40, BRUN) + txt(126, 72, 'PAY HERE · HAKONIWA STA. EXIT 4', 16, '#5A4030', D, 700, 'letter-spacing:1px'),
                  fond='#E8DEC6'))
    # le fond de la niche, derrière la vitre (370 × 300) : l'écran à cristaux liquides et le tarif
    lcd = ab(40, 26, txt(16, 12, 'ENTER BAY No.', 20, '#1F3A1C') + txt(16, 42, '- - - -', 38, '#1F3A1C', D, 700, 'letter-spacing:8px')
             + txt(196, 14, '24h', 16, '#1F3A1C'), 'width:290px;height:104px;background:linear-gradient(#B9D6A1,#9DC287);border-radius:4px;box-shadow:inset 0 0 0 5px #20251E')
    t.append(face('ecran', 370, 300, lcd
                  + txt(40, 150, 'Fee  ¥100 / day', 20, '#EDEDE6', H, 500) + txt(40, 178, 'Monthly pass  ¥1,800', 20, '#EDEDE6', H, 500)
                  + ab(40, 216, '', 'width:290px;height:2px;background:#6B6B66')
                  + ab(40, 232, icone(VELO, 36, '#9BB7D9')) + txt(88, 240, 'Racks 1 – 214 · Exit 4', 17, '#C9C9C2', H, 500),
                  fond='#24262A'))
    # la porte (410 × 1000) : le triangle rouge comme la référence, puis le mode d'emploi et l'équipement (en relief dans le kit)
    corps = (triangle(130, 70, 150, 135, 'START')
             + ab(28, 226, txt(14, 9, '1 Bay No.   2 Pay   3 Take receipt', 17, '#F1EEE6'), 'width:354px;height:38px;border-radius:5px;background:#2B2B2C')
             + ab(40, 290, clavier(14, 10, ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'C', '0', 'OK'], 54, 36, 62, 44, '#E4E2DC'),
                  'width:206px;height:188px;border-radius:8px;background:#B9BBBD')
             + ab(270, 290, txt(0, 30, 'RECEIPT', 14, '#fff', D, 700, 'width:80px;text-align:center'), 'width:80px;height:80px;border-radius:8px;background:#2F6DB0')
             + ab(270, 382, txt(0, 30, 'CANCEL', 14, '#fff', D, 700, 'width:80px;text-align:center'), 'width:80px;height:80px;border-radius:8px;background:#B5462E')
             + txt(42, 498, 'NOTES ¥1,000 ONLY', 15, CREME) + txt(272, 498, 'COINS', 15, CREME)
             + ab(40, 620, txt(12, 52, 'IC', 26, '#fff') + '<svg style="position:absolute;left:54px;top:16px" width="40" height="60"><g fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round">'
                  '<path d="M6 18 A20 20 0 0 1 6 42"/><path d="M16 10 A30 30 0 0 1 16 50"/><path d="M26 2 A40 40 0 0 1 26 58"/></g></svg>',
                  'width:110px;height:90px;border-radius:10px;background:#1E1F22')
             + txt(232, 612, 'RECEIPT ▼', 14, CREME) + txt(150, 742, 'CHANGE ▼', 14, CREME)
             + plaque_exploitant(45, 905, 'HAKONIWA STA. CYCLE PARKING', 'Kazemori Parking Service · Tel 03-0000-5180', 'Machine No. 3 · out of order? press CANCEL 5 s'))
    t.append(face('face', 410, 1000, usee('uA', 11, 0.12, corps)))
    # le flanc gauche, celui que voit la caméra (280 × 900)
    t.append(face('cote', 280, 900, usee('uAc', 4, 0.18, ab(25, 60, txt(26, 8, 'P', 120, '#fff') + ab(116, 46, icone(VELO, 90, '#fff'))
                                                                + txt(26, 168, 'Cycle parking', 28, '#fff') + txt(26, 206, 'pay station  →', 28, '#fff'),
                                                                'width:230px;height:260px;border-radius:12px;background:#2C5E9E'))))
    return t

# ── B : le téléphone public ──
def faces_B():
    t = []
    t.append(face('capot', 440, 120, ab(26, 22, icone(COMBINE, 76, '#fff')) + txt(118, 22, 'PUBLIC PHONE', 42, '#fff') + txt(120, 72, 'IC CARD · ¥10 · ¥100', 17, '#DDEFE2', D, 700, 'letter-spacing:1px'),
                  fond='#2F8A4E'))
    # le fond de la niche (370 × 660) : le mode d'emploi au-dessus du téléphone, son numéro en dessous
    t.append(face('ecran', 370, 660, ab(25, 22, txt(16, 12, 'HOW TO CALL', 22, '#222') + txt(16, 44, '1 Lift the receiver   2 Card or coins', 15, '#333', H, 500)
                                               + txt(16, 66, '3 Dial   ·   Local call ¥10 / 1 min', 15, '#333', H, 500)
                                               + txt(16, 96, 'Emergency 110 · 119  free, red button', 15, ROUGE, H, 600)
                                               + txt(16, 124, 'Telephone cards: station kiosk', 14, '#555', H, 500),
                                          'width:320px;height:150px;background:#F1EFE8;border-radius:4px')
                  + ab(25, 586, txt(14, 10, 'This telephone  03-0000-2741', 15, '#222', D, 700) + txt(14, 32, 'Out of order? 0120-000-151 (free)', 12, '#444', H, 500),
                       'width:320px;height:54px;background:#E4E1D8;border-radius:3px'),
                  fond='#B9B5AB'))
    # la façade du téléphone (200 × 320)
    t.append(face('telephone', 200, 320, ab(20, 18, txt(10, 8, '¥ 0', 24, '#1F3A1C') + txt(100, 13, 'CARD', 13, '#1F3A1C'),
                                              'width:160px;height:44px;background:#AFCB98;border-radius:3px;box-shadow:inset 0 0 0 3px #2B3328')
                  + txt(20, 74, 'Lift the receiver', 13, '#14301C', H, 600) + txt(20, 92, 'Card or coins, then dial', 13, '#14301C', H, 600)
                  + ab(14, 112, clavier(8, 8, ['1', '2', '3', '4', '5', '6', '7', '8', '9', '*', '0', '#'], 48, 32, 56, 40, '#EEEDEA', ok=False),
                       'width:176px;height:168px;border-radius:6px;background:#7F9A7D')
                  + ab(12, 286, txt(8, 6, 'EMERGENCY 110 · 119', 13, '#fff') + txt(8, 21, 'free · lift and press red', 9, '#fff', H, 600),
                       f'width:176px;height:32px;background:{ROUGE};border-radius:3px'),
                  fond='linear-gradient(#9DBA98,#86A584)'))
    # la porte de service, sous la niche (410 × 620)
    t.append(face('face', 410, 620, usee('uB', 5, 0.12, ab(85, 44, ab(10, 8, icone(COMBINE, 40, '#fff')) + txt(60, 15, 'PUBLIC PHONE', 24, '#fff'),
                                                           'width:240px;height:56px;border-radius:6px;background:#2F8A4E')
                                                        + txt(88, 122, 'COIN BOX · SERVICE ONLY', 13, CREME, D, 700, 'letter-spacing:1px')
                                                        + plaque_exploitant(45, 526, 'TELEPHONE No. 2741 · HAKONIWA STA.', 'Kazemori Telecom · maintenance 0120-000-151',
                                                                            'Do not stick posters on this cabinet'))))
    t.append(face('cote', 280, 900, usee('uBc', 9, 0.18, ab(45, 60, ab(25, 18, icone(COMBINE, 140, '#fff')) + txt(22, 178, 'PHONE', 40, '#fff'),
                                                               'width:190px;height:240px;border-radius:14px;background:#2F8A4E'))))
    return t

# ── C : l'armoire à incendie ──
def faces_C():
    t = []
    t.append(face('capot', 320, 120, txt(18, 18, 'FIRE HYDRANT', 38, ROUGE, D, 700, 'letter-spacing:1px') + txt(20, 70, 'OUTDOOR HOSE · No. 3', 15, '#6A2A22', D, 700) + txt(20, 92, 'HAKONIWA FIRE STATION', 13, '#6A2A22', D, 700),
                  fond='#EDE6D6'))
    # la porte (410 × 1320) : la fenêtre (en haut, 45–365 × 40–300) est vide, le verre est dans le kit
    corps = (triangle(130, 400, 150, 135)
             + txt(38, 580, 'FIRE', 82, '#F4EFE6', D, 700, 'letter-spacing:8px') + txt(38, 668, 'HOSE', 82, '#F4EFE6', D, 700, 'letter-spacing:8px')
             + txt(40, 772, 'HYDRANT No. 3', 22, '#F4EFE6', D, 700, 'letter-spacing:2px')
             + txt(40, 806, 'Keep clear · do not block', 17, '#F4EFE6', H, 500)
             + ab(250, 900, txt(0, 22, 'INSPECTED', 13, '#1D4F86', D, 700, 'width:96px;text-align:center') + txt(0, 40, '2026 · 10', 15, '#1D4F86', D, 700, 'width:96px;text-align:center')
                  + txt(0, 60, 'Kazemori', 11, '#1D4F86', H, 600, 'width:96px;text-align:center'),
                  'width:96px;height:96px;border-radius:50%;background:#F4F1E8;box-shadow:inset 0 0 0 4px #1D4F86')
             + plaque_exploitant(45, 1222, 'OUTDOOR FIRE HYDRANT No. 3', 'Open the door · pull out the hose · open the valve', 'Hakoniwa Fire Station · call 119 first'))
    t.append(face('face', 410, 1320, usee('uC', 21, 0.16, corps)))
    t.append(face('cote', 280, 900, usee('uCc', 2, 0.35, txt(34, 330, 'No.3', 96, '#F4EFE6', D, 700, 'opacity:.92'))))
    return t

GEN = dict(A=faces_A, B=faces_B, C=faces_C)
for v in VARS:
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start;background:transparent}'
            '.face{position:relative;overflow:hidden;flex:none}</style></head><body>' + ''.join(GEN[v]()) + '</body></html>')
    out = RACINE / 'ville/textures/armoire' / v; out.mkdir(parents=True, exist_ok=True)
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
