# Les faces des panneaux et des affiches de la descente (scène 1, derrière les portiques), dans le style A des panneaux de la
# station (retenu le 07/12 : un fond brun-noir, un texte crème, des flèches ambre, la sortie en jaune, la ligne Hotaru en vert).
# 1 px = 1 mm (exportées ×2). Les noms sont inventés (la station Hakoniwa H07, la ligne Hotaru, les quais 1 et 2).
#   quais      le panneau du bas de l'escalier, sur le mur du fond : la ligne, les quais, la flèche vers le couloir de droite ;
#   remonter   le panneau suspendu tourné vers le bas de l'escalier : la sortie 4, pour qui remonte ;
#   affiche_*  trois affiches B1 (728 × 1030 mm) dans leurs cadres, sur le mur de gauche : le marché de nuit du parc, la semaine
#              de la bibliothèque, l'affiche des bonnes manières de la ligne (ne pas courir dans l'escalier).
# Écrit ville/textures/descente/A/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/descente_faces.py
import subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]

# (les mêmes petites fonctions que panneaux_faces.py, qu'on n'importe pas : il génère ses faces à l'import)
def fl(sens, s, c):
    rot = {'d': 0, 'b': 90, 'g': 180, 'h': 270}[sens]
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100" style="transform:rotate({rot}deg);display:block;flex:none">'
            f'<path d="M8 40 H58 V16 L94 50 L58 84 V60 H8 Z" fill="{c}"/></svg>')

def pastille(l, n, d, fond, anneau, texte, ep, police):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{fond};border:{ep}px solid {anneau};box-sizing:border-box;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;color:{texte};font-family:{police};font-weight:700;line-height:0.92;flex:none">'
            f'<span style="font-size:{d * 0.24:.0f}px">{l}</span><span style="font-size:{d * 0.36:.0f}px">{n}</span></div>')

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def rangee(corps, style=''):
    return f'<div style="display:flex;align-items:center;{style}">{corps}</div>'

F = "'DIN Alternate'"; FOND, CREME, AMBRE, LIGNE, JAUNE = '#15110e', '#EFE3C4', '#F5A62A', '#2E8B6E', '#F2C230'
TAILLES = dict(quais=(2400, 620), remonter=(2000, 420), affiche_1=(728, 1030), affiche_2=(728, 1030), affiche_3=(728, 1030))

def face(nom, fond, corps, style=''):
    w, h = TAILLES[nom]
    return f'<div data-face="{nom}" class="face" style="width:{w}px;height:{h}px;background:{fond};font-family:{F};{style}">{corps}</div>'

def p(l, n, d, ep=8): return pastille(l, n, d, LIGNE, CREME, CREME, ep, F)

quais = face('quais', FOND, ''.join([
    ab(0, 0, '', f'width:2400px;height:44px;background:{LIGNE}'),
    ab(100, 120, p('H', '07', 300, 12)),
    ab(470, 100, 'Hotaru Line', f'font-size:210px;line-height:1;color:{CREME};letter-spacing:2px'),
    ab(478, 330, 'Platforms  1 · 2', f'font-size:120px;line-height:1;color:{AMBRE};letter-spacing:4px'),
    ab(478, 480, '1  Shiomachi   ·   2  Kazemori', f'font-size:76px;line-height:1;color:{CREME};opacity:0.85'),
    ab(1930, 170, fl('d', 330, AMBRE)),
]), 'position:relative')

remonter = face('remonter', FOND, ''.join([
    ab(0, 0, '', f'width:1010px;height:420px;background:{JAUNE}'),
    ab(50, 60, fl('h', 300, '#141414')),
    ab(370, 95, 'Exit', 'font-size:210px;line-height:1;color:#141414'),
    ab(770, 60, '4', f'width:190px;height:300px;background:#141414;color:{JAUNE};font-size:250px;line-height:310px;text-align:center;border-radius:16px'),
    ab(1060, 95, 'Hakoniwa-dōri', f'font-size:112px;line-height:1;color:{CREME}'),
    ab(1064, 250, 'Kazemori Park  ·  Bus', f'font-size:80px;line-height:1;color:{AMBRE}'),
]), 'position:relative')

