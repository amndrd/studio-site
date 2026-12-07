# Les peintures des deux travées du grand rideau de fer de l'immeuble de droite (scène 1), dessinées en HTML et exportées en PNG
# à fond transparent, 1 px = 1 mm : chaque image couvre une travée entière (1,73 × 2,54 m), posée sur les lames.
# Les graffitis, les noms et les numéros sont inventés.
#   A  comme la référence : un graffiti en contour seul, de grosses lettres en bulles (MOGU) sur la travée de gauche ;
#      une petite signature sur celle de droite ;
#   B  le même mot, rempli : un dégradé orange-rose, un contour noir, un relief bleu nuit, des reflets ; une affiche
#      « For rent » scotchée et des autocollants sur la travée de droite ;
#   C  une peinture de rideau (comme celles des commerçants japonais) sur les deux travées : le nom de la quincaillerie,
#      un coucher de soleil sur la mer, un train sur un pont ; une petite signature dans un coin.
# Écrit ville/textures/rideau/<variante>/{b1,b2}.png (avec faces.html), par ville/outils/faces.mjs (data-transparent).
# usage : python3 ville/outils/rideau_faces.py [A,B,C]
import subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
VARS = (sys.argv[1] if len(sys.argv) > 1 else 'A,B,C').split(',')
W, H, POTEAU = 1730, 2540, 120          # une travée, et le poteau du milieu (pour la peinture continue de C)
D, R, F = "'DIN Alternate'", "'Arial Rounded MT Bold'", "'Futura'"

def face(nom, corps):
    return f'<div data-face="{nom}" data-transparent style="position:relative;width:{W}px;height:{H}px;overflow:hidden;flex:none">{corps}</div>'

# les lettres en bulles : (lettre, x, y de la ligne de base, rotation)
# mesuré sur la référence : le graffiti couvre x = 5,42–6,87 m et z = 1,32–2,16 m, soit ici x = 170–1 620, y = 630–1 470
LETTRES = [('M', 225, 1380, -5), ('O', 600, 1345, 3), ('G', 900, 1395, -4), ('U', 1215, 1335, 6)]
TAILLE, GONFLE, TRAIT = 800, 36, 20
POLICE = "'Futura-CondensedMedium'"

def defs_lettres(pre):
    out = []
    for k, (l, x, y, r) in enumerate(LETTRES):
        out.append(f'<text id="{pre}{k}" x="{x}" y="{y}" transform="rotate({r} {x + 170} {y - 300})" font-family={POLICE} font-size="{TAILLE}">{l}</text>')
    return ''.join(out)

def bulles_contour(pre, couleur='#14110E'):
    """Le contour seul : chaque lettre gonflée, son trait caché là où une lettre suivante passe par-dessus."""
    n = len(LETTRES); masques = []; traits = []
    for i in range(n):
        cache = f'<use href="#{pre}{i}" fill="black" stroke="black" stroke-width="{2 * GONFLE}" stroke-linejoin="round"/>'
        cache += ''.join(f'<use href="#{pre}{j}" fill="black" stroke="black" stroke-width="{2 * (GONFLE + TRAIT)}" stroke-linejoin="round"/>' for j in range(i + 1, n))
        masques.append(f'<mask id="{pre}m{i}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="white"/>{cache}</mask>')
        traits.append(f'<use href="#{pre}{i}" fill="{couleur}" stroke="{couleur}" stroke-width="{2 * (GONFLE + TRAIT)}" stroke-linejoin="round" mask="url(#{pre}m{i})"/>')
    return ''.join(masques), ''.join(traits)

def coulures(pts, couleur, ep=7):
    return ''.join(f'<path d="M{x} {y} L{x + 2} {y + l}" stroke="{couleur}" stroke-width="{ep}" stroke-linecap="round" fill="none" opacity="0.9"/>' for x, y, l in pts)

def signature(x, y, mot, couleur, taille=150, rot=-8):
    return (f'<text x="{x}" y="{y}" transform="rotate({rot} {x} {y})" font-family={R} font-size="{taille}" fill="none" stroke="{couleur}" '
            f'stroke-width="12" stroke-linejoin="round" stroke-linecap="round" font-style="italic">{mot}</text>')

def svg(corps, defs=''):
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg"><defs>{defs}</defs>{corps}</svg>'

