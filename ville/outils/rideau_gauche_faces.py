# Les peintures de la travée du rideau de fer de l'immeuble de gauche (scène 1), dessinées en HTML et exportées en PNG, 1 px = 1 mm :
# l'image couvre la travée entière (2,70 × 2,54 m), posée sur les lames sous la crasse. Les noms sont inventés.
#   A  comme la référence : un throw-up rouge (MURA), passé, dont le commerçant a repeint la moitié gauche au rouleau, d'un gris qui
#      ne colle pas tout à fait ; il n'en reste, dans l'image de la référence, que les traits rouges du bout droit. Sans coulures.
#   B  le rideau peint d'un marchand de vélos (Kawase Cycle) : le bandeau vert, le nom, un vélo au trait, les services, le
#      téléphone, le jour de fermeture ; usé par le soleil.
#   C  le rideau à grille de tubes n'a pas de peinture.
# Écrit ville/textures/rideau/gauche_<variante>/b1.png (avec faces.html), par ville/outils/faces.mjs (data-transparent).
# usage : python3 ville/outils/rideau_gauche_faces.py
# Retenu le 08/12 : A, le throw-up rouge repeint à moitié (la peinture de B reste dans le kit).
import random, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tags as tg

RACINE = Path(__file__).resolve().parents[2]
W, H = 2700, 2540
F = "'Futura'"

def face(corps):
    return f'<div data-face="b1" data-transparent style="position:relative;width:{W}px;height:{H}px;overflow:hidden;flex:none">{corps}</div>'

def svg(corps, defs=''):
    return f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0"><defs>{defs}</defs>{corps}</svg>'

def rainures(pre, force=0.3):
    """Les joints entre les lames (pas de 75 mm, depuis le bas) : la bombe y dépose un peu moins."""
    lignes = ''.join(f'<rect x="0" y="{H - 2.5 - 75 * k - 4:.1f}" width="{W}" height="8" fill="black" opacity="{force}"/>' for k in range(34))
    return (f'<filter id="{pre}rf"><feGaussianBlur stdDeviation="2.5"/></filter>'
            f'<mask id="{pre}rain" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="white"/>'
            f'<g filter="url(#{pre}rf)">{lignes}</g></mask>')

def buff(id_, x0, x1, y0, y1, couleur, graine, rouleau=230):
    """Un repeint au rouleau : des passes verticales qui se chevauchent, chacune un peu plus ou moins chargée (comme dans
    rideau_faces.py)."""
    rnd = random.Random(graine); passes = []; x = x0
    while x < x1:
        w = min(rouleau, x1 - x + 40)
        a, b = y0 + rnd.uniform(-45, 45), y1 + rnd.uniform(-45, 45)
        k = rnd.uniform(0.94, 1.06); r, g, b_ = (int(couleur[i:i + 2], 16) for i in (1, 3, 5))
        teinte = '#%02X%02X%02X' % tuple(min(255, round(c * k)) for c in (r, g, b_))
        passes.append(f'<rect x="{x:.0f}" y="{a:.0f}" width="{w:.0f}" height="{b - a:.0f}" rx="18" fill="{teinte}"/>')
        x += rouleau - rnd.uniform(30, 70)
    return (f'<filter id="{id_}" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="{graine}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="10" xChannelSelector="R" yChannelSelector="G" result="d"/>'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.09 0.05" numOctaves="2" seed="{graine + 3}" result="r"/>'
            f'<feColorMatrix in="r" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0.2 0 0 0 0.93" result="rm"/>'
            f'<feComposite in="d" in2="rm" operator="in"/></filter>',
            f'<g filter="url(#{id_})">{"".join(passes)}</g>')

def variante_A():
    # mesuré sur la référence : les traits rouges du bout droit sont à 2,14 et 1,52 m au-dessus du trottoir, soit ici y ≈ 460 et
    # 1 080 ; le haut de la travée (2,60 m) est en y = 0. Le mot finit à 2,62 m du bord gauche, dans la partie que l'image montre.
    u = 450
    d, rempl, cont, T = tg.throwup('ga', 'MURA', 1230, 550, u, 0.3, 0.05, 0.55, [(0.02, -3, 1.0), (-0.04, 2, 1.03), (0.03, -2, 1.0), (-0.02, 4, 1.02)],
                                  fond='#B8B2A8', ligne='#B3262B', reflets=False)
    fb, rouleau = buff('gab', 1080, 2090, 360, 1220, '#5C6169', 23)
    defs = (d + fb + tg.f_bombe('gan', W, H, net=1.4, halo=8, halo_a=0.3, gouttes=0.8, dep=6, graine=8)
            + tg.f_usure('gau', W, H, graine=51, fond=0.25, contraste=0.85, grain=0.5) + rainures('ga', 0.3))
    corps = (f'<g mask="url(#garain)"><g filter="url(#gau)" opacity="0.48"><g filter="url(#gan)">'
             f'<g opacity="0.18">{rempl}</g>{cont}</g></g>{rouleau}</g>')
    return face(svg(corps, defs))

VELO = ('<g fill="none" stroke="{c}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="0" cy="260" r="200"/><circle cx="640" cy="260" r="200"/>'
        '<path d="M0 260 L210 -60 L520 -60 L640 260 M210 -60 L330 260 L520 -60 M150 -150 H290 M480 -150 L520 -60 M330 260 L300 300"/>'
        '<path d="M440 -160 Q 500 -190 560 -150"/></g>')

def variante_B():
    VERT, CREME, ROUGE = '#1E4D3A', '#ECE6D6', '#B8322E'
    corps = (f'<rect width="{W}" height="{H}" fill="{CREME}"/>'
             f'<rect width="{W}" height="300" fill="{VERT}"/><rect y="300" width="{W}" height="18" fill="{ROUGE}"/>'
             f'<text x="{W / 2}" y="215" text-anchor="middle" font-family="Futura" font-weight="700" font-size="190" letter-spacing="14" fill="{CREME}">KAWASE CYCLE</text>'
             f'<g transform="translate(1030 720) scale(1.0)">{VELO.format(c=VERT)}</g>'
             f'<text x="{W / 2}" y="1420" text-anchor="middle" font-family="Futura" font-weight="500" font-size="110" fill="{VERT}">Repairs  ·  Rentals  ·  Parts</text>'
             f'<text x="{W / 2}" y="1640" text-anchor="middle" font-family="Futura" font-weight="700" font-size="150" fill="{ROUGE}">03-1192-4721</text>'
             f'<text x="{W / 2}" y="1830" text-anchor="middle" font-family="Futura" font-weight="500" font-size="88" fill="{VERT}">Open 9:00 – 19:00  ·  Closed on Wednesdays</text>'
             f'<text x="{W / 2}" y="2000" text-anchor="middle" font-family="Futura" font-style="italic" font-size="70" fill="{VERT}">since 1971, by Hakoniwa station</text>'
             f'<rect y="{H - 160}" width="{W}" height="160" fill="{VERT}"/>')
    defs = tg.f_usure('gbu', W, H, graine=61, fond=0.97, contraste=0.25, grain=0.3) + rainures('gb', 0.22)
    return face(svg(f'<g mask="url(#gbrain)"><g filter="url(#gbu)">{corps}</g></g>', defs))

for v, gen in (('A', variante_A), ('B', variante_B)):
    out = RACINE / 'ville/textures/rideau' / f'gauche_{v}'; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;display:flex;gap:20px;width:max-content}</style></head><body>'
            + gen() + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '1'], check=True)
