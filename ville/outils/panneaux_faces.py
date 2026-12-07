# Les faces des panneaux de la station Hakoniwa (scène 1), en trois styles, dessinées en HTML et exportées en PNG.
# 1 px = 1 mm (exportées ×2). Les noms sont inventés : la station Hakoniwa (H07) sur la ligne Hotaru,
# entre Shiomachi (H06) et Kazemori (H08) ; la correspondance avec la ligne Kaigan ; la sortie 4 (B2 à Hong Kong).
#   A  (RETENU le 07/12, en anglais) sombre (dans l'esprit de la référence) : un fond brun-noir, un texte crème, des flèches ambre, la sortie en jaune.
#   B  clair (dans l'esprit de Tokyo) : des caissons blancs, la couleur de la ligne en bandeau, la direction en bleu marine.
#   C  Hong Kong : des caissons gris anthracite, la ligne en aplat, les sorties lettrées en vert.
# Écrit ville/textures/panneaux/<variante>/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/panneaux_faces.py [A,B,C]
import subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
VARS = (sys.argv[1] if len(sys.argv) > 1 else 'A,B,C').split(',')
# les faces et leur taille en mm (= la taille des caissons dans la scène, projetée depuis la référence)
TAILLES = dict(nom=(2100, 780), sortie=(3990, 540), dir_g=(480, 200), dir_1=(980, 200), droite_1=(320, 200), droite_2=(1200, 200), numero=(1960, 780),
               tableau=(1300, 950), secours=(560, 220))

def fl(sens, s, c):
    rot = {'d': 0, 'b': 90, 'g': 180, 'h': 270}[sens]
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100" style="transform:rotate({rot}deg);display:block;flex:none">'
            f'<path d="M8 40 H58 V16 L94 50 L58 84 V60 H8 Z" fill="{c}"/></svg>')

def pastille(l, n, d, fond, anneau, texte, ep, police):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{fond};border:{ep}px solid {anneau};box-sizing:border-box;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;color:{texte};font-family:{police};font-weight:700;line-height:0.92;flex:none">'
            f'<span style="font-size:{d * 0.24:.0f}px">{l}</span><span style="font-size:{d * 0.36:.0f}px">{n}</span></div>')

def face(nom, fond, corps, style=''):
    w, h = TAILLES[nom]
    return f'<div data-face="{nom}" class="face" style="width:{w}px;height:{h}px;background:{fond};{style}">{corps}</div>'

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def rangee(corps, style=''):
    return f'<div style="display:flex;align-items:center;{style}">{corps}</div>'

DEST = ['Hakoniwa-dōri', 'Kazemori Park', 'City Library', 'Bus Terminal']

