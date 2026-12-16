# Les faces imprimées de la rame du quai (scène 5, élément 7). 1 px = 1 mm. La ligne Hotaru (H, son vert), la rame va vers
# Kazemori ; la station : Hakoniwa (H 07), entre Shiomachi et Kazemori. Des textes à nous, en anglais, nos marques (le café
# Kissa Akane, les sodas Hibana, l'eau Sorakaze), et les disponibilités du studio (ville/plan.md : « prochain départ »).
#   commun   la signalétique de la voiture, redessinée sur les plaques du modèle (Subway, Monokuma_) : les six affiches (les
#            quatre de la voussure, et deux pour les cadres vides des murs),
#            les deux écrans au-dessus des portes (la station, le plan de la ligne), le bandeau à diodes de la cloison, les
#            autocollants des portes (les doigts, ne pas s'appuyer), la poignée de secours, l'interphone, le SOS, l'extincteur,
#            la caméra, les places prioritaires, l'espace fauteuil, la température, l'intercirculation, les plaques des numéros ;
#            l'usure de l'intérieur A (un morpion gravé, un tag au feutre, trois autocollants) ; les séries d'affiches des thèmes
#            D (la ligne), E (la nuit) et F (le studio : une affiche par projet, d'après ville/plan.md) ;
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
def affiche_descente():
    """Une affiche de la ligne, dans les cadres du mur : laisser descendre d'abord (un pictogramme)."""
    fleches = svg(150, 150, '<rect x="10" y="20" width="130" height="110" rx="6" fill="none" stroke="#1A1A1A" stroke-width="6"/>'
                  '<path d="M75 20 V130" stroke="#1A1A1A" stroke-width="4"/>'
                  '<path d="M40 75 H6 M18 62 L6 75 L18 88" stroke="#C3150E" stroke-width="7" fill="none" stroke-linecap="round"/>'
                  '<path d="M110 75 H144 M132 62 L144 75 L132 88" stroke="#C3150E" stroke-width="7" fill="none" stroke-linecap="round"/>'
                  '<circle cx="40" cy="50" r="9" fill="#1A1A1A"/><path d="M32 64 H48 L50 104 H30 Z" fill="#1A1A1A"/>'
                  '<circle cx="110" cy="50" r="9" fill="#1A1A1A"/><path d="M102 64 H118 L120 104 H100 Z" fill="#1A1A1A"/>')
    return face('affiche5', 360, 240, 'position:relative;background:#F1E7CF',
        pos(0, 0, 360, 14, f'background:{LIGNE}') +
        pos(20, 34, 170, 40, 'font-size:26px;font-weight:700;color:#1A1A1A;line-height:1.05', 'Let them<br>off first') +
        pos(20, 112, 170, 60, 'font-size:14px;color:#333;line-height:1.35', 'Stand clear of the doors<br>and wait for passengers<br>to step off the train.') +
        pos(196, 44, 150, 150, '', fleches) +
        pos(20, 208, 320, 20, 'font-size:11px;color:#666;letter-spacing:2px', 'HOTARU LINE · KAZEMORI RAILWAYS'))

def affiche_marche():
    """Une affiche d'événement : le marché de nuit de Kazemori (lanternes, à plat, des couleurs de sérigraphie)."""
    lanternes = ''.join(f'<g transform="translate({x},{y})"><path d="M0 0 V10" stroke="#1A1A1A" stroke-width="2"/>'
                        f'<ellipse cx="0" cy="26" rx="15" ry="18" fill="{c}"/><rect x="-7" y="6" width="14" height="4" fill="#1A1A1A"/>'
                        f'<rect x="-7" y="42" width="14" height="4" fill="#1A1A1A"/></g>'
                        for x, y, c in ((30, 6, '#E2231A'), (80, 20, '#F4C21E'), (130, 4, '#E2231A'), (180, 18, '#F08A24')))
    return face('affiche6', 360, 240, 'position:relative;background:#1E2A44',
        pos(150, 0, 210, 80, '', svg(210, 80, '<path d="M0 6 Q105 34 210 4" stroke="#F1E7CF" stroke-width="2" fill="none"/>' + lanternes)) +
        pos(20, 26, 200, 24, 'font-size:13px;letter-spacing:4px;color:#F4C21E', 'EVERY FRIDAY') +
        pos(20, 84, 330, 90, 'font-size:40px;font-weight:700;color:#F1E7CF;line-height:1', 'Kazemori<br>night market') +
        pos(20, 186, 330, 40, 'font-size:14px;color:#F08A24;line-height:1.35', '18:00 – late · street food, records, prints<br>H08 Kazemori, Exit A'))

