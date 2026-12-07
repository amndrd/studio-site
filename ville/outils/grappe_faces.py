# Les faces de la grappe de petites enseignes de l'immeuble de droite (scène 1), dessinées en HTML et exportées en PNG.
# 1 px = 1 mm (exportées ×2). Les noms et les marques sont inventés. Retenu le 07/12 : A (B et C restent dans le kit).
#   A  comme la référence : les panneaux de la gare sur une potence en treillis. La rangée de quatre carreaux (l'ascenseur,
#      la sortie 4 en jaune, la ligne Hotaru en vert, le nom de la station), un panneau vert sombre dessous, un sarcelle dessus.
#   B  les enseignes des locataires (les bars et les snacks) sur la même potence.
#   C  les enseignes du quartier, chacune sur ses consoles : la pharmacie, le dentiste, la laverie, le tabac, les clés.
# Écrit ville/textures/grappe/<variante>/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/grappe_faces.py [A,B,C]
import subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
VARS = (sys.argv[1] if len(sys.argv) > 1 else 'A,B,C').split(',')
TAILLES = dict(rangee=(1620, 290), bas=(1000, 400), haut=(570, 270),
               c1=(560, 240), c2=(640, 220), c3=(420, 420), c4=(600, 200), c5=(600, 240))
D, F, R = "'DIN Alternate'", "'Futura'", "'Arial Rounded MT Bold'"

def face(nom, fond, corps, style=''):
    w, h = TAILLES[nom]
    return f'<div data-face="{nom}" class="face" style="width:{w}px;height:{h}px;background:{fond};{style}">{corps}</div>'

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def carreau(x, w, fond, corps, h=290):
    return ab(x, 0, corps, f'width:{w}px;height:{h}px;background:{fond};display:flex;align-items:center;justify-content:center;flex-direction:column')

def svg(d, s, c, vb=100):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 {vb} {vb}" style="display:block;flex:none">{d.replace("C0", c)}</svg>'

ASCENSEUR = ('<rect x="8" y="8" width="84" height="84" rx="6" fill="none" stroke="C0" stroke-width="6"/>'
             '<circle cx="38" cy="32" r="7" fill="C0"/><rect x="30" y="42" width="16" height="36" rx="4" fill="C0"/>'
             '<circle cx="62" cy="32" r="7" fill="C0"/><rect x="54" y="42" width="16" height="36" rx="4" fill="C0"/>'
             '<path d="M78 20 L86 30 L70 30 Z M70 70 L86 70 L78 80 Z" fill="C0" transform="translate(4,0)"/>')
FLECHE_BAS = '<path d="M40 8 H60 V58 H82 L50 92 L18 58 H40 Z" fill="C0"/>'
TOILETTES = ('<circle cx="28" cy="20" r="9" fill="C0"/><rect x="18" y="33" width="20" height="40" rx="5" fill="C0"/><rect x="19" y="68" width="7" height="24" fill="C0"/><rect x="30" y="68" width="7" height="24" fill="C0"/>'
             '<rect x="48" y="8" width="4" height="86" fill="C0"/>'
             '<circle cx="72" cy="20" r="9" fill="C0"/><path d="M72 32 L88 72 L56 72 Z" fill="C0"/><rect x="64" y="70" width="6" height="22" fill="C0"/><rect x="74" y="70" width="6" height="22" fill="C0"/>')
CROIX = '<rect x="36" y="8" width="28" height="84" fill="C0"/><rect x="8" y="36" width="84" height="28" fill="C0"/>'
DENT = '<path d="M20 22 C20 6 42 8 50 16 C58 8 80 6 80 22 C80 40 72 50 70 70 C68 92 60 92 58 76 C56 64 44 64 42 76 C40 92 32 92 30 70 C28 50 20 40 20 22 Z" fill="C0"/>'
MACHINE = ('<rect x="14" y="6" width="72" height="88" rx="8" fill="none" stroke="C0" stroke-width="6"/><rect x="14" y="24" width="72" height="5" fill="C0"/>'
           '<circle cx="50" cy="60" r="22" fill="none" stroke="C0" stroke-width="6"/><circle cx="26" cy="15" r="4" fill="C0"/><circle cx="38" cy="15" r="4" fill="C0"/>')
CLE = ('<circle cx="30" cy="50" r="20" fill="none" stroke="C0" stroke-width="10"/><rect x="48" y="45" width="44" height="10" fill="C0"/>'
       '<rect x="70" y="55" width="8" height="16" fill="C0"/><rect x="84" y="55" width="8" height="12" fill="C0"/>')

