# Le graffiti en bulles du mur de l'immeuble de gauche (scène 1), sous les boîtiers : dessiné en SVG, exporté en PNG à fond
# transparent, 1 px = 1 mm, posé sur le mur comme une décalcomanie (x −4,72 à −3,54, z 0,80 à 1,86).
# Relevé trait par trait sur la référence (une image de 736 × 345 où il fait 57 × 51 px) : le contour des lettres, gris-noir à
# gauche, d'un rouge violacé sur la droite ; le petit tag rouge dessous, à droite. Les traits sont tracés sur une image filtrée
# (le fond lissé retiré), à 16 px par pixel de la référence, puis projetés sur le mur (à 12 m : 1 px = 19,6 mm). Sans coulures.
#   A  comme la référence : passé, à moitié parti avec la pluie et le soleil.
#   B  le même throw-up refait à neuf : rempli de blanc cassé, le contour noir franc, le rouge vif, le tag repassé.
#   C  repeint par la ville : une plaque grise au rouleau, d'un gris qui ne colle pas au mur ; le graffiti en fantôme dessous,
#      le tag rouge qui dépasse en bas.
# Écrit ville/textures/graffiti/<variante>/mur.png (avec faces.html), par ville/outils/faces.mjs (data-transparent).
# usage : python3 ville/outils/graffiti_faces.py
import random, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import tags as tg

RACINE = Path(__file__).resolve().parents[2]
X0, X1, Z0, Z1 = -4.72, -3.54, 0.80, 1.86                  # le cadre sur le mur (m)
W, H = round((X1 - X0) * 1000), round((Z1 - Z0) * 1000)
K = 12.0 / 613.3                                           # la référence : 1 px à 12 m

def mur(u, v):
    """Un point du relevé (16 px par px de la référence, origine px 112, py 136) → le cadre, en mm."""
    px, py = 112 + u / 16, 136 + v / 16
    x, z = (px - 354) * K, 1.15 + (172.5 - py) * K
    return ((x - X0) * 1000, (Z1 - z) * 1000)

# les traits, relevés sur la référence
TRAITS = {
    'T1': [(175, 140), (150, 170), (130, 220), (122, 280), (120, 340), (122, 400), (150, 425), (178, 450), (186, 485), (175, 512), (150, 520), (135, 505)],
    'T2': [(175, 140), (205, 130), (245, 130), (262, 135), (290, 138), (330, 135), (350, 135)],
    'T3': [(250, 140), (262, 190), (278, 240), (290, 290), (298, 340)],
    'T4': [(345, 135), (350, 170), (356, 205)],
    'T5': [(122, 400), (90, 420), (62, 450), (48, 490), (55, 535), (72, 570), (85, 600), (80, 630)],
    'T6': [(85, 600), (130, 600), (190, 598), (245, 585), (285, 560), (310, 530), (322, 520), (345, 535), (380, 545), (410, 560), (450, 575), (480, 585)],
    'T7': [(150, 680), (155, 720), (175, 760), (220, 775), (280, 775), (322, 760), (345, 725), (350, 690)],
    'T8': [(350, 690), (390, 700), (425, 690)],
    'T9': [(465, 700), (480, 720), (520, 735), (580, 740), (620, 725), (640, 690), (645, 650)],
    'T14': [(775, 468), (740, 450), (700, 430), (660, 410), (645, 390), (650, 350), (660, 300), (675, 250), (690, 200), (700, 150), (705, 110),
            (690, 80), (660, 50), (630, 35), (600, 30), (560, 30), (520, 30)],
    'T16': [(370, 105), (410, 100), (460, 98)],
    'T20': [(500, 497), (545, 492)],
    'T21': [(395, 300), (420, 285), (455, 265)],
    'T18': [(690, 680), (730, 680)],
    'T22': [(350, 135), (370, 105)],                         # les bouts qui ferment le haut, le long du joint
    'T23': [(460, 98), (462, 60), (520, 30)],
}
ROUGES = {                                                 # la droite du contour, d'un rouge violacé
    'T11': [(555, 525), (580, 555), (610, 585), (650, 605), (700, 612), (750, 612), (800, 610)],
    'T12': [(775, 468), (820, 480), (855, 505), (875, 545), (880, 585), (865, 615), (830, 630), (800, 625)],
    'T13': [(775, 468), (830, 445), (880, 425), (915, 395), (940, 340), (948, 280), (935, 220), (900, 180), (850, 155), (800, 150), (760, 150), (725, 160)],
}
# l'intérieur des bulles (remplies d'un blanc passé, à peine plus clair que le mur dans la référence) : chaque bulle suit les traits
# qui la bordent ; là où la référence n'en montre pas, quelques points la ferment.
def _bulles():
    T, R = TRAITS, ROUGES
    inv = lambda P: P[::-1]
    return [
        T['T1'][:6] + T['T5'][1:7] + T['T6'] + [(455, 500), (458, 300)] + inv(T['T16']) + inv(T['T2'])[:-1],                   # la lettre de gauche, jusqu'au joint
        T['T6'] + [(445, 640), (425, 690)] + inv(T['T8'])[1:] + inv(T['T7'])[1:] + [(80, 630)],                                     # le bas à gauche
        T['T9'] + [(650, 605)] + inv(R['T11'][:4])[1:] + [(500, 560)],                                                              # le bas au milieu
        R['T12'] + inv(R['T11'])[1:] + [(600, 470)] + inv(T['T14'][:4]),                                                            # la bulle du milieu, à droite
        R['T13'] + inv(T['T14'][:10])[:-1],                                                                                        # la grande bulle du haut, à droite
        [(462, 60)] + inv(T['T14'])[:14] + [(600, 470), (555, 525), (500, 560), (470, 585), (455, 500), (458, 300), (462, 150)],         # la lettre du milieu
    ]