def affiche(nom, fond, encre, accent, surtitre, titre, texte, pied, picto='', titre_px=38):
    """Une affiche des cadres du mur (360 × 240), d'une même mise en page pour une série : le filet, le surtitre, le titre, le
    texte, le pied, un pictogramme à droite."""
    return face(nom, 360, 240, f'position:relative;background:{fond}',
        pos(0, 0, 360, 12, f'background:{accent}') +
        pos(20, 26, 200, 20, f'font-size:12px;letter-spacing:4px;color:{accent}', surtitre) +
        pos(20, 50, 210, 100, f'font-size:{titre_px}px;font-weight:700;color:{encre};line-height:1.02', titre) +
        pos(20, 150, 210, 50, f'font-size:14px;color:{encre};opacity:0.85;line-height:1.35', texte) +
        pos(20, 212, 330, 18, f'font-size:10px;letter-spacing:2px;color:{encre};opacity:0.6', pied) +
        pos(232, 46, 112, 150, '', svg(112, 150, picto)))

def series():
    """Les affiches des thèmes D (la ligne), E (la nuit), F (le studio : ses projets)."""
    noir, creme = '#1A1A1A', '#F1E7CF'
    gares = ''.join(f'<circle cx="{14 + i * 12}" cy="70" r="{6 if c == "H07" else 3.5}" fill="{"#F4C21E" if c == "H07" else "#fff"}"/>'
                    for i, (c, n) in enumerate(GARES))
    out = [affiche('d_carte', LIGNE, '#fff', '#F4C21E', 'HOTARU LINE', 'Eight stops,<br>one line', 'H01 Minatohama → H08 Kazemori<br>You are at H07 Hakoniwa.',
                   'KAZEMORI RAILWAYS', f'<path d="M14 70 H98" stroke="#fff" stroke-width="4"/>{gares}'
                   '<text x="56" y="104" font-size="13" fill="#F4C21E" text-anchor="middle" font-family="DIN Alternate">H07</text>'),
           affiche('d_ecart', creme, noir, '#E7A21E', 'PLEASE', 'Mind<br>the gap', 'Step over the gap between<br>the train and the platform.',
                   'HOTARU LINE · KAZEMORI RAILWAYS', '<rect x="8" y="96" width="44" height="30" fill="#1A1A1A"/><rect x="66" y="96" width="44" height="30" fill="#1A1A1A"/>'
                   '<path d="M52 96 V126 M66 96 V126" stroke="#E7A21E" stroke-width="4"/><path d="M30 86 Q40 52 74 60 L88 86 Z" fill="#C3150E"/>'),
           affiche('e_radio', '#6E0F0B', creme, '#F4C21E', 'LATE NIGHT RADIO', 'Kazemori<br>FM 81.3', '23:00 – 3:00, every night.<br>Records, rain and the last trains.',
                   'ON AIR FROM KAZEMORI', '<rect x="20" y="60" width="76" height="52" rx="8" fill="#F1E7CF"/><circle cx="44" cy="86" r="14" fill="#6E0F0B"/>'
                   '<rect x="66" y="74" width="20" height="5" fill="#6E0F0B"/><rect x="66" y="86" width="20" height="5" fill="#6E0F0B"/><path d="M40 60 L80 24" stroke="#F1E7CF" stroke-width="4"/>'
                   '<path d="M86 22 Q96 30 92 42 M94 12 Q110 28 102 48" stroke="#F4C21E" stroke-width="4" fill="none"/>'),
           affiche('e_jazz', '#14304F', creme, '#7FC4E8', 'JAZZ KISSA', 'Blue<br>Lantern', 'Live trio, Friday and Saturday.<br>Shiomachi 3-8, Exit A.',
                   'RECORDS ALL WEEK · 19:00 – 1:00', '<path d="M56 6 V18" stroke="#F1E7CF" stroke-width="3"/><ellipse cx="56" cy="62" rx="40" ry="46" fill="#7FC4E8"/>'
                   '<rect x="38" y="16" width="36" height="8" fill="#F1E7CF"/><rect x="38" y="104" width="36" height="8" fill="#F1E7CF"/>'
                   '<path d="M30 62 H82 M34 42 H78 M34 82 H78" stroke="#14304F" stroke-width="3"/>'),
           face('e_dernier', 360, 240, f'position:relative;background:{creme}',
                pos(0, 0, 360, 12, f'background:{LIGNE}') + pos(20, 26, 320, 20, f'font-size:12px;letter-spacing:4px;color:{LIGNE}', 'H07 HAKONIWA') +
                pos(20, 48, 320, 44, f'font-size:34px;font-weight:700;color:{noir}', 'Last trains') +
                pos(20, 104, 320, 90, f'font-size:18px;color:{noir};line-height:1.6',
                    '→ Kazemori <b style="float:right">0:42</b><br>← Shiomachi <b style="float:right">0:38</b><br>'
                    '<span style="font-size:13px;color:#555">Fridays: one more train, 1:12</span>') +
                pos(20, 212, 330, 18, 'font-size:10px;letter-spacing:2px;color:#777', 'HOTARU LINE · KAZEMORI RAILWAYS'))]
    pied = 'A STUDIO PROJECT · SEE IT AT THE LAB'
    for nom, fond, encre, accent, sur, titre, texte, picto in (
            ('f_restaurant', '#F1E7CF', noir, '#C3150E', 'RESTAURANT PLAN', 'The dining<br>room, live', 'Tables, waits and orders<br>on a 3D map of the room.',
             '<path d="M56 30 L104 58 L56 86 L8 58 Z" fill="none" stroke="#1A1A1A" stroke-width="3"/><path d="M56 86 V126 M104 58 V98 M8 58 V98 M8 98 L56 126 L104 98" stroke="#1A1A1A" stroke-width="3" fill="none"/>'
             '<ellipse cx="40" cy="58" rx="9" ry="5" fill="#C3150E"/><ellipse cx="66" cy="50" rx="9" ry="5" fill="#2E8B6E"/><ellipse cx="66" cy="68" rx="9" ry="5" fill="#C3150E"/>'),
            ('f_fauxvegas', '#2A0E3A', '#FCE7FF', '#FF4FA3', 'FAUXVEGAS', 'All the<br>neon', 'A casino you can only<br>visit after dark.',
             '<path d="M56 14 L68 50 L106 50 L76 72 L88 108 L56 86 L24 108 L36 72 L6 50 L44 50 Z" fill="none" stroke="#FF4FA3" stroke-width="5"/>'
             '<circle cx="56" cy="64" r="8" fill="#F4C21E"/>'),
            ('f_fitness', '#101010', '#F4F4F0', '#F4C21E', 'FITCHALLENGE', 'Lift,<br>log, repeat', 'A session assistant for<br>the weights room.',
             '<rect x="6" y="50" width="14" height="44" rx="3" fill="#F4C21E"/><rect x="92" y="50" width="14" height="44" rx="3" fill="#F4C21E"/>'
             '<rect x="20" y="58" width="8" height="28" fill="#F4F4F0"/><rect x="84" y="58" width="8" height="28" fill="#F4F4F0"/><rect x="28" y="68" width="56" height="8" fill="#F4F4F0"/>'),
            ('f_speakloop', '#E8F1FA', noir, '#1E6FB8', 'SPEAKLOOP', 'Speak it,<br>loop it', 'A language school<br>that starts by talking.',
             '<rect x="6" y="24" width="68" height="44" rx="12" fill="#1E6FB8"/><path d="M20 68 L18 84 L36 68" fill="#1E6FB8"/>'
             '<rect x="40" y="76" width="66" height="40" rx="12" fill="#F4C21E"/><path d="M92 116 L96 130 L80 116" fill="#F4C21E"/>'),
            ('f_myflix', '#1A1A1A', '#F4F4F0', '#E2231A', 'MYFLIX', 'Tonight’s<br>screening', 'The films you saved,<br>in one place.',
             '<rect x="14" y="14" width="84" height="120" fill="#F4F4F0"/>' + ''.join(f'<rect x="18" y="{20 + k * 18}" width="8" height="10" fill="#1A1A1A"/><rect x="86" y="{20 + k * 18}" width="8" height="10" fill="#1A1A1A"/>' for k in range(6))
             + '<rect x="32" y="30" width="48" height="36" fill="#E2231A"/><rect x="32" y="80" width="48" height="36" fill="#E2231A"/>'),
            ('f_homeservice', '#F4C21E', noir, '#1A1A1A', 'HOMESERVICE', 'Fixed by<br>Friday', 'Book a repair at home,<br>follow it to the end.',
             '<path d="M30 110 L72 68" stroke="#1A1A1A" stroke-width="14" stroke-linecap="round"/><circle cx="82" cy="54" r="22" fill="#1A1A1A"/>'
             '<path d="M82 32 L82 54 L100 46" stroke="#F4C21E" stroke-width="10" fill="none"/>')):
        out.append(affiche(nom, fond, encre, accent, sur, titre, texte, pied, picto, 36))
    return out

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