def variante_A():
    F = "'DIN Alternate'"; FOND, CREME, AMBRE, LIGNE, JAUNE = '#15110e', '#EFE3C4', '#F5A62A', '#2E8B6E', '#F2C230'
    p = lambda l, n, d, ep=8: pastille(l, n, d, LIGNE, CREME, CREME, ep, F)
    nom = face('nom', FOND, ''.join([
        ab(110, 92, p('H', '07', 250, 10)),
        ab(420, 62, 'Hakoniwa', f'font-size:250px;line-height:1;color:{CREME};letter-spacing:3px'),
        ab(428, 330, 'HOTARU LINE', f'font-size:70px;color:{AMBRE};letter-spacing:8px'),
        ab(0, 470, '', f'width:2100px;height:84px;background:{CREME}'),
        ab(140, 488, '', f'width:48px;height:48px;background:{FOND}'),
        ab(1019, 481, '', f'width:62px;height:62px;border-radius:50%;background:{CREME};border:14px solid {LIGNE};box-sizing:border-box'),
        ab(1900, 474, fl('d', 76, FOND)),
        ab(110, 598, rangee(p('H', '06', 120, 5) + f'<span style="font-size:96px;color:{CREME};margin-left:30px">Shiomachi</span>')),
        ab(1360, 598, rangee(f'<span style="font-size:96px;color:{CREME};margin-right:30px">Kazemori</span>' + p('H', '08', 120, 5)), 'width:630px;display:flex;justify-content:flex-end'),
    ]), f'font-family:{F};position:relative')
    sortie = face('sortie', '#F3EEE2', ''.join([
        ab(0, 0, '', f'width:1450px;height:540px;background:{JAUNE}'),
        ab(90, 80, fl('b', 380, '#141414')),
        ab(520, 120, 'Exit', 'font-size:270px;line-height:1;color:#141414'),
        ab(1070, 105, '4', f'width:300px;height:330px;background:#141414;color:{JAUNE};font-size:290px;line-height:330px;text-align:center;border-radius:18px'),
        ab(1450, 0, '', 'width:10px;height:540px;background:#141414'),
        ab(1560, 70, 'Transfer to Kaigan Line', 'font-size:180px;line-height:1;color:#1c1c1c'),
        ab(1566, 320, 'Kazemori Park  ·  City Library  ·  Bus Terminal', 'font-size:100px;color:#3a3631'),
    ]), f'font-family:{F};position:relative')
    def d(nom, corps, just='center'):
        return face(nom, '#0e0d0c', rangee(corps, f'height:200px;justify-content:{just};gap:26px;padding:0 34px;font-size:112px;color:{AMBRE};font-family:{F}'))
    dirs = [d('dir_g', fl('g', 120, AMBRE) + 'Exit 3'), d('dir_1', 'Kaigan Line' + fl('d', 120, AMBRE)), d('droite_1', 'Bus'),
            d('droite_2', 'Sora Arcade' + fl('d', 120, AMBRE))]
    liste = ''.join(f'<div style="font-size:84px;color:{CREME};padding:14px 0;border-top:3px solid #4a3f33">{t}</div>' for t in DEST)
    numero = face('numero', FOND, ''.join([
        ab(0, 0, '4', f'width:780px;height:780px;background:{JAUNE};color:#141414;font-size:640px;line-height:800px;text-align:center'),
        ab(860, 50, 'Exit 4', f'font-size:120px;color:{AMBRE};line-height:1'),
        ab(860, 210, liste, 'width:1020px'),
    ]), f'font-family:{F};position:relative')
    return [nom, sortie] + dirs + [numero, tableau(TAB_A), secours()]

def variante_B():
    F = "'Avenir Next'"; BLANC, NOIR, LIGNE, MARINE, JAUNE, KAIGAN = '#F6F6F3', '#1A1A1A', '#7B4FB8', '#1D2B4F', '#FFD23F', '#1E88E5'
    p = lambda l, n, d, ep, c=LIGNE: pastille(l, n, d, '#FFFFFF', c, NOIR, ep, F)
    nom = face('nom', BLANC, ''.join([
        ab(0, 0, '', f'width:2100px;height:56px;background:{LIGNE}'),
        ab(0, 724, '', f'width:2100px;height:56px;background:{LIGNE}'),
        ab(110, 150, p('H', '07', 290, 34)),
        ab(470, 128, 'Hakoniwa', f'font-size:240px;line-height:1;font-weight:600;color:{NOIR};letter-spacing:-2px'),
        ab(478, 400, 'Hotaru Line', 'font-size:80px;font-weight:500;color:#6b6b6b'),
        ab(470, 530, '', 'width:1520px;height:4px;background:#cfcfcf'),
        ab(470, 566, rangee(fl('g', 96, NOIR) + f'<span style="font-size:84px;font-weight:500;margin:0 24px">Shiomachi</span>' + p('H', '06', 110, 12))),
        ab(1340, 566, rangee(p('H', '08', 110, 12) + f'<span style="font-size:84px;font-weight:500;margin:0 24px">Kazemori</span>' + fl('d', 96, NOIR)), 'width:650px;display:flex;justify-content:flex-end'),
    ]), f'font-family:{F};position:relative;color:{NOIR}')
    sortie = face('sortie', MARINE, ''.join([
        ab(0, 0, '', f'width:2250px;height:540px;background:{JAUNE}'),
        ab(90, 85, fl('b', 370, NOIR)),
        ab(520, 70, 'Exit 4', f'font-size:250px;line-height:1;font-weight:700;color:{NOIR}'),
        ab(526, 345, 'Hakoniwa-dōri  ·  Kazemori Park', f'font-size:100px;font-weight:500;color:{NOIR}'),
        ab(2360, 110, p('K', '12', 320, 36, KAIGAN)),
        ab(2760, 140, 'Kaigan Line', 'font-size:165px;line-height:1;font-weight:600;color:#FFFFFF'),
        ab(2768, 360, 'Transfer', 'font-size:95px;font-weight:500;color:#b9c3d6'),
        ab(3790, 185, fl('d', 170, '#FFFFFF')),
    ]), f'font-family:{F};position:relative')
    def d(nom, corps, just='center'):
        return face(nom, MARINE, rangee(corps, f'height:200px;justify-content:{just};gap:24px;padding:0 30px;font-size:104px;font-weight:600;color:#FFFFFF;font-family:{F}'))
    sortie_puce = f'<span style="background:{JAUNE};color:{NOIR};padding:4px 16px 0;border-radius:10px;white-space:nowrap;font-size:84px">Exit 3</span>'
    dirs = [d('dir_g', fl('g', 110, '#FFFFFF') + sortie_puce), d('dir_1', p('K', '12', 140, 14, KAIGAN) + 'Kaigan Line' + fl('d', 110, '#FFFFFF')),
            d('droite_1', 'Bus'), d('droite_2', 'Sora Arcade' + fl('d', 110, '#FFFFFF'))]
    liste = ''.join(f'<div style="font-size:76px;font-weight:500;color:{NOIR};padding:8px 0;border-top:4px solid {LIGNE}">{t}</div>' for t in DEST)
    numero = face('numero', BLANC, ''.join([
        ab(0, 0, '4', f'width:780px;height:780px;background:{JAUNE};color:{NOIR};font-size:600px;font-weight:700;line-height:780px;text-align:center'),
        ab(860, 50, 'Exit 4', f'font-size:120px;font-weight:700;color:{NOIR};line-height:1'),
        ab(860, 200, liste, 'width:1020px'),
    ]), f'font-family:{F};position:relative')
    return [nom, sortie] + dirs + [numero, tableau(TAB_B), secours()]

