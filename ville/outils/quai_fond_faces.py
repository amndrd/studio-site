# Les faces imprimées du mur du fond du quai (scène 5, élément 5) : le panneau vert de sortie, l'avis de la sortie fermée, les
# étiquettes du matériel d'incendie. 1 px = 1 mm (exportées ×2). La station : Hakoniwa (H 07), ligne Hotaru ; la sortie du fond
# (B en A et B, C en C) est fermée, l'avis renvoie vers la sortie A, au pied de l'escalier par où l'on est arrivé.
#   A  comme la référence : le caisson vert EXIT au mur, l'avis émaillé accroché à la grille, la plaque rouge et l'étiquette de
#      l'extincteur ;
#   B  Tokyo : le panneau à diodes du pictogramme (l'homme qui court vers la porte), l'avis plastifié des travaux, la plaque
#      blanche et rouge « FIRE HOSE REEL » du dévidoir, derrière la vitre de son armoire (12/12 : l'armoire imite le modèle « Fire Hose Cabinet » que
#      l'utilisateur a montré ; nos dessins), son étiquette de contrôle, sa plaque de repérage, le déclencheur d'alarme ;
#   C  Hong Kong : le bandeau de la sortie (le carré vert 出 EXIT, la lettre C, la destination), l'avis du chevalet, la plaque du
#      dévidoir, le déclencheur manuel, l'étiquette de l'extincteur.
# Écrit ville/textures/quai_fond/<A|B|C>/*.png (avec faces.html), par ville/outils/faces.mjs.
# usage : python3 ville/outils/quai_fond_faces.py
import subprocess
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
F = "'DIN Alternate'"; CREME, LIGNE = '#EFE3C4', '#2E8B6E'
VERT = '#0E9F5B'                                                    # le vert des sorties

def face(nom, w, h, style, contenu, transparent=False):
    t = ' data-transparent' if transparent else ''
    return f'<div data-face="{nom}" class="face" style="width:{w}px;height:{h}px;font-family:{F};{style}"{t}>{contenu}</div>'

def pos(x, y, w, h, style='', contenu=''):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{contenu}</div>'

def coureur(taille, couleur):
    """L'homme qui court (notre dessin du pictogramme des sorties), vers la gauche."""
    return (f'<svg width="{taille}" height="{taille}" viewBox="0 0 100 100"><g fill="none" stroke="{couleur}" stroke-width="11" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M50 30 L60 60"/><path d="M52 34 L36 44 L24 40"/>'
            '<path d="M52 34 L68 40 L76 52"/><path d="M60 60 L44 72 L42 92"/><path d="M60 60 L74 76 L90 78"/></g>'
            f'<circle cx="44" cy="14" r="10" fill="{couleur}"/></svg>')

def fleche(taille, couleur, sens='gauche'):
    rot = {'gauche': 0, 'droite': 180, 'haut': 90}[sens]
    return (f'<svg width="{taille}" height="{taille}" viewBox="0 0 100 100" style="transform:rotate({rot}deg)">'
            f'<polygon points="6,50 46,12 46,36 94,36 94,64 46,64 46,88" fill="{couleur}"/></svg>')

def porte_coureur(taille, fond, encre):
    """Le pictogramme japonais : la porte ouverte (un cadre), l'homme qui y entre en courant."""
    return (f'<div style="position:relative;width:{taille}px;height:{taille}px">'
            + pos(0, 0, int(taille * 0.46), taille, f'border:{int(taille * 0.07)}px solid {encre};box-sizing:border-box;background:{fond}')
            + pos(int(taille * 0.22), 0, taille, taille, '', coureur(int(taille * 0.92), encre)) + '</div>')