def usure():
    """L'usure de l'intérieur A (d'après l'image donnée par l'utilisateur) : un morpion gravé dans l'inox d'une porte, un petit
    tag au feutre, trois autocollants au-dessus de la porte. Sans coulures ; des textes à nous."""
    rayure = 'stroke="rgba(235,232,225,0.85)" stroke-width="3.2" stroke-linecap="round" fill="none"'
    morpion = svg(160, 160, f'<path d="M58 18 L54 142 M104 16 L100 140 M16 58 L144 54 M18 104 L142 100" {rayure}/>'
                  f'<path d="M24 22 L46 46 M46 22 L24 46 M112 66 L134 90 M134 66 L112 90 M66 110 L88 134 M88 110 L66 134" {rayure}/>'
                  f'<circle cx="80" cy="34" r="12" {rayure}/><circle cx="34" cy="80" r="12" {rayure}/><circle cx="124" cy="124" r="12" {rayure}/>')
    return [face('morpion', 160, 160, 'position:relative', morpion, True),
            face('tag', 300, 90, 'position:relative',
                 pos(16, 0, 284, 90, "font-family:'Marker Felt';font-size:50px;color:rgba(28,22,40,0.9);transform:rotate(-4deg);"
                     'line-height:90px;white-space:nowrap', 'nami &amp; kaze'), True),
            face('autocollant1', 80, 80, 'position:relative;border-radius:50%;background:#C3150E',
                 pos(0, 0, 80, 80, 'text-align:center;line-height:80px;font-size:17px;font-weight:700;color:#fff;letter-spacing:1px', 'HIBANA'), True),
            face('autocollant2', 130, 60, 'position:relative;background:#F2E6C8;border:3px solid #1A1A1A;box-sizing:border-box',
                 pos(6, 4, 118, 26, 'font-size:17px;font-weight:700;color:#1A1A1A;letter-spacing:1px', 'KAZEMORI FM') +
                 pos(6, 30, 118, 22, 'font-size:13px;color:#C3150E', '81.3 · late night radio')),
            face('autocollant3', 70, 70, 'position:relative;border-radius:50%;background:#F4C21E',
                 pos(0, 0, 70, 70, '', svg(70, 70, '<circle cx="25" cy="27" r="5" fill="#1A1A1A"/><circle cx="45" cy="27" r="5" fill="#1A1A1A"/>'
                                           '<path d="M18 42 Q35 58 52 42" stroke="#1A1A1A" stroke-width="5" fill="none" stroke-linecap="round"/>')), True)]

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

page('commun', [pub_akane(), pub_hibana(), pub_studio(), pub_sorakaze(), affiche_descente(), affiche_marche(), ecran_gare(), ecran_ligne(), bandeau(), cab_vitesse(), cab_ligne()]
     + petites() + usure() + series(), 4)
for var in 'ABC':
    page(var, [girouette(var, 1100, 170), girouette(var, 540, 130), insigne(var), numero(var, 1), numero(var, 2)], 2)