def variante_C():
    F, FC = "'Helvetica Neue'", "'DIN Condensed'"; ANTH, LIGNE, VERT, GRIS, KAIGAN = '#2A2E33', '#E2402B', '#17A05D', '#AEB4BA', '#2F7FD1'
    exit_ = lambda s: (f'<div style="background:{VERT};color:#fff;font-family:{FC};font-size:{s}px;line-height:1;padding:{s*0.22:.0f}px {s*0.22:.0f}px {s*0.08:.0f}px;'
                       f'border-radius:{s*0.08:.0f}px;flex:none">EXIT</div>')
    lettre = lambda t, s: (f'<div style="background:#fff;color:{ANTH};font-family:{FC};font-size:{s}px;line-height:1;padding:{s*0.18:.0f}px {s*0.16:.0f}px {s*0.04:.0f}px;'
                           f'border-radius:{s*0.08:.0f}px;flex:none">{t}</div>')
    nom = face('nom', ANTH, ''.join([
        ab(0, 0, '', f'width:640px;height:780px;background:{LIGNE}'),
        ab(80, 120, 'HOTARU<br>LINE', f'font-family:{FC};font-size:190px;line-height:0.9;color:#fff'),
        ab(80, 520, lettre('H07', 150)),
        ab(730, 150, 'Hakoniwa', 'font-size:250px;line-height:1;font-weight:700;color:#fff;letter-spacing:-4px'),
        ab(738, 430, 'Station', f'font-size:96px;font-weight:500;color:{GRIS}'),
        ab(738, 600, rangee(fl('g', 80, GRIS) + f'<span style="margin:0 50px 0 18px">Shiomachi</span><span style="margin-right:18px">Kazemori</span>' + fl('d', 80, GRIS)),
           f'font-size:76px;font-weight:500;color:{GRIS}'),
    ]), f'font-family:{F};position:relative')
    sortie = face('sortie', ANTH, ''.join([
        ab(70, 95, rangee(exit_(240) + '<div style="width:30px"></div>' + lettre('B', 270))),
        ab(800, 80, 'Hakoniwa Road', 'font-size:200px;line-height:1;font-weight:700;color:#fff;letter-spacing:-3px'),
        ab(806, 330, 'Kazemori Park  ·  City Library  ·  Bus Terminal', f'font-size:96px;font-weight:500;color:{GRIS}'),
        ab(3080, 0, '', 'width:8px;height:540px;background:#454b52'),
        ab(3180, 130, rangee(f'<div style="width:90px;height:280px;background:{KAIGAN};border-radius:8px"></div>'
                             f'<div style="margin-left:40px;font-size:120px;font-weight:700;color:#fff;line-height:1.05">Kaigan<br>Line</div>')),
        ab(3760, 200, fl('d', 150, '#fff')),
    ]), f'font-family:{F};position:relative')
    def d(nom, corps, just='center'):
        return face(nom, ANTH, rangee(corps, f'height:200px;justify-content:{just};gap:22px;padding:0 26px;font-size:100px;font-weight:700;color:#fff;font-family:{F}'))
    dirs = [d('dir_g', fl('g', 100, '#fff') + exit_(84) + lettre('B1', 92)), d('dir_1', f'<div style="width:34px;height:120px;background:{KAIGAN};border-radius:4px"></div>Kaigan Line' + fl('d', 100, '#fff')),
            d('droite_1', 'Bus'), d('droite_2', 'Sora Arcade' + fl('d', 100, '#fff'))]
    liste = ''.join(f'<div style="font-size:80px;font-weight:500;color:#fff;padding:14px 0;border-top:3px solid #4a5058">{t}</div>' for t in ['Hakoniwa Road'] + DEST[1:])
    numero = face('numero', ANTH, ''.join([
        ab(0, 0, '', f'width:780px;height:780px;background:{VERT}'),
        ab(0, 60, 'EXIT', f'width:780px;text-align:center;font-family:{FC};font-size:150px;color:#fff'),
        ab(0, 230, 'B2', f'width:780px;text-align:center;font-family:{FC};font-size:520px;line-height:1;color:#fff'),
        ab(860, 50, 'Exit B2', 'font-size:120px;font-weight:700;color:#fff;line-height:1'),
        ab(860, 210, liste, 'width:1020px'),
    ]), f'font-family:{F};position:relative')
    return [nom, sortie] + dirs + [numero, tableau(TAB_C), secours()]