def pastille(l, n, d, fond, anneau, texte):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{fond};border:{d * 0.07:.0f}px solid {anneau};box-sizing:border-box;'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;color:{texte};font-family:{D};line-height:0.92">'
            f'<span style="font-size:{d * 0.24:.0f}px">{l}</span><span style="font-size:{d * 0.36:.0f}px">{n}</span></div>')

def variante_A():
    N, BL, JA, VE = '#17150F', '#F1EEE6', '#F2C230', '#2E8B6E'
    rangee = face('rangee', N, ''.join([
        carreau(0, 300, BL, svg(ASCENSEUR, 200, N)),
        carreau(310, 350, JA, f'<div style="display:flex;align-items:center;gap:18px">{svg(FLECHE_BAS, 150, N)}'
                f'<div style="width:120px;height:150px;background:{N};color:{JA};font-family:{D};font-size:140px;line-height:158px;text-align:center;border-radius:10px">4</div></div>'),
        carreau(670, 340, VE, pastille('H', '07', 160, VE, BL, BL) + f'<div style="font-family:{D};font-size:54px;color:{BL};margin-top:10px;letter-spacing:2px">Hotaru</div>'),
        carreau(1020, 600, BL, f'<div style="font-family:{D};font-size:88px;color:{N};line-height:1;white-space:nowrap">Hakoniwa Sta.</div>'
                f'<div style="font-family:{D};font-size:48px;color:#555;margin-top:18px;letter-spacing:1px">Hotaru Line · Kaigan Line</div>'),
    ]), 'position:relative')
    SOMBRE, CYAN = '#0F3229', '#7FD3BC'
    bas = face('bas', SOMBRE, ''.join([
        ab(30, 30, '', f'width:940px;height:340px;border:6px solid {CYAN};box-sizing:border-box;border-radius:8px'),
        ab(70, 62, svg('<rect x="10" y="20" width="80" height="60" rx="12" fill="none" stroke="C0" stroke-width="7"/><rect x="22" y="32" width="56" height="22" fill="C0"/><circle cx="30" cy="68" r="5" fill="C0"/><circle cx="70" cy="68" r="5" fill="C0"/><rect x="30" y="80" width="6" height="12" fill="C0"/><rect x="64" y="80" width="6" height="12" fill="C0"/>', 150, CYAN)),
        ab(256, 56, 'Subway', f'font-family:{D};font-size:112px;color:{CYAN};line-height:1'),
        ab(258, 178, 'Hotaru Line · Exit 4', f'font-family:{D};font-size:48px;color:{CYAN};letter-spacing:1px'),
        ab(30, 252, '', f'width:940px;height:6px;background:{CYAN}'),
        ab(70, 282, '← Exit 3', f'font-family:{D};font-size:52px;color:#EAF5F3'),
        ab(560, 282, 'Kaigan Line →', f'width:370px;text-align:right;font-family:{D};font-size:52px;color:#EAF5F3'),
    ]), 'position:relative')
    haut = face('haut', '#0E3A3F', ''.join([
        ab(36, 50, svg(FLECHE_BAS, 170, '#86D8CF')),
        ab(220, 56, svg(ASCENSEUR, 150, '#EAF5F3')),
        ab(392, 56, svg(TOILETTES, 150, '#EAF5F3')),
        ab(0, 222, '', 'width:570px;height:10px;background:#86D8CF'),
    ]), 'position:relative')
    return [rangee, bas, haut]