def variante_A():
    ms, tr = bulles_contour('a')
    b1 = svg(tr + coulures([(330, 1450, 110), (1060, 1462, 70), (1440, 1440, 140)], '#14110E') + signature(1250, 1640, 'mg', '#14110E', 110), defs_lettres('a') + ms)
    b2 = svg(signature(260, 1250, 'mogu', '#1B1714', 170, -6) + coulures([(330, 1270, 60)], '#1B1714', 6))
    return [face('b1', b1), face('b2', b2)]

def variante_B():
    d = defs_lettres('b') + ('<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1" gradientUnits="objectBoundingBox">'
                             '<stop offset="0" stop-color="#FFB13B"/><stop offset="0.55" stop-color="#FF5E7E"/><stop offset="1" stop-color="#C2338F"/></linearGradient>')
    corps = []
    for k in range(len(LETTRES)):          # chaque lettre : son relief, son contour, son remplissage (la suivante passe dessus)
        corps.append(f'<use href="#b{k}" transform="translate(26 30)" fill="#1C2A5C" stroke="#1C2A5C" stroke-width="{2 * (GONFLE + TRAIT)}" stroke-linejoin="round"/>')
        corps.append(f'<use href="#b{k}" fill="#111" stroke="#111" stroke-width="{2 * (GONFLE + TRAIT)}" stroke-linejoin="round"/>')
        corps.append(f'<use href="#b{k}" fill="url(#bg)" stroke="url(#bg)" stroke-width="{2 * GONFLE}" stroke-linejoin="round"/>')
        corps.append(f'<use href="#b{k}" fill="none" stroke="#7A1E55" stroke-width="8" stroke-linejoin="round" opacity="0.7"/>')
    for x, y in ((230, 1050), (660, 1020), (1010, 1060), (1350, 1030)):   # les reflets
        corps.append(f'<path d="M{x} {y} q 40 -30 90 -20" stroke="white" stroke-width="16" stroke-linecap="round" fill="none"/><circle cx="{x + 120}" cy="{y - 14}" r="9" fill="white"/>')
    b1 = svg(''.join(corps) + coulures([(400, 1460, 110), (1090, 1470, 70)], '#C2338F', 9) + signature(1250, 1660, 'mg', '#111', 110), d)
    affiche = (f'<div style="position:absolute;left:520px;top:880px;width:594px;height:840px;background:#F7F5EE;transform:rotate(-1.5deg);box-shadow:0 0 0 1px #ddd">'
               f'<div style="margin:60px 50px 0;font-family:{D};font-size:120px;color:#1D3F8F;line-height:1">FOR RENT</div>'
               f'<div style="margin:24px 50px 0;font-family:{D};font-size:46px;color:#222;letter-spacing:2px">TENANT WANTED · 1F</div>'
               f'<div style="margin:50px 50px 0;width:494px;height:4px;background:#1D3F8F"></div>'
               f'<div style="margin:40px 50px 0;font-family:{D};font-size:50px;color:#222;line-height:1.35;white-space:nowrap">Shop · 42 m²<br>Hakoniwa Sta. · 1 min</div>'
               f'<div style="position:absolute;left:50px;bottom:60px;font-family:{D};font-size:44px;color:#1D3F8F">Hakoniwa Realty<br><span style="font-size:52px">03-0000-4721</span></div></div>')
    scotch = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:150px;height:46px;background:rgba(235,225,190,0.75);transform:rotate({r}deg)"></div>'
                     for x, y, r in ((470, 870, -40), (1050, 860, 38), (470, 1690, 40), (1050, 1700, -38)))
    autocollants = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{c};border-radius:{br};transform:rotate({r}deg);'
                           f'font-family:{D};font-size:{fs}px;color:{tc};display:flex;align-items:center;justify-content:center">{t}</div>'
                           for x, y, w, h, c, br, r, fs, tc, t in (
                               (230, 1240, 160, 160, '#F2D23A', '50%', 0, 46, '#111', 'mg'),
                               (300, 1460, 220, 90, '#E8E8E8', '8px', -7, 40, '#C23', 'NO PARKING'),
                               (1290, 1300, 190, 120, '#111', '6px', 9, 54, '#7CF', 'Kumo'),
                               (1330, 1500, 130, 130, '#D84B8B', '50%', 0, 40, '#fff', '★')))
    b2 = svg(signature(1180, 640, 'mogu', '#1B1714', 140, -5)).replace('<svg ', '<svg style="position:absolute;left:0;top:0" ')
    return [face('b1', b1), face('b2', b2 + affiche + scotch + autocollants)]

