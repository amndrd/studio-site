# Les faces de l'enseigne verticale rouge de l'immeuble de droite (scène 1), dessinées en HTML et exportées en PNG.
# 1 px = 1 mm (exportées ×2). Les marques sont inventées. Retenu le 07/12 : A (C reste dans le kit).
#   A  comme la référence : un caisson rouge, la face brun-noir, un filet crème, le nom en grandes lettres empilées
#      (Akane, un kissa : un café à l'ancienne, « akane » est le rouge du ciel au couchant).
#   B  le néon de Hong Kong : pas de face imprimée, les lettres sont peintes et le néon est modelé (enseigne.py).
#   C  l'enseigne d'un immeuble à étages (un zakkyo) : un bandeau par locataire, du 2e au 7e étage, dans un cadre rouge.
# Écrit ville/textures/enseigne/<variante>/<face>.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/enseigne_faces.py [A,C]
import subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
VARS = (sys.argv[1] if len(sys.argv) > 1 else 'A,C').split(',')
TAILLES = dict(A=(770, 2920), C=(770, 4020))        # la face visible, dans son cadre (mm)
ROUGE, BRUN, CREME = '#C2462F', '#2A1912', '#EFE3C4'

def face(nom, w, h, fond, corps, style=''):
    return f'<div data-face="{nom}" class="face" style="width:{w}px;height:{h}px;background:{fond};{style}">{corps}</div>'

def ab(x, y, corps, style=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;{style}">{corps}</div>'

def soleil(d, c, fond):
    """Le petit emblème d'Akane : un soleil couchant sur trois traits."""
    return (f'<svg width="{d}" height="{d}" viewBox="0 0 100 100" style="display:block">'
            f'<circle cx="50" cy="50" r="46" fill="none" stroke="{c}" stroke-width="5"/>'
            f'<path d="M22 58 A28 28 0 0 1 78 58 Z" fill="{c}"/>'
            + ''.join(f'<rect x="{50 - w / 2}" y="{y}" width="{w}" height="5" fill="{c}"/>' for y, w in ((64, 62), (73, 48), (82, 30)))
            + '</svg>')

def variante_A():
    w, h = TAILLES['A']; F = "'Futura'"; D = "'DIN Alternate'"
    lettres = ''.join(f'<div style="height:410px;line-height:410px">{l}</div>' for l in 'AKANE')
    return [face('face', w, h, BRUN, ''.join([
        ab(28, 28, '', f'width:{w - 56}px;height:{h - 56}px;border:10px solid {CREME};box-sizing:border-box'),
        ab((w - 250) // 2, 120, soleil(250, CREME, BRUN)),
        ab(0, 400, 'kissa', f'width:{w}px;text-align:center;font-family:{F};font-style:italic;font-size:96px;color:{CREME}'),
        ab(0, 520, lettres, f'width:{w}px;text-align:center;font-family:{F};font-weight:700;font-size:400px;color:{CREME}'),
        ab(0, 2600, '', f'left:130px;width:{w - 260}px;height:8px;background:{CREME}'),
        ab(0, 2650, 'coffee &amp; records', f'width:{w}px;text-align:center;font-family:{D};font-size:68px;color:{CREME};letter-spacing:2px'),
        ab(0, 2740, '2F · since 1974', f'width:{w}px;text-align:center;font-family:{D};font-size:56px;color:#D9A441;letter-spacing:3px'),
    ]), 'position:relative')]

LOCATAIRES = [   # étage, catégorie, nom, détail, fond, texte, police du nom
    ('7F', 'HAIR SALON', 'Ame', 'cut · color · spa', '#D3E8F3', '#17324D', "'Avenir Next';font-weight:600"),
    ('6F', 'MAHJONG', 'Sansui', '12 tables · non-smoking', '#1E6F48', '#FFFFFF', "'Futura';font-weight:700"),
    ('5F', 'BAR', 'Moss', 'whisky · open 19:00', '#0F1110', '#86E3A6', "'Futura';font-style:italic"),
    ('4F', 'IZAKAYA', 'Kumo', 'yakitori · sake', '#F6F1E6', '#B8261C', "'Futura';font-weight:700"),
    ('3F', 'KARAOKE', 'Tanuki', '18 rooms · 24h', '#F2C12A', '#17150F', "'Arial Rounded MT Bold'"),
    ('2F', 'KISSA', 'Akane', 'coffee & records', BRUN, CREME, "'Futura';font-weight:700"),
]

def variante_C():
    w, h = TAILLES['C']; D = "'DIN Alternate'"; corps = []
    corps.append(ab(0, 60, 'HAKONIWA', f'width:{w}px;text-align:center;font-family:{D};font-size:128px;color:{CREME};letter-spacing:6px'))
    corps.append(ab(0, 210, 'BLDG. No. 2', f'width:{w}px;text-align:center;font-family:{D};font-size:72px;color:{CREME};letter-spacing:10px'))
    y = 400
    for et, cat, nom, det, fond, txt, pol in LOCATAIRES:
        corps.append(ab(30, y, ''.join([
            ab(30, 30, et, f'width:130px;height:110px;line-height:116px;text-align:center;background:{txt};color:{fond};font-family:{D};font-size:84px'),
            ab(190, 46, cat, f"font-family:{D};font-size:62px;letter-spacing:6px;color:{txt}"),
            ab(0, 180, nom, f'width:710px;text-align:center;font-family:{pol};font-size:170px;line-height:1;color:{txt}'),
            ab(0, 430, det.replace('&', '&amp;'), f'width:710px;text-align:center;font-family:{D};font-size:54px;letter-spacing:2px;color:{txt};opacity:0.85'),
        ]), f'width:710px;height:555px;background:{fond}'))
        y += 605
    return [face('face', w, h, ROUGE, ''.join(corps), 'position:relative')]

GEN = dict(A=variante_A, C=variante_C)
for v in VARS:
    out = RACINE / 'ville/textures/enseigne' / v; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:#888;display:flex;gap:20px;width:max-content}'
            '.face{position:relative;overflow:hidden;box-sizing:border-box;flex:none}</style></head><body>' + ''.join(GEN[v]()) + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
