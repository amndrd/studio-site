# Les faces imprimées du distributeur de gauche (scène 1), dessinées en HTML et exportées en PNG (1 px = 1 mm, ×2). Les marques,
# les noms et les prix sont inventés, en anglais (comme les panneaux de la station, dont A reprend le style : DIN, brun-noir, crème,
# ambre, la pastille H07 de la ligne Hotaru).
#   A  l'automate du métro : le fronton (sur la tôle grise : billets, recharge de carte), l'écran, le mode d'emploi, l'étiquette du flanc.
#   B  le distributeur de boissons (Sorakaze, inventé) : le fond lumineux de la vitrine, la bande des prix, le bandeau, le panneau
#      des paiements, l'habillage du flanc, la poubelle de tri.
#   C  la consigne automatique : le bandeau rouge, le panneau de paiement, les numéros des portes, l'habillage du flanc.
# Écrit ville/textures/distributeur/<variante>/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/distributeur_faces.py
# Retenu le 08/12 : A, l'automate de la gare (les faces de B et C restent dans le kit).
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
D, H, AV = "'DIN Alternate'", "'Helvetica Neue'", "'Avenir Next'"
FOND, CREME, AMBRE, LIGNE, JAUNE = '#15110e', '#EFE3C4', '#F5A62A', '#2E8B6E', '#F2C230'

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def txt(x, y, s, taille, couleur, police=D, poids=700, style=''):
    return ab(x, y, s, f'font-family:{police};font-size:{taille}px;font-weight:{poids};color:{couleur};white-space:nowrap;line-height:1.05;{style}')

def boite(x, y, w, h, style):
    return ab(x, y, '', f'width:{w}px;height:{h}px;{style}')

def pastille(d, fond=LIGNE, anneau=CREME, ep=5):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{fond};border:{ep}px solid {anneau};box-sizing:border-box;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;color:{anneau};font-family:{D};font-weight:700;line-height:0.92">'
            f'<span style="font-size:{d * 0.24:.0f}px">H</span><span style="font-size:{d * 0.36:.0f}px">07</span></div>')

# ── A : l'automate du métro ──
def a_entete(w=790, h=670):
    """Le fronton : la tôle grise elle-même (le fond transparent), le trait clair sous le chapeau (comme dans la référence) ; le texte
    en gris clair à demi transparent, discret de loin (la référence montre un fronton presque uni)."""
    T = 'rgba(228,232,234,0.55)'
    c = boite(0, 106, w, 6, 'background:#B9BEC0')
    c += ab(48, 214, pastille(120), 'opacity:0.7')
    c += txt(196, 222, 'Hakoniwa', 64, T, D, 700)
    c += txt(198, 296, 'HOTARU LINE', 26, 'rgba(245,166,42,0.6)', D, 700, 'letter-spacing:6px')
    c += boite(48, 372, w - 96, 3, 'background:rgba(190,195,198,0.5)')
    c += txt(48, 398, 'TICKETS', 74, T, D, 700, 'letter-spacing:2px')
    c += txt(48, 488, 'IC card charge  ·  Commuter pass', 30, T, D, 700)
    c += txt(48, 544, 'English  ·  中文  ·  한국어', 24, T, H, 500)
    return c