# ── le tableau du mur de droite : le plan de la station et la liste des sorties ──
SORTIES = [('City Hall',), ('Shiomachi-dōri',), ('Sora Arcade',), ('Hakoniwa-dōri', 'Kazemori Park'), ('Bus Terminal',), ('Harbour Ferry',)]
TAB_A = dict(police="'DIN Alternate'", fond='#15110e', texte='#EFE3C4', tete='#EFE3C4', tete_t='#15110e', plan='#221c17', trait='#6d6355',
             ligne='#2E8B6E', kaigan='#2F7FD1', badge='#F2C230', badge_t='#141414', ici='#E5533D', poids=400, noms=[str(k) for k in range(1, 7)])
TAB_B = dict(police="'Avenir Next'", fond='#F6F6F3', texte='#1A1A1A', tete='#1D2B4F', tete_t='#FFFFFF', plan='#E6E6E1', trait='#A3A39E',
             ligne='#7B4FB8', kaigan='#1E88E5', badge='#FFD23F', badge_t='#1A1A1A', ici='#E0392B', poids=600, noms=[str(k) for k in range(1, 7)])
TAB_C = dict(police="'Helvetica Neue'", fond='#2A2E33', texte='#FFFFFF', tete='#E2402B', tete_t='#FFFFFF', plan='#33383E', trait='#6B737C',
             ligne='#E2402B', kaigan='#2F7FD1', badge='#17A05D', badge_t='#FFFFFF', ici='#F2C230', poids=700, noms=['A1', 'A2', 'B1', 'B2', 'C', 'D'])

