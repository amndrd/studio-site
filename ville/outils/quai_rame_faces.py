# Les faces imprimées de la rame du quai (scène 5, élément 7). 1 px = 1 mm. La ligne Hotaru (H, son vert), la rame va vers
# Kazemori ; la station : Hakoniwa (H 07), entre Shiomachi et Kazemori. Des textes à nous, en anglais, nos marques (le café
# Kissa Akane, les sodas Hibana, l'eau Sorakaze), et les disponibilités du studio (ville/plan.md : « prochain départ »).
#   commun   la signalétique de la voiture, redessinée sur les plaques du modèle (Subway, Monokuma_) : les quatre affiches,
#            les deux écrans au-dessus des portes (la station, le plan de la ligne), le bandeau à diodes de la cloison, les
#            autocollants des portes (les doigts, ne pas s'appuyer), la poignée de secours, l'interphone, le SOS, l'extincteur,
#            la caméra, les places prioritaires, l'espace fauteuil, la température, l'intercirculation, les plaques des numéros ;
#            exportées ×4 (de petites plaques, lues de près quand la caméra prend la rame) ;
#   A B C    dehors, pour chaque livrée : la girouette de la cabine (la destination, en diodes), celle des flancs, l'insigne de
#            la ligne, les numéros des deux voitures (exportés ×2).
# Écrit ville/textures/quai_rame/<commun|A|B|C>/*.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/quai_rame_faces.py
import math, subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
F = "'DIN Alternate'"; LIGNE = '#2E8B6E'; CREME = '#EFE3C4'
GARES = (('H01', 'Minatohama'), ('H02', 'Tsukikage'), ('H03', 'Hotarubashi'), ('H04', 'Ishidatami'), ('H05', 'Nishiyama'),
         ('H06', 'Shiomachi'), ('H07', 'Hakoniwa'), ('H08', 'Kazemori'))

def face(nom, w, h, style, contenu, transparent=False):
    t = ' data-transparent' if transparent else ''
    return f'<div data-face="{nom}"{t} class="face" style="width:{w}px;height:{h}px;font-family:{F};{style}">{contenu}</div>'