def extincteur_etiquette(nom, w, h):
    """L'étiquette de l'extincteur (A, C) : le nom, la classe, le mode d'emploi en quatre gestes."""
    return face(nom, w, h, 'position:relative;background:#F4F0E6;color:#151515',
        pos(0, 10, w, 36, 'text-align:center;font-size:26px;font-weight:700;letter-spacing:1px', 'FIRE') +
        pos(0, 40, w, 30, 'text-align:center;font-size:19px;font-weight:700', 'EXTINGUISHER') +
        pos(14, 78, w - 28, 34, f'background:#C8201A;color:#fff;text-align:center;font-size:20px;font-weight:700;line-height:34px', 'ABC · 6 kg') +
        pos(14, 124, w - 28, 120, 'font-size:15px;line-height:1.55', '1 PULL THE PIN<br>2 AIM AT THE BASE<br>3 SQUEEZE<br>4 SWEEP') +
        pos(14, h - 40, w - 28, 26, 'font-size:11px;color:#555', 'CHECKED 10 / 2026 · H07-14'))

def faces_A():
    out = []
    # le caisson vert, au mur du fond (900 × 230) : l'homme qui court, EXIT, la flèche vers la grille
    out.append(face('sortie', 900, 230, f'position:relative;background:{VERT}',
        pos(36, 25, 180, 180, '', coureur(180, '#FFFFFF')) +
        pos(250, 40, 420, 150, 'font-size:150px;font-weight:700;color:#fff;letter-spacing:10px;line-height:150px', 'EXIT') +
        pos(690, 40, 170, 150, '', fleche(150, '#FFFFFF', 'gauche'))))
    # l'avis émaillé accroché à la grille (450 × 300)
    out.append(face('avis', 450, 300, 'position:relative;background:#F2EFE6;border:10px solid #1C1C1C;border-radius:14px',
        pos(24, 22, 400, 60, 'font-size:46px;font-weight:700;color:#B5170F;letter-spacing:1px', 'EXIT B CLOSED') +
        pos(24, 88, 400, 4, 'background:#1C1C1C') +
        pos(24, 106, 300, 90, 'font-size:31px;color:#1C1C1C;line-height:1.25', 'PLEASE USE<br>EXIT A') +
        pos(318, 104, 100, 100, '', fleche(96, '#1C1C1C', 'gauche')) +
        pos(24, 226, 400, 40, 'font-size:19px;color:#555;letter-spacing:2px', 'HAKONIWA · HOTARU LINE')))
    # la plaque rouge au-dessus de l'extincteur (300 × 150), l'étiquette de l'extincteur (160 × 280)
    out.append(face('plaque_extincteur', 300, 150, 'position:relative;background:#C8201A;color:#fff',
        pos(18, 18, 114, 114, 'background:#fff;border-radius:8px',
            pos(40, 14, 34, 86, 'background:#C8201A;border-radius:12px 12px 6px 6px') + pos(46, 6, 22, 12, 'background:#C8201A')) +
        pos(148, 28, 140, 100, 'font-size:31px;font-weight:700;line-height:1.1', 'FIRE<br>EXTIN-<br>GUISHER')))
    out.append(extincteur_etiquette('extincteur', 160, 280))
    return out

