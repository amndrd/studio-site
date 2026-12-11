# Les faces imprimées du mobilier du quai (scène 5, élément 4), dans la charte des panneaux de la station (police DIN, brun-noir,
# crème, vert de la ligne Hotaru). 1 px = 1 mm (exportées ×2). Les marques sont inventées : les sodas Hibana, les téléphones
# Namitel et Portline, les boissons Sorakaze (déjà dans la ville). La station : Hakoniwa (H 07), ligne Hotaru, entre Shiomachi et
# Kazemori. Le tableau des départs donne les disponibilités du studio (ville/plan.md) ; l'horloge marque 17 h 42, l'heure de la rue.
#   A  comme la référence : le téléphone mural, l'affiche et les boutons du distributeur à vitrine, le panneau sombre de la
#      station, le tableau à diodes vertes, l'horloge ronde, le panneau « sol glissant » ; pour les modèles de Sketchfab qui les
#      remplacent (quai_modeles.py) : la façade et les touches du distributeur repeint en Hibana, la plaque et la notice du téléphone ;
#   B  Tokyo : le téléphone vert et le téléphone gris, leur enseigne, le caisson blanc de la station, le tableau à diodes orange
#      sous son bandeau, l'horloge, les étiquettes des trois poubelles de tri, le panneau « sol glissant » ;
#   C  Hong Kong : le téléphone sous son auvent et son enseigne, l'écran du distributeur, le panneau noir de la station, les deux
#      écrans des départs, l'horloge numérique, l'étiquette de la poubelle, le panneau « sol glissant ».
# Écrit ville/textures/quai_mobilier/<A|B|C>/*.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/quai_mobilier_faces.py
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
F = "'DIN Alternate'"; FOND, CREME, LIGNE = '#15110e', '#EFE3C4', '#2E8B6E'
HEURE, MINUTE = 17, 42

def face(nom, w, h, style, contenu, transparent=False):
    t = ' data-transparent' if transparent else ''
    return f'<div data-face="{nom}" class="face" style="width:{w}px;height:{h}px;font-family:{F};{style}"{t}>{contenu}</div>'