# le marché de nuit : des lanternes sur un fond de nuit, le titre en crème
lanternes = ''.join(ab(x, y, '', f'width:{d}px;height:{int(d * 1.25)}px;border-radius:46%;background:{c};box-shadow:0 0 60px {c}')
                    for x, y, d, c in ((90, 250, 120, '#F5A62A'), (270, 190, 150, '#E8613C'), (470, 260, 110, '#F2C230'),
                                       (590, 170, 90, '#F5A62A'), (160, 450, 90, '#F2C230'), (380, 420, 130, '#E8613C')))
fil = ab(0, 150, '<svg width="728" height="200"><path d="M0 60 Q180 150 360 70 T728 80" stroke="#c9b48a" stroke-width="5" fill="none"/></svg>')
affiche_1 = face('affiche_1', '#1B2340', ''.join([
    fil, lanternes,
    ab(60, 640, 'Night Market', f'font-size:104px;line-height:1;color:{CREME}'),
    ab(62, 760, 'Kazemori Park', f'font-size:58px;line-height:1;color:{AMBRE}'),
    ab(62, 840, 'Every Friday  18:00 – 22:00', f'font-size:40px;line-height:1;color:{CREME};opacity:0.85'),
    ab(62, 940, rangee(p('H', '08', 60, 4) + f'<span style="font-size:34px;color:{CREME};margin-left:16px">Kazemori Sta., 3 min</span>')),
]), 'position:relative')

# la semaine de la bibliothèque : des dos de livres en aplats
livres = ''.join(ab(x, 560 - h, '', f'width:{w}px;height:{h}px;background:{c};border-radius:6px')
                 for x, w, h, c in ((70, 70, 330, LIGNE), (150, 56, 290, '#C8553D'), (214, 84, 360, '#24324F'), (306, 60, 300, '#F2C230'),
                                    (374, 76, 340, LIGNE), (458, 64, 270, '#C8553D'), (530, 96, 380, '#24324F'), (634, 30, 250, '#F5A62A')))
affiche_2 = face('affiche_2', '#F1E8D3', ''.join([
    livres, ab(40, 560, '', 'width:648px;height:14px;background:#15110e'),
    ab(60, 640, 'Reading Week', 'font-size:98px;line-height:1;color:#15110e'),
    ab(62, 760, 'Hakoniwa City Library', f'font-size:52px;line-height:1;color:{LIGNE}'),
    ab(62, 840, '12 – 18 January  ·  Free entry', 'font-size:40px;line-height:1;color:#3a3631'),
    ab(62, 940, 'Exit 4, 5 min walk', 'font-size:34px;line-height:1;color:#3a3631'),
]), 'position:relative')

# les bonnes manières : ne pas courir dans l'escalier (un pictogramme qui court, barré)
picto = ('<svg width="420" height="420" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="#fff" stroke="#C8302B" stroke-width="8"/>'
         '<g stroke="#15110e" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none">'
         '<path d="M30 78 H44 V68 H56 V58 H68 V48 H76"/></g>'
         '<circle cx="47" cy="26" r="6" fill="#15110e"/>'
         '<g stroke="#15110e" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none">'
         '<path d="M45 33 L40 50"/><path d="M44 37 L54 43 L60 39"/><path d="M44 37 L34 41 L29 36"/><path d="M40 50 L48 57 L48 64"/><path d="M40 50 L33 60 L25 61"/></g>'
         '<path d="M20 20 L80 80" stroke="#C8302B" stroke-width="8"/></svg>')
affiche_3 = face('affiche_3', JAUNE, ''.join([
    ab(154, 90, picto),
    ab(60, 600, 'Please don’t run', 'font-size:84px;line-height:1;color:#141414'),
    ab(60, 700, 'on the stairs.', 'font-size:84px;line-height:1;color:#141414'),
    ab(62, 830, 'Hold the handrail and mind the step.', 'font-size:34px;line-height:1.3;color:#141414;width:600px'),
    ab(0, 970, rangee(p('H', '', 40, 3) + '<span style="font-size:28px;color:#141414;margin-left:12px">Hotaru Line  ·  Manners</span>'),
       'width:728px;display:flex;justify-content:center'),
]), 'position:relative')

out = RACINE / 'ville/textures/descente/A'; out.mkdir(parents=True, exist_ok=True)
page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:#888;display:flex;flex-direction:column;gap:20px;width:max-content}'
        '.face{position:relative;overflow:hidden;box-sizing:border-box;flex:none}</style></head><body>'
        + quais + remonter + affiche_1 + affiche_2 + affiche_3 + '</body></html>')
(out / 'faces.html').write_text(page)
subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