def faces_B():
    out = []
    # le panneau à diodes, suspendu (600 × 200) : le pictogramme, EXIT, la flèche
    out.append(face('sortie', 600, 200, f'position:relative;background:{VERT}',
        pos(26, 22, 156, 156, '', porte_coureur(156, VERT, '#FFFFFF')) +
        pos(210, 40, 240, 120, 'font-size:104px;font-weight:700;color:#fff;letter-spacing:6px;line-height:120px', 'EXIT') +
        pos(460, 40, 120, 120, '', fleche(116, '#FFFFFF', 'gauche'))))
    # l'avis plastifié des travaux, scotché sur la grille (420 × 594, un A2 réduit)
    out.append(face('avis', 420, 594, 'position:relative;background:#FFFFFF;color:#1A1A1A',
        pos(0, 0, 420, 80, 'background:#F2C318') + pos(0, 80, 420, 14, 'background:repeating-linear-gradient(45deg,#1A1A1A 0 16px,#F2C318 16px 32px)') +
        pos(24, 16, 380, 56, 'font-size:44px;font-weight:700;letter-spacing:2px', 'NOTICE') +
        pos(24, 118, 380, 110, 'font-size:40px;font-weight:700;line-height:1.15;color:#B5170F', 'EXIT B<br>IS CLOSED') +
        pos(24, 236, 380, 120, 'font-size:24px;line-height:1.35', 'Renovation works on<br>the Kazemori-dori stairs<br>until 31 March.') +
        pos(24, 372, 372, 120, f'border:4px solid {LIGNE};box-sizing:border-box;border-radius:10px',
            pos(16, 14, 90, 90, '', fleche(86, LIGNE, 'gauche')) +
            pos(118, 16, 240, 90, f'font-size:30px;font-weight:700;color:{LIGNE};line-height:1.2', 'PLEASE USE<br>EXIT A')) +
        pos(24, 520, 380, 50, 'font-size:17px;color:#555;line-height:1.4', 'We apologise for the inconvenience.<br>Hakoniwa Station · Hotaru Line')))
    # la plaque du dévidoir (200 × 280), vissée devant son moyeu, imprimée en blanc (le fond transparent prend le rouge de la
    # plaque) : le pictogramme (le tuyau en lacets, son robinet, les flammes), FIRE HOSE REEL, la flèche vers le bas
    picto = ('<svg width="150" height="130" viewBox="0 0 150 130"><g fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" '
             'stroke-linejoin="round"><path d="M30 14 H62 M30 14 V112 M42 14 V112 M54 14 V112 M30 112 H54"/>'
             '<path d="M62 14 H78 V34"/><circle cx="90" cy="46" r="12"/><path d="M90 34 V58 M78 46 H102"/>'
             '<path d="M66 112 H58"/></g><g fill="#fff">'
             '<path d="M112 20 C126 34 116 44 126 54 C130 44 136 46 134 36 C144 50 142 66 128 74 C136 62 126 58 124 64 '
             'C120 74 108 72 110 60 C104 66 106 74 110 80 C98 74 96 58 104 48 C108 42 116 34 112 20 Z"/>'
             '<path d="M108 92 C122 100 124 112 116 122 C122 108 110 104 108 110 C104 116 108 122 112 126 C98 120 96 104 108 92 Z"/>'
             '</g></svg>')
    out.append(face('devidoir', 200, 280, 'position:relative;background:transparent', 
        pos(6, 6, 188, 268, 'border:5px solid #fff;box-sizing:border-box;border-radius:8px') +
        pos(25, 20, 150, 130, '', picto) +
        pos(6, 154, 188, 74, 'text-align:center;color:#fff;font-size:30px;font-weight:700;line-height:36px;letter-spacing:1px',
            'FIRE<br>HOSE REEL') +
        pos(70, 228, 60, 38, '', '<svg width="60" height="38" viewBox="0 0 60 38"><polygon points="20,0 40,0 40,16 58,16 30,38 2,16 20,16" fill="#fff"/></svg>'),
        transparent=True))
    # l'étiquette de contrôle, collée au fond de l'armoire (60 × 40) : la pastille bleue, les dates
    out.append(face('controle', 60, 40, 'position:relative;background:#F4F4F2;color:#1A1A1A',
        pos(4, 6, 26, 26, 'background:#1D4F9C;border-radius:50%', pos(7, 7, 12, 12, 'background:#F4F4F2;border-radius:50%')) +
        pos(33, 6, 24, 30, 'font-size:6px;line-height:7.5px', 'INSP.<br>03/26<br>H07<br>B2')))
    # la plaque de repérage, au bas de la porte (70 × 18)
    out.append(face('reperage', 70, 18, 'position:relative;background:#F4F4F2;color:#1A1A1A',
        pos(0, 2, 70, 14, 'text-align:center;font-size:10px;font-weight:700;line-height:14px;letter-spacing:1px', 'FHR · H07-B2')))
    # l'étiquette de l'extincteur de Sketchfab (« Fire Extinguisher », Loïc, CC BY ; 200 × 300) : elle remplace la sienne, qui
    # portait le logo d'un fabricant réel et le numéro américain ; ici le 119 japonais, notre ligne
    out.append(face('etiquette_extincteur', 200, 300, 'position:relative;background:#FBFBF8;color:#151515;border:3px solid #151515;box-sizing:border-box',
        pos(0, 0, 194, 40, 'background:#C51F18;color:#fff;text-align:center;font-size:18px;font-weight:700;line-height:40px;white-space:nowrap', 'FIRE EXTINGUISHER') +
        pos(0, 46, 194, 22, 'text-align:center;font-size:14px;font-weight:700;color:#C51F18', 'IN CASE OF FIRE CALL 119') +
        pos(12, 74, 170, 30, 'border:2px solid #151515;box-sizing:border-box;text-align:center;font-size:15px;font-weight:700;line-height:26px', 'ABC POWDER · 6 kg') +
        ''.join(pos(12 + 60 * k, 112, 50, 40, 'background:#151515;color:#fff;text-align:center;font-size:24px;font-weight:700;line-height:40px', c) for k, c in enumerate('ABC')) +
        pos(12, 162, 176, 100, 'font-size:14px;line-height:1.75;font-weight:700', '1 PULL THE PIN<br>2 AIM AT THE BASE<br>3 SQUEEZE THE LEVER<br>4 SWEEP SIDE TO SIDE') +
        pos(0, 270, 194, 20, 'text-align:center;font-size:10px;color:#666', 'HOTARU LINE · H07 · CHECKED 10/2026')))
    # le déclencheur manuel du tableau d'alarme (87 × 87), comme les boîtiers rouges britanniques (l'utilisateur a montré « UK Fire
    # Alarm Button », Sketchfab, CC BY-NC-ND : pas utilisable ; redessiné) : la fenêtre du haut et la maison en feu, la vitre à
    # briser blanche, sa bande grise, les flèches vers le point
    maison = ('<svg width="16" height="16" viewBox="0 0 100 100" style="display:block"><g fill="none" stroke="#fff" stroke-width="9" stroke-linejoin="round">'
              '<path d="M8 52 L50 14 L92 52"/><path d="M22 42 V90 H78 V42"/><path d="M68 30 V12 H80 V40"/></g>'
              '<path d="M50 84 C34 82 32 66 42 56 C42 64 48 64 48 58 C46 48 54 42 56 36 C62 46 70 54 66 68 C64 78 58 84 50 84 Z" fill="#fff"/></svg>')
    fleche_noire = lambda sens: ('<svg width="15" height="9" viewBox="0 0 15 9" style="display:block;transform:rotate(%ddeg)"><polygon '
                                 'points="0,3 9,3 9,0 15,4.5 9,9 9,6 0,6" fill="#111"/></svg>' % (0 if sens == 'droite' else 180))
    out.append(face('declencheur', 87, 87, 'position:relative;background:#C51F18',
        pos(17, 9, 53, 20, 'background:#A3170F;box-shadow:inset 0 0 0 1px #7E120C', pos(18.5, 2, 16, 16, '', maison)) +
        pos(13.5, 33.5, 60, 40, 'background:#F4F4F2', pos(0, 0, 60, 9.5, 'background:#B7BABE') +
            pos(4, 20.5, 15, 9, '', fleche_noire('droite')) + pos(25, 20, 10, 10, 'background:#111;border-radius:50%') +
            pos(41, 20.5, 15, 9, '', fleche_noire('gauche')))))
    return out