def tableau(P):
    F, T = P['police'], P['texte']
    badge = lambda n, s: (f'<div style="width:{s}px;height:{s}px;background:{P["badge"]};color:{P["badge_t"]};font-weight:700;font-size:{s * (0.62 if len(n) == 1 else 0.46):.0f}px;'
                          f'line-height:{s}px;text-align:center;border-radius:6px">{n}</div>')
    ici = P['noms'][3]
    # le plan : le hall, les deux quais, les six sorties autour
    plan = ''.join([
        ab(40, 40, '', f'width:800px;height:640px;background:{P["plan"]};border-radius:10px'),
        ab(150, 140, '', f'width:580px;height:200px;border:6px solid {P["trait"]};border-radius:8px'),
        ab(175, 160, 'Ticket Gates', f'font-size:34px;color:{P["trait"]};font-weight:{P["poids"]};white-space:nowrap'),
        ab(400, 200, rangee(''.join(f'<div style="width:22px;height:60px;background:{P["trait"]};flex:none"></div>' for _ in range(6)), 'gap:30px')),
        ab(330, 340, '', f'width:6px;height:60px;background:{P["trait"]}'), ab(560, 340, '', f'width:6px;height:180px;background:{P["trait"]}'),
        ab(110, 400, '', f'width:660px;height:70px;background:{P["ligne"]};border-radius:6px'),
        ab(130, 413, 'Hotaru Line    1 Kazemori · 2 Shiomachi', f'font-size:31px;line-height:46px;color:#fff;font-weight:{P["poids"]};white-space:pre'),
        ab(110, 520, '', f'width:660px;height:70px;background:{P["kaigan"]};border-radius:6px'),
        ab(130, 533, 'Kaigan Line    3 Harbour · 4 Uplands', f'font-size:31px;line-height:46px;color:#fff;font-weight:{P["poids"]};white-space:pre'),
    ] + [ab(x, y, badge(n, 70)) for n, (x, y) in zip(P['noms'], ((70, 70), (390, 62), (760, 70), (760, 300), (760, 610), (70, 610)))]
      + [ab(726, 268, '', f'width:138px;height:138px;border:8px solid {P["ici"]};border-radius:50%;box-sizing:border-box'),
         ab(500, 282, 'You are here', f'font-size:34px;font-weight:700;color:{P["ici"]};white-space:nowrap')])
    liste = ''.join(rangee(badge(n, 64) + f'<div style="margin-left:20px;font-size:{34 if len(d) > 1 else 38}px;line-height:1.1;color:{T};font-weight:{P["poids"]};white-space:nowrap">{"<br>".join(d)}</div>',
                           f'padding:14px 0;border-top:3px solid {P["trait"]}') for n, d in zip(P['noms'], SORTIES))
    return face('tableau', P['fond'], ''.join([
        ab(0, 0, rangee(f'<span style="font-size:80px;font-weight:700">Hakoniwa Station</span><span style="font-size:44px;margin-left:auto;opacity:0.8">Station Map · Exits</span>',
                        f'width:1300px;height:150px;padding:0 50px;box-sizing:border-box;color:{P["tete_t"]}'), f'background:{P["tete"]}'),
        ab(0, 150, plan), ab(890, 190, liste, 'width:380px'),
        ab(50, 880, f'Exit {ici} — you are here', f'font-size:38px;color:{T};opacity:0.75;font-weight:{P["poids"]}'),
    ]), f'font-family:{F};position:relative;color:{T}')

# ── la sortie de secours : la même dans les trois styles (une norme), un personnage qui court vers une porte ──
def secours():
    bonhomme = ('<svg width="190" height="190" viewBox="0 0 100 100" style="display:block">'
                '<rect x="62" y="8" width="32" height="84" fill="none" stroke="#fff" stroke-width="7"/>'
                '<circle cx="44" cy="18" r="9" fill="#fff"/>'
                '<g stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" fill="none">'
                '<path d="M40 33 L32 58"/><path d="M38 38 L52 46 L62 40"/><path d="M38 38 L24 44 L16 36"/>'
                '<path d="M32 58 L46 68 L48 88"/><path d="M32 58 L24 74 L8 78"/></g></svg>')
    return face('secours', '#1A9A57', rangee(bonhomme + fl('d', 120, '#fff') + '<span style="font-size:92px;font-weight:700;color:#fff;margin-left:10px">EXIT</span>',
                                           "height:220px;padding:0 20px;gap:8px;font-family:'Helvetica Neue'"))

GEN = dict(A=variante_A, B=variante_B, C=variante_C)
for v in VARS:
    out = RACINE / 'ville/textures/panneaux' / v; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:#888;display:flex;flex-direction:column;gap:20px;width:max-content}'
            '.face{position:relative;overflow:hidden;box-sizing:border-box;flex:none}</style></head><body>' + ''.join(GEN[v]()) + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