def pos(x, y, w, h, style='', contenu=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{contenu}</div>'

def svg(w, h, corps, vb=None):
    return f'<svg width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}" xmlns="http://www.w3.org/2000/svg">{corps}</svg>'

def diodes(pas):
    """La trame des diodes : une grille sombre posée sur le texte."""
    t = f'rgba(0,0,0,0.62) 0 {pas * 0.34:.1f}px, transparent {pas * 0.34:.1f}px {pas}px'
    return (f'<div style="position:absolute;left:0;top:0;width:100%;height:100%;'
            f'background:repeating-linear-gradient(90deg,{t}),repeating-linear-gradient(0deg,{t})"></div>')

def rond_h(d, fond=LIGNE, encre='#fff', num='07'):
    return (f'<div style="width:{d}px;height:{d}px;border-radius:50%;background:{fond};color:{encre};display:flex;flex-direction:column;'
            f'align-items:center;justify-content:center;line-height:1;font-weight:700"><span style="font-size:{d * 0.42:.0f}px">H</span>'
            f'<span style="font-size:{d * 0.26:.0f}px">{num}</span></div>')

# ── les pictogrammes (traits simples, dans un carré de 100) ──
P_MAIN = ('<path d="M38 88 L38 46 Q38 40 44 40 Q50 40 50 46 L50 30 Q50 24 56 24 Q62 24 62 30 L62 44 Q62 38 68 38 Q74 38 74 44 L74 70 '
          'Q74 88 58 88 Z" fill="#111"/>')
P_PERSONNE = '<circle cx="50" cy="16" r="9" fill="#111"/><path d="M40 30 H60 L64 62 H56 L54 94 H46 L44 62 H36 Z" fill="#111"/>'
P_AGE = ('<circle cx="44" cy="15" r="9" fill="#111"/><path d="M34 28 H54 L60 60 H52 L50 94 H42 L40 60 H32 Z" fill="#111"/>'
         '<path d="M62 46 L70 94" stroke="#111" stroke-width="5" stroke-linecap="round"/>')
P_ENCEINTE = '<circle cx="46" cy="15" r="9" fill="#111"/><path d="M38 28 H56 Q72 44 64 62 H56 L54 94 H44 L42 62 H34 Z" fill="#111"/>'
P_BLESSE = ('<circle cx="50" cy="15" r="9" fill="#111"/><path d="M40 28 H60 L62 62 H54 L52 94 H44 L42 62 H38 Z" fill="#111"/>'
            '<path d="M24 40 L30 94 M76 40 L70 94" stroke="#111" stroke-width="5" stroke-linecap="round"/>')
P_ENFANT = ('<circle cx="40" cy="15" r="9" fill="#111"/><path d="M30 28 H50 L54 62 H46 L44 94 H36 L34 62 H28 Z" fill="#111"/>'
            '<circle cx="68" cy="46" r="7" fill="#111"/><path d="M60 56 H76 L78 74 H72 L70 94 H64 L62 74 H58 Z" fill="#111"/>')
P_FAUTEUIL = ('<circle cx="42" cy="14" r="9" fill="#fff"/><path d="M38 26 V56 H66 L76 84" stroke="#fff" stroke-width="9" fill="none" '
              'stroke-linecap="round" stroke-linejoin="round"/><path d="M30 46 A26 26 0 1 0 66 76" stroke="#fff" stroke-width="7" fill="none"/>')
P_CAMERA = ('<path d="M14 34 H66 L80 26 V74 L66 66 H14 Z" fill="#111"/><circle cx="34" cy="50" r="8" fill="#fff"/>'
            '<path d="M40 82 V94 M28 94 H52" stroke="#111" stroke-width="5"/>')
P_EXTINCTEUR = ('<rect x="36" y="30" width="28" height="62" rx="9" fill="#fff"/><rect x="42" y="16" width="16" height="16" fill="#fff"/>'
                '<path d="M58 22 H76 L84 34" stroke="#fff" stroke-width="5" fill="none"/>')
P_LEVIER = ('<rect x="20" y="20" width="60" height="60" rx="6" fill="none" stroke="#fff" stroke-width="5"/>'
            '<path d="M50 30 V62" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M36 58 L50 74 L64 58" stroke="#fff" '
            'stroke-width="6" fill="none"/>')

# ── les affiches (346 × 234) ──
def pub_akane():
    tasse = svg(110, 100, '<path d="M14 30 H76 V62 Q76 86 45 86 Q14 86 14 62 Z" fill="#EFE3C4"/><path d="M76 40 Q98 40 98 54 Q98 68 76 66" '
                'stroke="#EFE3C4" stroke-width="7" fill="none"/><path d="M30 8 Q36 16 30 24 M46 6 Q52 14 46 22 M62 8 Q68 16 62 24" '
                'stroke="#EFE3C4" stroke-width="4" fill="none"/><rect x="4" y="90" width="92" height="6" rx="3" fill="#EFE3C4"/>')
    return face('pub1', 346, 234, 'position:relative;background:linear-gradient(160deg,#8E1C15,#5E0F0B)',
        pos(22, 20, 210, 20, 'font-size:14px;letter-spacing:5px;color:#F2B9A8', 'SINCE 1987') +
        pos(22, 44, 230, 92, f'font-size:44px;font-weight:700;color:{CREME};line-height:1', 'KISSA<br>AKANE') +
        pos(22, 138, 220, 50, f'font-size:15px;color:{CREME};line-height:1.35', 'Siphon coffee, thick toast,<br>a quiet corner upstairs.') +
        pos(214, 40, 110, 100, '', tasse) +
        pos(0, 196, 346, 38, f'background:{CREME};color:#5E0F0B;font-size:13px;display:flex;align-items:center;padding-left:22px;'
            'letter-spacing:1px;box-sizing:border-box', 'Hakoniwa-dori 2-14 · Exit B · 7:00–22:00'))

def pub_hibana():
    canette = svg(90, 170, '<rect x="14" y="14" width="62" height="146" rx="12" fill="#F4F1EA"/><rect x="20" y="6" width="50" height="12" rx="5" '
                  'fill="#D9D4C8"/><rect x="14" y="54" width="62" height="58" fill="#C3150E"/><text x="45" y="90" font-size="16" '
                  'font-weight="700" fill="#fff" text-anchor="middle" font-family="DIN Alternate">HIBANA</text>'
                  '<circle cx="45" cy="132" r="9" fill="#E7A21E"/>')
    return face('pub2', 346, 234, 'position:relative;background:linear-gradient(160deg,#E2231A 0%,#A3120D 70%,#6E0A08 100%)',
        pos(22, 24, 230, 60, 'font-size:56px;font-weight:700;color:#FFF;letter-spacing:4px;line-height:1', 'HIBANA') +
        pos(22, 92, 220, 60, 'font-size:22px;color:#FFE7C2;line-height:1.2', 'Yuzu soda.<br>Ice cold, all night.') +
        pos(22, 180, 220, 40, 'font-size:12px;color:#FFD9CC;letter-spacing:2px', 'ON EVERY PLATFORM · ¥160') +
        pos(240, 34, 90, 170, '', canette))

def pub_studio():
    return face('pub3', 346, 234, f'position:relative;background:{LIGNE}',
        pos(22, 20, 230, 24, 'font-size:14px;letter-spacing:5px;color:#D8F1E4', 'NEXT DEPARTURE') +
        pos(22, 46, 240, 90, 'font-size:40px;font-weight:700;color:#fff;line-height:1.02', 'February<br>project') +
        pos(22, 140, 300, 30, 'font-size:20px;color:#fff', '2 seats left on board') +
        pos(0, 184, 346, 50, 'background:#0E3B2C;display:flex;align-items:center;padding-left:22px;font-size:14px;color:#D8F1E4;'
            'letter-spacing:1px;box-sizing:border-box', 'Book a call at the studio, Exit C →') +
        pos(262, 24, 64, 64, '', rond_h(64, '#fff', LIGNE, '07')))

def pub_sorakaze():
    monts = svg(346, 110, '<path d="M0 110 L70 40 L120 78 L190 18 L260 84 L300 56 L346 92 V110 Z" fill="#E8F4FF" opacity="0.9"/>'
                '<path d="M190 18 L206 34 L196 32 L188 40 L178 30 Z" fill="#fff"/>')
    return face('pub4', 346, 234, 'position:relative;background:linear-gradient(180deg,#1E6FB8 0%,#4AA3DF 60%,#BFE3FA 100%)',
        pos(22, 22, 300, 50, 'font-size:40px;font-weight:700;color:#fff;letter-spacing:6px;line-height:1', 'SORAKAZE') +
        pos(22, 70, 300, 30, 'font-size:17px;color:#E8F4FF', 'Mountain water, nothing added.') +
        pos(0, 124, 346, 110, '', monts) +
        pos(22, 200, 300, 24, 'font-size:13px;color:#1E6FB8;letter-spacing:2px;font-weight:700', '500 ML · ¥120'))

# ── les écrans au-dessus des portes (360 × 309) ──
def ecran_gare():
    return face('ecran1', 360, 309, 'position:relative;background:#0B1220',
        pos(0, 0, 360, 52, f'background:{LIGNE};display:flex;align-items:center;padding-left:16px;font-size:20px;font-weight:700;color:#fff;'
            'box-sizing:border-box', 'Hotaru Line · for Kazemori') +
        pos(18, 68, 300, 24, 'font-size:17px;color:#9ED0FF', 'Now stopping at') +
        pos(18, 98, 250, 70, 'font-size:52px;font-weight:700;color:#fff;line-height:1', 'Hakoniwa') +
        pos(274, 90, 70, 70, '', rond_h(70)) +
        pos(18, 182, 330, 24, 'font-size:16px;color:#C9D6E6', 'Exits A · B · C — Hakoniwa-dori, Park') +
        pos(0, 230, 360, 79, 'background:#14213A;display:flex;align-items:center;padding-left:18px;font-size:22px;font-weight:700;color:#FFD34D;'
            'box-sizing:border-box', 'Doors open on this side'))

def ecran_ligne():
    x0, x1 = 30, 330; pas = (x1 - x0) / (len(GARES) - 1); points = ''
    for i, (code, nom) in enumerate(GARES):
        x = x0 + i * pas; ici = code == 'H07'; passe = i < 6
        c = '#FFD34D' if ici else ('#4A5568' if passe else LIGNE); r = 11 if ici else 7
        points += pos(round(x - r), 150 - r, 2 * r, 2 * r, f'border-radius:50%;background:{c};box-shadow:0 0 0 3px #0B1220')
        points += pos(round(x - 9), 172, 18, 130, f'writing-mode:vertical-rl;font-size:{16 if ici else 14}px;'
                      f'color:{"#fff" if ici else ("#7A8699" if passe else "#C9D6E6")};font-weight:{700 if ici else 400};white-space:nowrap', nom)
        points += pos(round(x - 18), 118, 36, 16, f'text-align:center;font-size:11px;color:{"#FFD34D" if ici else "#7A8699"}', code)
    k = round(6 / 7 * 100)
    return face('ecran2', 360, 309, 'position:relative;background:#0B1220',
        pos(0, 0, 360, 52, f'background:{LIGNE};display:flex;align-items:center;padding-left:16px;font-size:20px;font-weight:700;color:#fff;'
            'box-sizing:border-box', 'Hotaru Line') +
        pos(16, 66, 330, 30, 'font-size:16px;color:#9ED0FF', 'Next: <b style="color:#fff">Kazemori</b> · 2 min') +
        pos(x0, 147, x1 - x0, 6, f'background:linear-gradient(90deg,#4A5568 0 {k}%,{LIGNE} {k}%)') + points)

def bandeau():
    return face('bandeau', 794, 85, 'position:relative;background:#050505',
        pos(18, 0, 160, 85, 'display:flex;align-items:center;font-size:40px;font-weight:700;color:#1FA05A;letter-spacing:3px', 'LOCAL') +
        pos(190, 0, 600, 85, 'display:flex;align-items:center;font-size:44px;font-weight:700;color:#FF8A1E;letter-spacing:4px;white-space:nowrap',
            'for Kazemori · Next H08') + diodes(5))

def blanc(nom, w, h, contenu, fond='#F4F4F0'):
    return face(nom, w, h, f'position:relative;background:{fond}', contenu)

def petites():
    out = []
    out.append(blanc('camera', 200, 73,
        pos(8, 8, 56, 56, '', svg(56, 56, P_CAMERA, '0 0 100 100')) +
        pos(70, 10, 124, 54, 'font-size:15px;font-weight:700;color:#111;line-height:1.15', 'CCTV<br><span style="font-weight:400;font-size:12px">'
            'Recording in this car</span>')))
    out.append(face('passage', 63, 269, 'position:relative;background:#FFD21E',
        pos(0, 0, 63, 269, 'background:repeating-linear-gradient(45deg,#111 0 10px,transparent 10px 20px)') +
        pos(9, 12, 45, 245, 'background:#FFD21E;writing-mode:vertical-rl;display:flex;align-items:center;justify-content:center;'
            'font-size:13px;font-weight:700;color:#111;letter-spacing:1px;white-space:nowrap', 'NO CROSSING WHILE RUNNING')))
    out.append(blanc('interphone', 126, 55,
        pos(6, 6, 118, 22, 'font-size:10px;font-weight:700;color:#C3150E;white-space:nowrap', 'EMERGENCY INTERCOM') +
        pos(6, 22, 114, 30, 'font-size:10px;color:#222;line-height:1.2', 'Press and speak<br>to the crew')))
    out.append(face('secours', 83, 95, 'position:relative;background:#C3150E',
        pos(16, 4, 50, 50, '', svg(50, 50, P_LEVIER, '0 0 100 100')) +
        pos(2, 54, 79, 40, 'text-align:center;font-size:10px;font-weight:700;color:#fff;line-height:1.15', 'EMERGENCY<br>DOOR RELEASE')))
    out.append(face('extincteur', 89, 83, 'position:relative;background:#C3150E',
        pos(4, 4, 46, 75, '', svg(46, 75, P_EXTINCTEUR, '20 10 70 90')) +
        pos(46, 24, 42, 40, 'font-size:13px;font-weight:700;color:#fff;line-height:1.1', 'FIRE<br>EXT.')))
    out.append(face('doigts', 95, 95, 'position:relative;background:#FFD21E;border-radius:50%',
        pos(22, 8, 50, 50, '', svg(50, 50, P_MAIN + '<path d="M86 10 V92" stroke="#111" stroke-width="6"/>', '0 0 100 100')) +
        pos(4, 58, 87, 30, 'text-align:center;font-size:11px;font-weight:700;color:#111;line-height:1.1', 'MIND YOUR<br>FINGERS'), True))
    out.append(face('appui', 95, 95, 'position:relative;background:#fff;border-radius:50%;border:6px solid #C3150E;box-sizing:border-box',
        pos(18, 6, 46, 46, '', svg(46, 46, P_PERSONNE + '<path d="M70 4 V96" stroke="#111" stroke-width="6"/>'
                                   '<path d="M8 8 L92 92" stroke="#C3150E" stroke-width="10"/>', '0 0 100 100')) +
        pos(0, 52, 83, 30, 'text-align:center;font-size:10px;font-weight:700;color:#111;line-height:1.1', 'DO NOT LEAN<br>ON DOORS'), True))
    pictos = ''.join(pos(8 + i * 45, 50, 42, 42, '', svg(42, 42, p, '0 0 100 100')) for i, p in enumerate((P_AGE, P_ENCEINTE, P_BLESSE, P_ENFANT)))
    out.append(face('prioritaire', 210, 210, 'position:relative;background:#fff;border:8px solid #E7A21E;box-sizing:border-box',
        pos(0, 10, 194, 34, 'text-align:center;font-size:23px;font-weight:700;color:#111;letter-spacing:2px', 'PRIORITY SEAT') + pictos +
        pos(4, 104, 186, 86, 'text-align:center;font-size:13px;color:#222;line-height:1.3',
            'Please offer this seat to<br>older passengers, pregnant<br>passengers, the injured<br>and those with small children')))
    out.append(face('places', 302, 82, 'position:relative;background:#E7A21E',
        pos(0, 6, 302, 40, 'text-align:center;font-size:28px;font-weight:700;color:#111;letter-spacing:3px', 'PRIORITY SEATS') +
        pos(0, 46, 302, 30, 'text-align:center;font-size:13px;color:#111', 'Please switch your phone to silent mode')))
    out.append(face('sos', 85, 79, 'position:relative;background:#fff',
        pos(12, 4, 60, 60, 'border-radius:50%;background:#C3150E;display:flex;align-items:center;justify-content:center;font-size:24px;'
            'font-weight:700;color:#fff', 'SOS') +
        pos(0, 64, 85, 14, 'text-align:center;font-size:9px;color:#222', 'EMERGENCY ONLY')))
    out.append(face('fauteuil', 247, 59, 'position:relative;background:#1E5AA8',
        pos(6, 5, 49, 49, '', svg(49, 49, P_FAUTEUIL, '0 0 100 100')) +
        pos(62, 6, 180, 50, 'font-size:14px;font-weight:700;color:#fff;line-height:1.2', 'Wheelchair &amp;<br>pushchair space')))
    out.append(face('clim', 252, 60, 'position:relative;background:#06101A',
        pos(12, 0, 240, 60, 'display:flex;align-items:center;font-size:24px;font-weight:700;color:#7CF0A6;letter-spacing:2px;white-space:nowrap',
            'CAR 24°C · RH 48%') + diodes(4)))
    out.append(face('attention', 101, 25, 'position:relative;background:repeating-linear-gradient(45deg,#111 0 6px,#FFD21E 6px 12px)',
        pos(16, 3, 69, 19, 'background:#FFD21E;text-align:center;font-size:13px;font-weight:700;color:#111;line-height:19px', 'CAUTION')))
    for n in (1, 2):
        out.append(face(f'plaque_{n}', 393, 111, 'position:relative;background:linear-gradient(180deg,#E9EAEA,#C9CBCC)',
            pos(0, 0, 393, 10, f'background:{LIGNE}') +
            pos(20, 14, 240, 90, 'font-size:76px;font-weight:700;color:#1A1A1A;letter-spacing:6px;line-height:90px', f'710{n}') +
            pos(262, 28, 124, 70, 'font-size:13px;color:#333;line-height:1.35', f'HOTARU LINE<br>CAR {n} OF 2<br>Kazemori Works 2019')))
    return out

def cab_vitesse():
    """L'écran du conducteur, à gauche : la vitesse (un cadran), l'effort, la pression du frein."""
    arc = svg(220, 200, '<path d="M30 150 A85 85 0 1 1 190 150" stroke="#2A3A4F" stroke-width="16" fill="none"/>'
              '<path d="M30 150 A85 85 0 0 1 64 52" stroke="#3FE08A" stroke-width="16" fill="none"/>'
              + ''.join(f'<text x="{110 + 100 * math.cos(math.radians(215 - k * 25))}" '
                        f'y="{105 - 100 * math.sin(math.radians(215 - k * 25))}" font-size="13" fill="#9FB3C8" '
                        f'text-anchor="middle" font-family="DIN Alternate">{k * 10}</text>' for k in range(11))
              + '<text x="110" y="118" font-size="46" font-weight="700" fill="#fff" text-anchor="middle" font-family="DIN Alternate">0</text>'
              '<text x="110" y="140" font-size="13" fill="#9FB3C8" text-anchor="middle" font-family="DIN Alternate">km/h</text>')
    return face('cab_vitesse', 420, 270, 'position:relative;background:#0A1018',
        pos(0, 0, 420, 30, 'background:#162233;color:#9FB3C8;font-size:14px;line-height:30px;padding-left:10px;box-sizing:border-box',
            'H 7101 · ATC 45 · DOORS CLOSED') + pos(10, 40, 220, 200, '', arc) +
        pos(250, 50, 160, 200, 'font-size:15px;color:#9FB3C8;line-height:1.9',
            'BC <b style="color:#fff">320</b> kPa<br>MR <b style="color:#fff">780</b> kPa<br>LINE <b style="color:#fff">750</b> V<br>'
            '<span style="color:#3FE08A">● READY</span>'))

def cab_ligne():
    """L'écran du conducteur, à droite : la ligne, la prochaine station, l'heure."""
    return face('cab_ligne', 420, 270, 'position:relative;background:#0A1018',
        pos(0, 0, 420, 30, f'background:{LIGNE};color:#fff;font-size:14px;font-weight:700;line-height:30px;padding-left:10px;box-sizing:border-box',
            'HOTARU LINE · LOCAL for Kazemori') +
        pos(14, 44, 300, 22, 'font-size:15px;color:#9FB3C8', 'Stopped at') +
        pos(14, 66, 300, 50, 'font-size:40px;font-weight:700;color:#fff', 'Hakoniwa H07') +
        pos(14, 126, 392, 6, f'background:linear-gradient(90deg,#4A5568 0 70%,{LIGNE} 70%)') +
        pos(14, 144, 392, 24, 'font-size:15px;color:#C9D6E6', 'Next: Kazemori H08 · dep. 18:42:30') +
        pos(14, 200, 392, 50, 'font-size:15px;color:#FFD34D;line-height:1.5', 'Doors: platform side (left)<br>Stop mark: 2-car'))

# ── dehors, pour chaque livrée ──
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
    """L'insigne de la ligne, sur la porte de secours : le rond, H et le numéro de la station de rattachement."""
    fond = '#F2F2EE' if var != 'C' else LIGNE
    encre = LIGNE if var != 'C' else '#fff'
    return face('insigne', 200, 200, f'position:relative;border-radius:50%;border:18px solid {encre};box-sizing:border-box;background:{fond}',
                pos(0, 22, 164, 100, f'text-align:center;font-size:96px;font-weight:700;color:{encre}', 'H') +
                pos(0, 112, 164, 40, f'text-align:center;font-size:30px;font-weight:700;color:{encre};letter-spacing:2px', '07'), True)

def numero(var, n):
    """Le numéro de la voiture, peint sur la face avant et sur les flancs (sur fond transparent)."""
    encre = '#1A1A1A' if var != 'C' else '#F4F4F0'
    return face(f'numero_{n}', 360, 90, 'position:relative',
                pos(0, 0, 360, 90, f'text-align:center;font-size:72px;font-weight:700;color:{encre};letter-spacing:4px;line-height:90px',
                    f'{"H" if var == "C" else "7"}10{n}'), True)

def page(dossier, faces, echelle):
    out = RACINE / f'ville/textures/quai_rame/{dossier}'; out.mkdir(parents=True, exist_ok=True)
    html = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:transparent;display:flex;flex-wrap:wrap;'
            'gap:20px;width:1400px}.face{position:relative;overflow:hidden;box-sizing:border-box;flex:none}</style></head><body>'
            + ''.join(faces) + '</body></html>')
    (out / 'faces.html').write_text(html)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), str(echelle)], check=True)

page('commun', [pub_akane(), pub_hibana(), pub_studio(), pub_sorakaze(), ecran_gare(), ecran_ligne(), bandeau(), cab_vitesse(), cab_ligne()]
     + petites(), 4)
for var in 'ABC':
    page(var, [girouette(var, 1100, 170), girouette(var, 540, 130), insigne(var), numero(var, 1), numero(var, 2)], 2)