def faces_C():
    out = []
    # le bandeau de la sortie, au-dessus de la grille (3000 × 300) : le carré vert, la lettre, la destination, la flèche
    out.append(face('sortie', 3000, 300, 'position:relative;background:#1B1D1F',
        pos(30, 20, 260, 260, f'background:{VERT};border-radius:6px',
            pos(0, 18, 260, 150, "text-align:center;font-family:'Hiragino Sans','PingFang HK',sans-serif;font-size:130px;font-weight:700;"
                'color:#fff;line-height:150px', '出') +
            pos(0, 176, 260, 60, 'text-align:center;font-size:52px;font-weight:700;color:#fff;letter-spacing:8px', 'EXIT')) +
        pos(320, 40, 220, 220, 'background:#F3F3F1;border-radius:10px;text-align:center;font-size:190px;font-weight:700;color:#1B1D1F;'
            'line-height:224px', 'C') +
        pos(590, 52, 1900, 120, 'font-size:104px;font-weight:700;color:#fff;letter-spacing:3px;line-height:120px', 'Shiomachi Market') +
        pos(594, 180, 1900, 80, 'font-size:56px;color:#C9CCCF;letter-spacing:4px', 'Harbour Road · Hotaru Ferry Pier') +
        pos(2700, 50, 200, 200, '', fleche(200, '#FFFFFF', 'haut'))))
    # l'avis du chevalet devant la grille (500 × 700)
    out.append(face('avis', 500, 700, 'position:relative;background:#FFFFFF;color:#1B1D1F',
        pos(0, 0, 500, 120, 'background:#E8A317') +
        pos(30, 28, 440, 70, 'font-size:56px;font-weight:700;letter-spacing:3px', 'NOTICE') +
        pos(30, 160, 440, 200, 'font-size:56px;font-weight:700;line-height:1.12', 'EXIT C<br>TEMPORARILY<br>CLOSED') +
        pos(30, 380, 440, 4, 'background:#1B1D1F') +
        pos(30, 410, 440, 140, 'font-size:32px;line-height:1.35', 'Please use Exit A<br>(Hakoniwa Square)<br>or Exit B') +
        pos(30, 590, 440, 70, f'font-size:22px;color:#666;line-height:1.4', 'Hotaru Line · Hakoniwa Station<br>Thank you for your patience')))
    # la plaque du dévidoir (400 × 120), le déclencheur manuel (90 × 90), l'étiquette de l'extincteur
    out.append(face('devidoir', 400, 120, 'position:relative;background:#C51F18;color:#fff',
        pos(0, 14, 400, 56, 'text-align:center;font-size:48px;font-weight:700;letter-spacing:4px', 'FIRE HOSE') +
        pos(0, 70, 400, 40, 'text-align:center;font-size:30px;letter-spacing:10px', 'REEL')))
    out.append(face('declencheur', 90, 90, 'position:relative;background:#C51F18',
        pos(15, 12, 60, 50, 'background:#F2F2F0;border-radius:3px', pos(18, 16, 24, 18, 'border:3px solid #C51F18;box-sizing:border-box')) +
        pos(0, 66, 90, 20, 'text-align:center;font-size:11px;font-weight:700;color:#fff', 'PRESS HERE')))
    out.append(extincteur_etiquette('extincteur', 160, 280))
    return out

for var, faces in (('A', faces_A), ('B', faces_B), ('C', faces_C)):
    out = RACINE / f'ville/textures/quai_fond/{var}'; out.mkdir(parents=True, exist_ok=True)
    page = ('<!doctype html><html><head><meta charset="utf-8"><style>body{margin:0;padding:20px;background:transparent;display:flex;flex-wrap:wrap;'
            'gap:20px;width:4200px}.face{position:relative;overflow:hidden;box-sizing:border-box;flex:none}</style></head><body>'
            + ''.join(faces()) + '</body></html>')
    (out / 'faces.html').write_text(page)
    subprocess.run(['node', str(RACINE / 'ville/outils/faces.mjs'), str(out / 'faces.html'), str(out), '2'], check=True)