BULLES = _bulles()
# l'épaisseur et la force de chaque trait, comme dans la référence : le bas franc et épais, le haut fin et passé
FORTS, FINS = ('T5', 'T6', 'T7', 'T8', 'T9', 'T11', 'T12'), ('T2', 'T3', 'T4', 'T16', 'T20', 'T21', 'T18', 'T22', 'T23')
TAG = [[(665, 830), (670, 760), (690, 745), (705, 770), (710, 830)], [(710, 790), (718, 760), (735, 748), (750, 770), (752, 830)],
       [(775, 720), (790, 780), (800, 840)]]

def chemins(traits, couleur, ep, extra=''):
    return ''.join(f'<path d="{tg.courbe([mur(u, v) for u, v in P])}" stroke="{couleur}" stroke-width="{ep}" stroke-linecap="round" '
                   f'stroke-linejoin="round" fill="none"{extra}/>' for P in traits)

def face(corps):
    return (f'<div data-face="mur" data-transparent style="position:relative;width:{W}px;height:{H}px;overflow:hidden;flex:none">'
            f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="position:absolute;left:0;top:0">{corps}</svg></div>')

NOIR, VIOLET, ROUGE = '#1C1F26', '#8A2450', '#C42A58'

def contour(noir=NOIR, violet=VIOLET, k=1.0):
    out = ''
    for nom, P in list(TRAITS.items()) + list(ROUGES.items()):
        ep, op = (38, 0.95) if nom in FORTS else ((22, 0.6) if nom in FINS else (30, 0.8))
        out += chemins([P], violet if nom in ROUGES else noir, ep * k, f' opacity="{op if k == 1.0 else 1}"')
    return out

def bulles(couleur):
    return ''.join(f'<path d="{tg.courbe([mur(u, v) for u, v in P], ferme=True)}" fill="{couleur}"/>' for P in BULLES)

def variante_A():
    defs = (tg.f_bombe('gb', W, H, net=2.0, halo=9, halo_a=0.3, gouttes=0.6, dep=7, graine=4)
            + tg.f_bombe('gt', W, H, net=1.4, halo=6, halo_a=0.25, gouttes=0.4, dep=5, graine=9)
            + tg.f_usure('gu', W, H, graine=13, fond=0.15, contraste=0.9, grain=0.4))
    return face(f'<defs>{defs}</defs><g filter="url(#gu)" opacity="0.66"><g opacity="0.22">{bulles("#E4E3DE")}</g><g filter="url(#gb)">{contour()}</g>'
                f'<g filter="url(#gt)" opacity="0.8">{chemins(TAG, ROUGE, 20)}</g></g>')

def variante_B():
    defs = (tg.f_bombe('gb', W, H, net=1.6, halo=8, halo_a=0.3, gouttes=0.7, dep=6, graine=4)
            + tg.f_bombe('gr', W, H, net=4.0, halo=14, halo_a=0.25, gouttes=0.3, dep=10, graine=6)
            + tg.f_bombe('gt', W, H, net=1.2, halo=5, halo_a=0.25, gouttes=0.4, dep=4, graine=9)
            + tg.f_usure('gu', W, H, graine=17, fond=0.75, contraste=0.4, grain=0.75))
    # le remplissage : les bulles en blanc cassé à la bombe, sous le contour
    return face(f'<defs>{defs}</defs><g filter="url(#gu)"><g filter="url(#gr)" opacity="0.92">{bulles("#E9E6DE")}</g>'
                f'<g filter="url(#gb)">{contour("#101114", "#7A1E3C", 1.05)}'
                f'{chemins(ROUGES.values(), "#C8304E", 12, " transform=\"translate(14 10)\"")}</g>'
                f'<g filter="url(#gt)">{chemins(TAG, "#D22E4E", 16)}</g></g>')

def variante_C():
    rnd = random.Random(21); passes = []; x = 20
    while x < W - 120:                                       # la plaque grise au rouleau, des passes verticales
        w = min(240, W - 120 - x + 40); a, b = 30 + rnd.uniform(-30, 30), 880 + rnd.uniform(-35, 35)
        k = rnd.uniform(0.95, 1.05); c = tuple(min(255, round(v * k)) for v in (0x8E, 0x92, 0x99))
        passes.append(f'<rect x="{x:.0f}" y="{a:.0f}" width="{w:.0f}" height="{b - a:.0f}" rx="5" fill="#%02X%02X%02X"/>' % c)
        x += 240 - rnd.uniform(30, 70)
    defs = (tg.f_bombe('gb', W, H, net=2.0, halo=9, halo_a=0.3, gouttes=0.6, dep=7, graine=4)
            + tg.f_bombe('gt', W, H, net=1.4, halo=6, halo_a=0.25, gouttes=0.4, dep=5, graine=9)
            + tg.f_usure('gu', W, H, graine=13, fond=0.15, contraste=0.9, grain=0.4)
            + f'<filter id="gp" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
              f'<feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="21" result="n"/>'
              f'<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/>'
              f'<feTurbulence type="fractalNoise" baseFrequency="0.08 0.04" numOctaves="2" seed="24" result="r"/>'
              f'<feColorMatrix in="r" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0.18 0 0 0 0.9" result="rm"/>'
              f'<feComposite in="d" in2="rm" operator="in"/></filter>')
    return face(f'<defs>{defs}</defs><g filter="url(#gu)" opacity="0.66"><g opacity="0.22">{bulles("#E4E3DE")}</g><g filter="url(#gb)">{contour()}</g></g>'
                f'<g filter="url(#gp)" opacity="0.93">{"".join(passes)}</g>'
                f'<g filter="url(#gu)" opacity="0.62"><g filter="url(#gt)" opacity="0.8">{chemins(TAG, ROUGE, 20)}</g></g>')

for v, gen in (('A', variante_A), ('B', variante_B), ('C', variante_C)):
    out = RACINE / 'ville/textures/graffiti' / v; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;display:flex;gap:20px;width:max-content}</style></head><body>'
            + gen() + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '1'], check=True)