def variante_B():
    N = '#141210'
    rangee = face('rangee', N, ''.join([
        carreau(0, 360, '#F4B7C9', f'<div style="font-family:{F};font-size:50px;color:#7A1F3D;letter-spacing:6px">SNACK</div><div style="font-family:{F};font-style:italic;font-size:110px;color:#7A1F3D;line-height:1">Mimi</div>'),
        carreau(370, 360, '#0D0D0D', f'<div style="font-family:{F};font-size:48px;color:#D7B46A;letter-spacing:10px">BAR</div><div style="font-family:{F};font-weight:700;font-size:120px;color:#D7B46A;line-height:1">Ito</div>'),
        carreau(740, 420, '#F2C12A', f'<div style="font-family:{R};font-size:108px;color:#5A2E0E;line-height:1">Curry</div><div style="font-family:{D};font-size:56px;color:#5A2E0E;letter-spacing:4px">HINATA · 3F</div>'),
        carreau(1170, 450, '#F4F2EC', f'<div style="font-family:{D};font-size:110px;color:#1E4E8C;line-height:1">Massage</div><div style="font-family:{D};font-size:54px;color:#1E4E8C;letter-spacing:4px">KUSUNOKI · 4F</div>'),
    ]), 'position:relative')
    bas = face('bas', '#B3261C', ''.join([
        ab(50, 50, '1F', f'width:200px;height:200px;background:#F6EFE3;color:#B3261C;font-family:{D};font-size:130px;line-height:212px;text-align:center'),
        ab(300, 48, 'IZAKAYA', f'font-family:{D};font-size:60px;color:#F6EFE3;letter-spacing:10px'),
        ab(296, 112, 'Torimaru', f'font-family:{F};font-weight:700;font-size:132px;color:#F6EFE3;line-height:1'),
        ab(0, 300, 'YAKITORI · SAKE · FROM 17:00', f'width:1000px;height:100px;background:#F6EFE3;color:#B3261C;text-align:center;font-family:{D};font-size:50px;line-height:104px;letter-spacing:6px'),
    ]), 'position:relative')
    haut = face('haut', '#3E2370', ''.join([
        ab(0, 40, 'KARAOKE', f'width:570px;text-align:center;font-family:{D};font-size:56px;color:#F4D8FF;letter-spacing:10px'),
        ab(0, 104, 'Uta · 5F', f'width:570px;text-align:center;font-family:{R};font-size:112px;color:#FFFFFF;line-height:1'),
    ]), 'position:relative')
    return [rangee, bas, haut]

def variante_C():
    return [
        face('c1', '#F7F7F4', ''.join([
            ab(30, 50, svg(CROIX, 140, '#1F8A4C')),
            ab(200, 44, 'DRUG', f'font-family:{D};font-size:62px;color:#1F8A4C;letter-spacing:10px'),
            ab(198, 104, 'Sakura', f'font-family:{F};font-weight:700;font-size:80px;color:#1F8A4C;line-height:1'),
        ]), 'position:relative'),
        face('c2', '#FFFFFF', ''.join([
            ab(30, 40, svg(DENT, 140, '#2C6FB7')),
            ab(200, 34, 'Hoshi', f'font-family:{F};font-weight:700;font-size:96px;color:#2C6FB7;line-height:1'),
            ab(202, 138, 'DENTAL CLINIC · 2F', f'font-family:{D};font-size:44px;color:#2C6FB7;letter-spacing:3px'),
        ]), 'position:relative'),
        face('c3', '#1D5FA8', ''.join([
            ab(110, 34, svg(MACHINE, 200, '#FFFFFF')),
            ab(0, 260, 'Coin Laundry', f'width:420px;text-align:center;font-family:{D};font-size:64px;color:#FFFFFF'),
            ab(0, 338, 'OPEN 24H', f'width:420px;text-align:center;font-family:{D};font-size:46px;color:#BFD9F5;letter-spacing:6px'),
        ]), 'position:relative'),
        face('c4', '#C8241C', ''.join([
            ab(0, 36, 'Tabako', f'width:600px;text-align:center;font-family:{R};font-size:112px;color:#FFFFFF;line-height:1'),
            ab(0, 150, 'CIGARETTES · STAMPS', f'width:600px;text-align:center;font-family:{D};font-size:30px;color:#FFE3DF;letter-spacing:4px'),
        ]), 'position:relative'),
        face('c5', '#F2C230', ''.join([
            ab(30, 50, svg(CLE, 140, '#17150F')),
            ab(190, 50, 'Keys · Hanko', f'font-family:{D};font-size:62px;color:#17150F;line-height:1;white-space:nowrap'),
            ab(192, 136, 'REPAIR · COPY · SHOES', f'font-family:{D};font-size:30px;color:#3A3120;letter-spacing:2px;white-space:nowrap'),
        ]), 'position:relative'),
    ]

GEN = dict(A=variante_A, B=variante_B, C=variante_C)
for v in VARS:
    out = RACINE / 'ville/textures/grappe' / v; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:#888;display:flex;flex-direction:column;gap:20px;width:max-content}'
            '.face{position:relative;overflow:hidden;box-sizing:border-box;flex:none}</style></head><body>' + ''.join(GEN[v]()) + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