def a_ecran(w=640, h=280):
    c = boite(0, 0, w, h, 'background:#0b1a22')
    c += boite(0, 0, w, 40, 'background:#123340') + txt(16, 8, 'Hakoniwa  ·  Select', 20, '#7FE3CF', D, 700) + txt(w - 120, 8, '14:52', 20, '#7FE3CF', D, 700)
    for k, (t, s) in enumerate((('Tickets', 'from ¥180'), ('IC charge', '¥1,000 – ¥10,000'), ('Commuter pass', 'renew'), ('Transfer', 'Kaigan Line'))):
        x = 16 + (k % 2) * 310; y = 56 + (k // 2) * 98
        c += boite(x, y, 296, 86, 'background:#16404c;border:2px solid #2fb79c;border-radius:6px')
        c += txt(x + 16, y + 14, t, 28, '#BFF5E8', D, 700) + txt(x + 16, y + 52, s, 18, '#6FC9B5', D, 700)
    c += boite(16, 258, w - 32, 6, 'background:#2fb79c;opacity:0.6')
    return c

def a_mode(w=320, h=240):
    c = boite(0, 0, w, h, 'background:#F2F1EC;border-radius:6px')
    c += boite(0, 0, w, 44, f'background:{FOND}') + txt(14, 10, 'HOW TO BUY', 24, CREME, D, 700)
    for k, s in enumerate(('1  Touch the screen', '2  Insert coins, bills or card', '3  Take your ticket and change')):
        c += txt(14, 62 + k * 42, s, 20, '#222', H, 600)
    c += txt(14, 196, 'Help: press the call button', 16, '#666', H, 500)
    return c

def a_cote(w=260, h=420):
    c = boite(0, 0, w, h, 'background:#F2F1EC;border-radius:6px')
    c += ab(20, 20, pastille(70)) + txt(104, 30, 'No. 3', 44, '#222', D, 700)
    c += txt(20, 120, 'Ticket vending', 24, '#333', D, 700) + txt(20, 152, 'machine', 24, '#333', D, 700)
    c += boite(20, 200, w - 40, 2, 'background:#bbb')
    c += txt(20, 220, 'Out of order?', 20, '#444', H, 600) + txt(20, 250, 'Call the station office', 18, '#444', H, 500)
    c += txt(20, 282, '03-1192-0700', 28, '#222', D, 700)
    c += boite(20, 340, w - 40, 56, f'background:{JAUNE};border-radius:4px') + txt(34, 354, 'Do not insert foreign coins', 16, '#111', H, 700)
    return c

# ── B : le distributeur de boissons Sorakaze ──
BLEU, CIEL = '#1C6FB8', '#7EC8F0'
def b_vitrine(w=760, h=700):
    c = boite(0, 0, w, h, f'background:linear-gradient(180deg,#F5FBFF 0%,#DDF0FB 60%,#C3E4F7 100%)')
    for k in range(3):
        c += boite(0, 26 + k * 232, w, 2, 'background:rgba(28,111,184,0.18)')
    c += txt(18, h - 40, 'SORAKAZE', 22, 'rgba(28,111,184,0.35)', AV, 700, 'letter-spacing:6px')
    return c

def b_prix(w=760, h=34):
    c = boite(0, 0, w, h, 'background:#0E2238')
    for k, p in enumerate(('130', '130', '160', '110', '150', '200')):
        x = 10 + k * 125
        c += boite(x, 5, 104, 24, 'background:#081422;border-radius:3px') + txt(x + 30, 6, '¥' + p, 20, '#FF5A3C', D, 700)
    return c

def b_entete(w=830, h=90):
    c = boite(0, 0, w, h, f'background:linear-gradient(90deg,{BLEU},#2B8BD6)')
    c += txt(26, 16, 'SORAKAZE', 52, '#FFFFFF', AV, 700, 'letter-spacing:8px')
    c += txt(w - 290, 34, 'cold drinks · 24h', 26, '#DDF0FB', AV, 600)
    return c

def b_panneau(w=830, h=330):
    c = boite(0, 0, w, h, 'background:#E9EEF2')
    c += boite(0, 0, w, 8, f'background:{BLEU}')
    c += boite(30, 34, 180, 70, 'background:#0a0a0a;border-radius:4px') + txt(48, 46, '  0', 44, '#FF5A3C', D, 700)
    c += txt(240, 38, 'COINS', 18, '#333', D, 700) + txt(240, 62, '10 50 100 500', 16, '#555', D, 700)
    c += txt(430, 38, 'BILLS', 18, '#333', D, 700) + txt(430, 62, '¥1,000 only', 16, '#555', D, 700)
    c += boite(610, 26, 190, 92, f'background:{BLEU};border-radius:10px') + txt(632, 44, 'IC', 40, '#fff', D, 700) + txt(690, 56, 'touch here', 18, '#DDF0FB', D, 700)
    c += txt(30, 150, 'Change', 18, '#333', D, 700) + txt(30, 176, 'return', 18, '#333', D, 700)
    c += boite(30, 228, w - 60, 2, 'background:#b9c4cc')
    c += txt(30, 248, 'Please recycle bottles and cans in the box beside the machine', 18, '#333', H, 600)
    c += txt(30, 280, 'Sorakaze Vending · machine 4-27 · 0120-27-4400', 16, '#666', H, 500)
    return c

def b_cote(w=600, h=1830):
    c = boite(0, 0, w, h, f'background:linear-gradient(180deg,#FFFFFF 0%,#EAF6FD 55%,{CIEL} 100%)')
    c += ab(-120, 940, '<svg width="840" height="900" viewBox="0 0 100 110"><path d="M50 4 C70 34 86 52 86 72 A36 36 0 0 1 14 72 C14 52 30 34 50 4 Z" '
            f'fill="{BLEU}" opacity="0.9"/><path d="M36 70 A16 16 0 0 0 52 88" stroke="#fff" stroke-width="5" fill="none" opacity="0.8"/></svg>')
    c += ab(80, 120, f'<div style="font-family:{AV};font-weight:700;font-size:118px;color:{BLEU};letter-spacing:10px;writing-mode:vertical-rl;line-height:1">SORAKAZE</div>')
    c += txt(260, 160, 'pure water', 44, BLEU, AV, 500) + txt(260, 220, 'green tea', 44, BLEU, AV, 500) + txt(260, 280, 'sports drink', 44, BLEU, AV, 500)
    return c

def b_poubelle(w=320, h=300):
    c = boite(0, 0, w, h, 'background:#F3F5F6')
    c += boite(0, 0, w, 56, f'background:{BLEU}') + txt(18, 12, 'RECYCLE', 32, '#fff', AV, 700, 'letter-spacing:3px')
    c += txt(24, 210, 'Bottles  ·  Cans', 24, '#234', AV, 600) + txt(24, 250, 'only, please', 20, '#456', AV, 500)
    return c

# ── C : la consigne automatique ──
ROUGE = '#C8281E'
def c_entete(w=930, h=160):
    c = boite(0, 0, w, h, f'background:{ROUGE}')
    c += boite(24, 24, 112, 112, 'background:#fff;border-radius:56px') + txt(48, 40, '¥', 76, ROUGE, D, 700)
    c += txt(160, 26, 'COIN LOCKERS', 76, '#fff', D, 700, 'letter-spacing:2px')
    c += txt(164, 112, '¥400 – ¥700 / day  ·  IC cards OK  ·  24h', 26, '#FFE3DE', D, 700)
    return c

def c_panneau(w=390, h=670):
    c = boite(0, 0, w, h, 'background:#D9DDE0')
    c += boite(0, 0, w, 50, f'background:{ROUGE}') + txt(16, 12, 'PAY HERE', 28, '#fff', D, 700)
    c += boite(25, 150, 340, 230, 'background:#0b1622;border-radius:4px')
    c += txt(42, 166, 'Choose a locker', 22, '#9EE6FF', D, 700)
    for k in range(6):
        x = 42 + (k % 3) * 104; y = 206 + (k // 3) * 80
        c += boite(x, y, 92, 66, 'background:#1d3a52;border:2px solid #4fb9e6;border-radius:4px') + txt(x + 22, y + 18, str(101 + k), 26, '#D8F4FF', D, 700)
    c += txt(25, 404, 'Coins', 18, '#333', D, 700) + txt(150, 404, 'Bills', 18, '#333', D, 700) + txt(272, 404, 'IC', 18, '#333', D, 700)
    c += txt(25, 600, 'Max 3 days · Lockers emptied after', 15, '#444', H, 600) + txt(25, 624, 'Hakoniwa Lockers · 0120-80-6060', 15, '#444', H, 600)
    return c

def c_numeros(n=10, w=60, h=36):
    """Les plaques des numéros, côte à côte (une par porte)."""
    c = boite(0, 0, n * w, h, 'background:#fff')
    for k in range(n):
        c += boite(k * w + 2, 2, w - 4, h - 4, 'background:#fff;border:2px solid #222;border-radius:3px;box-sizing:border-box')
        c += ab(k * w, 4, str(101 + k), f'width:{w}px;text-align:center;font-family:{D};font-weight:700;font-size:24px;color:#111;line-height:1.1')
    return c

def c_cote(w=520, h=1950):
    c = boite(0, 0, w, h, 'background:#8E95AA')
    c += boite(0, 120, w, 160, f'background:{ROUGE}') + txt(30, 150, 'LOCKERS', 92, '#fff', D, 700, 'letter-spacing:4px')
    c += txt(30, 330, 'Small ¥400', 40, '#222', D, 700) + txt(30, 390, 'Medium ¥500', 40, '#222', D, 700) + txt(30, 450, 'Large ¥700', 40, '#222', D, 700)
    return c

faces = {
    'A': [('entete', 790, 670, a_entete()), ('ecran', 640, 280, a_ecran()), ('mode', 320, 240, a_mode()), ('cote', 260, 420, a_cote())],
    'B': [('vitrine', 760, 700, b_vitrine()), ('prix', 760, 34, b_prix()), ('entete', 830, 90, b_entete()), ('panneau', 830, 330, b_panneau()),
          ('cote', 600, 1830, b_cote()), ('poubelle', 320, 300, b_poubelle())],
    'C': [('entete', 930, 160, c_entete()), ('panneau', 390, 670, c_panneau()), ('numeros', 600, 36, c_numeros()), ('cote', 520, 1950, c_cote())],
}

TRANSPARENTES = {('A', 'entete')}                                  # imprimées sur la tôle : le fond reste transparent

for v, fs in faces.items():
    transp = lambda n: ' data-transparent' if (v, n) in TRANSPARENTES else ''
    corps = ''.join(f'<div data-face="{n}"{transp(n)} class="face" style="width:{w}px;height:{h}px">{c}</div>' for n, w, h, c in fs)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;display:flex;gap:20px;align-items:flex-start}'
            '.face{position:relative;overflow:hidden;flex:none}</style></head><body>' + corps + '</body></html>')
    out = RACINE / 'ville/textures/distributeur' / v; out.mkdir(parents=True, exist_ok=True)
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