def scene_C():
    """La peinture continue des deux travées (3 580 × 2 540), le poteau du milieu compris."""
    L = 2 * W + POTEAU
    vagues = ''.join(f'<path d="M0 {y} ' + ''.join(f'q {60} {-a} {120} 0 t {120} 0 ' for _ in range(L // 240 + 1)) + f'" stroke="{c}" stroke-width="{ep}" fill="none"/>'
                     for y, a, c, ep in ((1780, 18, '#9ED3E0', 10), (1900, 22, '#7BBBD0', 12), (2040, 26, '#5DA0BE', 14), (2200, 30, '#4A86A8', 16)))
    pont = ''.join(f'<rect x="{x}" y="1500" width="40" height="300" fill="#3D2A3A"/>' for x in range(1500, 3300, 260))
    train = (f'<rect x="1880" y="1385" width="820" height="100" rx="40" fill="#F4EBDD"/><rect x="1880" y="1455" width="820" height="18" fill="#2E8B6E"/>'
             + ''.join(f'<rect x="{x}" y="1405" width="70" height="38" rx="6" fill="#3D2A3A"/>' for x in range(1930, 2650, 110)))
    return f'''<svg width="{L}" height="{H}" viewBox="0 0 {L} {H}" xmlns="http://www.w3.org/2000/svg">
      <defs><linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6E7C8"/><stop offset="0.45" stop-color="#F7B77A"/><stop offset="0.75" stop-color="#EE7F68"/></linearGradient>
      <linearGradient id="mer" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C9E4E8"/><stop offset="1" stop-color="#3E7FA3"/></linearGradient></defs>
      <rect width="{L}" height="{H}" fill="url(#ciel)"/>
      <circle cx="{L * 0.30:.0f}" cy="1560" r="330" fill="#FFF1C9" opacity="0.95"/>
      <path d="M0 1560 Q 500 1380 1000 1520 T 2100 1500 T 3580 1470 V 1700 H 0 Z" fill="#B8697A"/>
      <rect x="0" y="1700" width="{L}" height="840" fill="url(#mer)"/>
      {vagues}
      <rect x="1400" y="1485" width="2180" height="30" fill="#3D2A3A"/>{pont}{train}
      <path d="M150 700 q 40 -40 80 0 q 40 -40 80 0" stroke="#7A3B3B" stroke-width="12" fill="none"/>
      <path d="M520 860 q 30 -30 60 0 q 30 -30 60 0" stroke="#7A3B3B" stroke-width="10" fill="none"/>
      <text x="{W / 2:.0f}" y="420" text-anchor="middle" font-family={F} font-weight="700" font-size="250" fill="#7A2E1F" letter-spacing="8">Mori</text>
      <text x="{W + POTEAU + W / 2:.0f}" y="420" text-anchor="middle" font-family={F} font-weight="700" font-size="250" fill="#7A2E1F" letter-spacing="8">Hardware</text>
      <text x="{W / 2:.0f}" y="560" text-anchor="middle" font-family={D} font-size="100" fill="#7A2E1F" letter-spacing="20">TOOLS · KEYS</text>
      <text x="{W + POTEAU + W / 2:.0f}" y="560" text-anchor="middle" font-family={D} font-size="100" fill="#7A2E1F" letter-spacing="20">PAINT · SINCE 1962</text>
      <text x="{L - 120}" y="2440" text-anchor="end" font-family={D} font-size="80" fill="#F6E7C8" letter-spacing="6">CLOSED ON SUNDAYS · OPEN 9–19</text>
      <text x="180" y="2380" transform="rotate(-6 180 2380)" font-family={R} font-size="130" font-style="italic" fill="none" stroke="#1B1714" stroke-width="11" stroke-linejoin="round">mogu</text>
    </svg>'''

def variante_C():
    s = scene_C()
    return [face('b1', f'<div style="position:absolute;left:0;top:0">{s}</div>'),
            face('b2', f'<div style="position:absolute;left:-{W + POTEAU}px;top:0">{s}</div>')]

GEN = dict(A=variante_A, B=variante_B, C=variante_C)
for v in VARS:
    out = RACINE / 'ville/textures/rideau' / v; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;display:flex;gap:20px;width:max-content}</style></head><body>'
            + ''.join(GEN[v]()) + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '1'], check=True)