def pos(x, y, w, h, style='', contenu=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{contenu}</div>'

def clavier(x, y, pas, t, fond, encre, bord='none', r=4):
    out = ''
    for i, k in enumerate('123456789*0#'):
        out += pos(x + (i % 3) * pas, y + (i // 3) * pas, t, t, f'background:{fond};color:{encre};border-radius:{r}px;border:{bord};box-sizing:border-box;'
                   f'display:flex;align-items:center;justify-content:center;font-size:{int(t * 0.55)}px;font-weight:700', k)
    return out

def led(texte, taille, couleur, pas=5):
    """Du texte en diodes : la police, puis une grille de points ronds par-dessus (un masque)."""
    return (f'<span style="font-family:Menlo,monospace;font-weight:700;font-size:{taille}px;color:{couleur};letter-spacing:2px;'
            f'-webkit-mask-image:radial-gradient(circle,#000 58%,transparent 64%);-webkit-mask-size:{pas}px {pas}px;'
            f'text-shadow:0 0 6px {couleur}">{texte}</span>')

def horloge_ronde(nom, d, fond, encre, chiffres=True, transparent=True):
    marques = ''
    for k in range(60):
        long_ = 34 if k % 5 == 0 else 14; ep = 9 if k % 5 == 0 else 3
        marques += pos(d / 2 - ep / 2, 18, ep, long_, f'background:{encre};transform-origin:{ep / 2}px {d / 2 - 18}px;transform:rotate({k * 6}deg)')
    num = ''
    if chiffres:
        import math
        for n in range(1, 13):
            a = math.radians(n * 30); R = d / 2 - 82
            num += pos(d / 2 + R * math.sin(a) - 40, d / 2 - R * math.cos(a) - 30, 80, 60,
                       f'display:flex;align-items:center;justify-content:center;font-size:{int(d * 0.11)}px;font-weight:700;color:{encre}', str(n))
    marque = pos(0, d * 0.64, d, 40, f'text-align:center;font-size:{int(d * 0.045)}px;color:{encre};letter-spacing:4px', 'HOTARU LINE')
    return face(nom, d, d, f'position:relative;background:{fond};border-radius:50%', marques + num + marque, transparent)

def sol_glissant(nom, titre, sous, fond='#F2C318'):
    picto = ('<svg width="200" height="200" viewBox="0 0 100 100"><polygon points="50,4 96,90 4,90" fill="#111"/>'
             f'<polygon points="50,16 86,84 14,84" fill="{fond}"/>'
             '<circle cx="56" cy="36" r="6" fill="#111"/><path d="M52 44 L40 62 L30 66 M52 44 L62 58 L74 54 M46 52 L60 46 M40 62 L48 76"'
             ' stroke="#111" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M22 80 Q50 72 80 80" stroke="#111" stroke-width="3" fill="none"/></svg>')
    return face(nom, 300, 620, f'position:relative;background:{fond}',
                pos(0, 40, 300, 60, 'text-align:center;font-size:46px;font-weight:700;color:#111;letter-spacing:2px', titre) +
                pos(50, 140, 200, 200, '', picto) +
                pos(0, 380, 300, 120, 'text-align:center;font-size:34px;font-weight:700;color:#111;line-height:1.15', sous) +
                pos(0, 560, 300, 30, 'text-align:center;font-size:18px;color:#111;letter-spacing:3px', 'HAKONIWA STATION'))

def bouteille(couleur, etiquette, w=120, h=330):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 40 110"><path d="M15 2 h10 v12 q0 6 6 12 q5 6 5 14 v62 q0 6 -6 6 h-20 q-6 0 -6 -6 v-62'
            f' q0 -8 5 -14 q6 -6 6 -12 z" fill="{couleur}" stroke="#fff" stroke-width="1.2"/>'
            f'<rect x="4" y="50" width="32" height="30" fill="{etiquette}"/></svg>')

# ── A : comme la référence ──
def faces_A():
    out = []
    # le téléphone mural (la face avant du boîtier, 220 × 500)
    out.append(face('telephone', 220, 500, 'position:relative;background:#2B2F31',
        pos(20, 18, 180, 26, f'font-size:22px;font-weight:700;color:{CREME};letter-spacing:5px', 'NAMITEL') +
        pos(20, 56, 180, 56, 'background:#203826;border:4px solid #111;box-sizing:border-box;color:#7CE3A1;font-family:Menlo,monospace;'
            'font-size:15px;padding:8px', 'INSERT CARD<br>OR COINS') +
        pos(20, 126, 90, 34, 'background:#111;border-radius:3px', pos(10, 14, 70, 6, 'background:#000')) +
        pos(120, 126, 80, 34, f'font-size:13px;color:{CREME};line-height:1.2', 'CARD<br>¥10 · ¥100') +
        clavier(34, 182, 52, 44, '#C9CDD0', '#1a1a1a') +
        pos(150, 400, 46, 60, 'background:#8C9196;border-radius:4px', pos(20, 10, 6, 40, 'background:#111')) +
        pos(20, 410, 110, 60, f'font-size:12px;color:{CREME};line-height:1.3', 'LIFT · INSERT<br>DIAL · SPEAK<br>EMERGENCY 110 FREE')))
    # le distributeur à vitrine : l'affiche rétroéclairée (600 × 1350), la colonne des boutons (260 × 700), le bandeau (950 × 120)
    out.append(face('affiche', 600, 1350, 'position:relative;background:linear-gradient(160deg,#E2231A 0%,#A3120D 70%,#6E0A08 100%)',
        pos(40, 60, 520, 200, 'font-size:150px;font-weight:700;color:#FFF;letter-spacing:6px;line-height:1', 'HIBANA') +
        pos(44, 230, 520, 50, 'font-size:40px;color:#FFE7C2;letter-spacing:10px', 'SODA · ICE COLD') +
        pos(150, 380, 300, 800, '', bouteille('#7A1410', '#FFF4E0', 300, 820)) +
        pos(0, 1240, 600, 60, 'text-align:center;font-size:38px;color:#FFF;letter-spacing:4px', 'SPARK YOUR EVENING') +
        pos(-80, 300, 380, 380, 'border-radius:50%;background:radial-gradient(circle,rgba(255,220,180,.35),transparent 70%)')))
    boutons = ''
    for k, (c, prix) in enumerate((('#C0241B', '140'), ('#E0B12C', '140'), ('#2F7FC0', '120'), ('#2E8B4A', '130'), ('#4A2A18', '160'), ('#E6E6E6', '110'))):
        y = 40 + k * 88
        boutons += pos(26, y, 60, 70, f'background:{c};border-radius:6px;border:3px solid #fff')
        boutons += pos(100, y + 8, 130, 54, 'background:#F3F3F3;border-radius:27px;font-size:26px;font-weight:700;color:#B01510;'
                       'display:flex;align-items:center;justify-content:center', f'¥{prix}')
    out.append(face('boutons', 260, 700, 'position:relative;background:#B8150F', boutons +
        pos(26, 590, 208, 80, f'font-size:22px;color:#FFE7C2;line-height:1.3;text-align:center', 'SELECT · COINS<br>¥10 ¥50 ¥100 ¥500')))
    out.append(face('entete', 950, 120, f'position:relative;background:#F5F1E8',
        pos(0, 16, 950, 90, 'text-align:center;font-size:84px;font-weight:700;color:#C3150E;letter-spacing:14px;line-height:1', 'HIBANA')))
    # le distributeur de Sketchfab (ville/outils/blender/quai_modeles.py), repeint en Hibana : sa façade bombée (858 × 1820, de
    # x −50,2 à 35,6 cm et z 2,2 à 184,2 cm ; la trappe de x −15 à 15, z 30 à 45) et ses sept touches (98 × 243, dessinées ×2)
    out.append(face('facade', 858, 1820, 'position:relative;background:linear-gradient(165deg,#E2231A 0%,#B3150F 55%,#7A0C09 100%)',
        pos(0, 0, 858, 26, 'background:#3A0605') +
        pos(60, 110, 740, 200, 'font-size:178px;font-weight:700;color:#FFF;letter-spacing:10px;line-height:1', 'HIBANA') +
        pos(66, 300, 700, 50, 'font-size:44px;color:#FFE7C2;letter-spacing:12px', 'SODA · ICE COLD') +
        pos(110, 400, 640, 640, 'border-radius:50%;background:radial-gradient(circle,rgba(255,226,190,.45),transparent 68%)') +
        pos(270, 420, 320, 860, '', bouteille('#7A1410', '#FFF4E0', 320, 880)) +
        pos(0, 1300, 858, 50, 'text-align:center;font-size:40px;color:#FFF;letter-spacing:5px', 'SPARK YOUR EVENING') +
        pos(322, 1364, 356, 206, 'background:#1C0303;border-radius:14px;box-shadow:inset 0 0 0 6px #5A0A07') +
        pos(322, 1576, 356, 40, 'text-align:center;font-size:26px;color:#FFE7C2;letter-spacing:6px', 'PUSH') +
        pos(0, 1660, 858, 160, 'background:#5E0907')))
    touches = ''
    for k, (c, prix) in enumerate((('#C0241B', '140'), ('#E0B12C', '140'), ('#2F7FC0', '120'), ('#2E8B4A', '130'), ('#4A2A18', '160'),
                                   ('#E6E6E6', '110'), ('#7B3FA0', '150'))):
        haut = round(3.54 * k * 20)                                    # du haut : une touche tous les 3,54 cm, dessinée ×20 / cm
        touches += pos(0, haut, 196, 62, 'background:#F3F1EC;display:flex;align-items:center',
                       pos(8, 8, 60, 46, f'background:{c};border-radius:5px') +
                       pos(74, 8, 116, 46, 'font-size:30px;font-weight:700;color:#B01510;display:flex;align-items:center;justify-content:center', f'¥{prix}'))
    out.append(face('touches', 196, 486, 'position:relative;background:#2A0504', touches))
    # le téléphone de Sketchfab : la plaque Namitel (à la place d'une carte d'opérateur) et sa notice (à la place de l'ancienne)
    out.append(face('plaque_tel', 250, 138, f'position:relative;background:#F1EEE6;border:6px solid #1B4E8C;box-sizing:border-box',
        pos(0, 14, 238, 56, 'text-align:center;font-size:46px;font-weight:700;color:#1B4E8C;letter-spacing:6px', 'NAMITEL') +
        pos(0, 76, 238, 40, 'text-align:center;font-size:20px;color:#333;letter-spacing:2px', 'CARD · COINS · ¥10')))
    out.append(face('notice_tel', 388, 158, 'position:relative;background:#F4F2EC',
        pos(0, 0, 388, 30, 'background:#1B4E8C;color:#fff;font-size:20px;font-weight:700;letter-spacing:4px;padding-left:14px;'
            'box-sizing:border-box;line-height:30px', 'NAMITEL · HOW TO CALL') +
        pos(14, 38, 360, 116, 'font-size:17px;color:#222;line-height:1.32;white-space:nowrap',
            '1 Lift the handset<br>2 Insert coins or card · 3 Dial<br>4 Hang up for your change<br>Emergency 110 / 119 : free')))
    # le panneau de la station, sombre (1800 × 450)
    out.append(face('station', 1800, 450, f'position:relative;background:{FOND};box-shadow:inset 0 0 0 14px {FOND},inset 0 0 0 18px {CREME}',
        pos(0, 60, 1800, 210, 'text-align:center;font-size:200px;font-weight:700;color:#F4F1EA;letter-spacing:22px;line-height:1', 'HAKONIWA') +
        pos(70, 330, 600, 70, f'font-size:52px;color:{CREME}', '← SHIOMACHI') +
        pos(1130, 330, 600, 70, f'text-align:right;font-size:52px;color:{CREME}', 'KAZEMORI →') +
        pos(760, 322, 280, 80, f'display:flex;align-items:center;justify-content:center;gap:16px;font-size:40px;color:{CREME}',
            f'<span style="width:44px;height:44px;border-radius:50%;background:{LIGNE};display:inline-block"></span>HOTARU')))
    # le tableau des départs : diodes vertes sur noir (1600 × 380)
    out.append(face('tableau', 1600, 380, 'position:relative;background:#050606',
        pos(40, 40, 1520, 130, 'display:flex;justify-content:space-between', led('NEXT', 96, '#46E07A') + led('FEB PROJECT', 96, '#46E07A') + led('2 PLACES', 96, '#46E07A')) +
        pos(40, 210, 1520, 130, 'display:flex;justify-content:space-between', led('THEN', 96, '#46E07A') + led('MAR PROJECT', 96, '#46E07A') + led('OPEN', 96, '#46E07A'))))
    out.append(horloge_ronde('horloge', 450, '#F4F1EA', '#141414'))
    out.append(sol_glissant('sol', 'CAUTION', 'WET<br>FLOOR'))
    return out

# ── B : Tokyo ──
def faces_B():
    out = []
    # le téléphone vert et le gris : la face en pente (280 × 300) ; l'enseigne lumineuse (700 × 160)
    for nom, fond, encre in (('tel_vert', '#2E9B57', '#FFFFFF'), ('tel_gris', '#B9BDBE', '#1E1E1E')):
        out.append(face(nom, 280, 300, f'position:relative;background:{fond}',
            pos(16, 12, 248, 22, f'font-size:18px;font-weight:700;color:{encre};letter-spacing:4px', 'NAMITEL' + (' · CARD' if 'gris' in nom else '')) +
            pos(16, 40, 150, 44, 'background:#1E2C22;border:3px solid #111;box-sizing:border-box;color:#9EF0B4;font-family:Menlo,monospace;font-size:13px;padding:6px', '¥ 0') +
            pos(176, 40, 88, 44, 'background:#111;border-radius:3px', pos(12, 19, 64, 6, 'background:#000')) +
            clavier(30, 100, 46, 38, '#F4F4F2', '#222', r=6) +
            pos(186, 108, 78, 160, f'font-size:12px;color:{encre};line-height:1.35', 'COINS<br>¥10 ¥100<br><br>CARD<br>IC · TEL')))
    out.append(face('tel_enseigne', 700, 160, 'position:relative;background:#F7F7F2',
        pos(40, 30, 100, 100, '', '<svg width="100" height="100" viewBox="0 0 24 24"><path fill="#2E9B57" d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>') +
        pos(170, 38, 500, 90, 'font-size:76px;font-weight:700;color:#1E1E1E;letter-spacing:8px;line-height:1', 'TELEPHONE')))
    # le caisson blanc de la station (1800 × 500)
    out.append(face('station', 1800, 500, 'position:relative;background:#FBFBF7',
        pos(60, 50, 150, 150, f'border-radius:50%;border:16px solid {LIGNE};box-sizing:border-box;background:#fff;display:flex;flex-direction:column;'
            'align-items:center;justify-content:center;line-height:1;font-weight:700;color:#141414', '<span style="font-size:44px">H</span><span style="font-size:58px">07</span>') +
        pos(0, 40, 1800, 220, 'text-align:center;font-size:210px;font-weight:700;color:#141414;letter-spacing:12px;line-height:1', 'Hakoniwa') +
        pos(0, 300, 1800, 110, f'background:{LIGNE}') +
        pos(50, 318, 700, 80, 'font-size:62px;font-weight:700;color:#fff', '← Shiomachi') +
        pos(1050, 318, 700, 80, 'text-align:right;font-size:62px;font-weight:700;color:#fff', 'Kazemori →') +
        pos(600, 430, 600, 50, 'text-align:center;font-size:36px;color:#555;letter-spacing:6px', 'HOTARU LINE · H 07')))
    # le tableau des départs : le bandeau, puis deux lignes de diodes orange (1700 × 460)
    out.append(face('tableau', 1700, 460, 'position:relative;background:#06070A',
        pos(0, 0, 1700, 90, f'background:#E9ECEB;display:flex;align-items:center;gap:22px;padding-left:30px;font-size:52px;font-weight:700;color:#141414',
            f'<span style="width:58px;height:58px;border-radius:50%;background:{LIGNE};display:inline-block"></span>Hotaru Line · for Kazemori') +
        pos(40, 130, 1620, 130, 'display:flex;justify-content:space-between', led('Next', 92, '#FF9A2E') + led('Feb project', 92, '#FF9A2E') + led('2 places', 92, '#5BE36E')) +
        pos(40, 300, 1620, 130, 'display:flex;justify-content:space-between', led('Then', 92, '#FF9A2E') + led('Mar project', 92, '#FF9A2E') + led('open', 92, '#5BE36E'))))
    out.append(horloge_ronde('horloge', 400, '#FFFFFF', '#1A1A1A'))
    # les étiquettes des trois poubelles de tri (360 × 200)
    for nom, c, t, s in (('tri_canettes', '#1F64B5', 'CANS · BOTTLES', 'aluminium · PET'), ('tri_papier', '#2E8B4A', 'PAPER', 'newspapers · magazines'),
                         ('tri_autres', '#5B5F63', 'OTHER', 'all other waste')):
        out.append(face(nom, 360, 200, f'position:relative;background:{c}',
            pos(0, 40, 360, 80, f'text-align:center;font-size:{40 if len(t) > 10 else 52}px;font-weight:700;color:#fff;line-height:1;white-space:nowrap', t) +
            pos(0, 120, 360, 50, 'text-align:center;font-size:28px;color:#fff;opacity:.9', s)))
    out.append(sol_glissant('sol', 'CAUTION', 'Slippery<br>floor'))
    return out

# ── C : Hong Kong ──
def faces_C():
    out = []
    out.append(face('telephone', 260, 560, 'position:relative;background:linear-gradient(#C9CED3,#9EA5AC)',
        pos(0, 0, 260, 64, 'background:#173E7A;display:flex;align-items:center;justify-content:center;font-size:28px;font-weight:700;color:#fff;letter-spacing:5px', 'PORTLINE') +
        pos(24, 84, 212, 70, 'background:#0D1B12;border:5px solid #333;box-sizing:border-box;color:#7FE0FF;font-family:Menlo,monospace;font-size:15px;padding:8px', 'HK$ 1.00<br>PLEASE DIAL') +
        clavier(40, 176, 62, 52, '#EDEFF1', '#173E7A', '2px solid #173E7A', 8) +
        pos(24, 440, 100, 90, 'background:#2A2E33;border-radius:6px', pos(46, 14, 8, 62, 'background:#000')) +
        pos(136, 440, 100, 90, 'background:#2A2E33;border-radius:6px', pos(14, 40, 72, 8, 'background:#000'))))
    out.append(face('tel_enseigne', 700, 120, 'position:relative;background:#173E7A',
        pos(0, 22, 700, 80, 'text-align:center;font-size:66px;font-weight:700;color:#fff;letter-spacing:12px;line-height:1', 'TELEPHONE')))
    # l'écran du distributeur (560 × 960)
    produits = ''
    for k, (c, e) in enumerate((('#4AA3DF', '#E8F4FF'), ('#1E6B3A', '#DFF3E5'), ('#8A4A1E', '#F6E6D3'), ('#E7A21E', '#FFF3D6'), ('#C0392B', '#FFE3DE'),
                                ('#2C3E50', '#E3E9EF'), ('#9BC53D', '#F1F8E2'), ('#6C3483', '#F0E3F6'), ('#F0F0F0', '#2E86C1'))):
        x, y = 30 + (k % 3) * 170, 200 + (k // 3) * 220
        produits += pos(x, y, 160, 210, 'background:#14202E;border-radius:10px', pos(30, 10, 100, 150, '', bouteille(c, e, 100, 150)) +
                        pos(0, 168, 160, 34, 'text-align:center;font-size:28px;font-weight:700;color:#fff', f'$ {8 + k % 4}.{"0" if k % 2 else "5"}0'))
    out.append(face('ecran', 560, 960, 'position:relative;background:#0A121C',
        pos(0, 40, 560, 90, 'text-align:center;font-size:76px;font-weight:700;color:#fff;letter-spacing:8px', 'SORAKAZE') +
        pos(0, 128, 560, 40, 'text-align:center;font-size:26px;color:#7FC4FF;letter-spacing:4px', 'TOUCH TO SELECT') + produits +
        pos(30, 870, 500, 60, 'background:#1E88E5;border-radius:30px;display:flex;align-items:center;justify-content:center;font-size:30px;color:#fff', 'TAP CARD OR PHONE')))
    out.append(face('station', 2000, 400, 'position:relative;background:#0E0F10',
        pos(0, 50, 2000, 200, 'text-align:center;font-size:190px;font-weight:700;color:#FFFFFF;letter-spacing:30px;line-height:1', 'HAKONIWA') +
        pos(0, 290, 2000, 16, f'background:{LIGNE}') +
        pos(80, 322, 700, 60, 'font-size:46px;color:#DADADA', '← Shiomachi') +
        pos(1220, 322, 700, 60, 'text-align:right;font-size:46px;color:#DADADA', 'Kazemori →') +
        pos(700, 322, 600, 60, 'text-align:center;font-size:42px;color:#9ED9BC;letter-spacing:6px', 'HOTARU LINE')))
    # les deux écrans des départs (960 × 540)
    for nom, rang, proj, etat, mn in (('ecran_1', 'Next', 'Feb project', '2 places', '2'), ('ecran_2', 'Then', 'Mar project', 'open', '9')):
        out.append(face(nom, 960, 540, 'position:relative;background:linear-gradient(#0C2A55,#071A36)',
            pos(0, 0, 960, 110, f'background:{LIGNE};display:flex;align-items:center;padding-left:40px;font-size:56px;font-weight:700;color:#fff', 'Hotaru Line → Kazemori') +
            pos(40, 150, 880, 80, 'font-size:60px;color:#9ED0FF', rang) +
            pos(40, 240, 880, 120, 'font-size:104px;font-weight:700;color:#fff;line-height:1', proj) +
            pos(40, 400, 520, 90, 'font-size:68px;font-weight:700;color:#7CF0A6', etat) +
            pos(560, 380, 360, 120, 'text-align:right;font-size:104px;font-weight:700;color:#fff', f'{mn}<span style="font-size:52px"> min</span>')))
    out.append(face('horloge', 500, 180, 'position:relative;background:#0A0A0A;display:flex;align-items:center;justify-content:center',
        led(f'{HEURE}:{MINUTE:02d}', 150, '#FF3B2E', 7)))
    out.append(face('poubelle', 300, 160, 'position:relative;background:#EDEFF1',
        pos(0, 24, 300, 70, 'text-align:center;font-size:56px;font-weight:700;color:#173E7A;letter-spacing:6px', 'LITTER') +
        pos(0, 100, 300, 40, 'text-align:center;font-size:24px;color:#173E7A', 'keep the station clean')))
    out.append(sol_glissant('sol', 'CAUTION', 'Wet floor'))
    return out

for var, faces in (('A', faces_A), ('B', faces_B), ('C', faces_C)):
    out = RACINE / f'ville/textures/quai_mobilier/{var}'; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:#888;display:flex;flex-wrap:wrap;'
            'gap:20px;width:2100px}.face{position:relative;overflow:hidden;box-sizing:border-box;flex:none}</style></head><body>'
            + ''.join(faces()) + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
