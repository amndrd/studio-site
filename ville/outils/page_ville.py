# La planche de la ville (06/12/2026) : le plan de l'îlot, la coupe, la navigation, les lieux, les références, les questions.
# Écrit ville/planche.html et l'exporte en PNG avec hero/synthese/export.mjs.
# usage : python3 ville/outils/page_ville.py [échelle]   (échelle du PNG, 1 par défaut, 2 pour Retina)
import html, subprocess, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
DOS = RACINE / 'ville'
ECH = sys.argv[1] if len(sys.argv) > 1 else '1'

def e(s): return html.escape(s, quote=True)

# ───────────────────────── le plan de l'îlot (vue du dessus, en mètres, nord en haut) ─────────────────────────
S, M = 6.2, 30                      # px par mètre, marge
X0, X1, Y0, Y1 = -12, 122, -18, 110  # étendue en mètres
W, H = (X1 - X0) * S + 2 * M, (Y1 - Y0) * S + 2 * M

def X(x): return M + (x - X0) * S
def Y(y): return M + (Y1 - y) * S

def rect(x0, y0, x1, y1, c, extra=''):
    return f'<rect x="{X(x0):.1f}" y="{Y(y1):.1f}" width="{(x1-x0)*S:.1f}" height="{(y1-y0)*S:.1f}" class="{c}" {extra}/>'

def line(x0, y0, x1, y1, c):
    return f'<line x1="{X(x0):.1f}" y1="{Y(y0):.1f}" x2="{X(x1):.1f}" y2="{Y(y1):.1f}" class="{c}"/>'

def txt(x, y, s, c='t', a='middle', rot=None):
    r = f' transform="rotate({rot} {X(x):.1f} {Y(y):.1f})"' if rot else ''
    return f'<text x="{X(x):.1f}" y="{Y(y):.1f}" class="{c}" text-anchor="{a}" dominant-baseline="middle"{r}>{e(s)}</text>'

def pin(x, y, n, px=None, py=None):
    cx, cy = (X(x), Y(y)) if px is None else (px, py)
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="10" class="tag"/>'
            f'<text x="{cx:.1f}" y="{cy+0.5:.1f}" class="tagt" text-anchor="middle" dominant-baseline="middle">{n}</text>')

p = []
# le décor autour (façades seules)
p.append(rect(-12, -18, 122, -4, 'decor')); p.append(txt(55, -11, "les façades d'en face : du décor", 'small'))
p.append(rect(110, -4, 122, 110, 'decor')); p.append(txt(116, 60, 'décor', 'small', rot=-90))
# les rues
p.append(rect(-12, -4, 122, 2.5, 'walk'))                 # trottoir sud, élargi en parvis
p.append(rect(-12, 2.5, 122, 9.5, 'road'))                # l'avenue
p.append(rect(-12, 9.5, 122, 12, 'walk'))                 # trottoir nord
p.append(rect(0, 12, 8, 110, 'road'))                     # la rue de l'Ouest
p.append(rect(8, 100, 110, 110, 'road'))                  # la rue du Nord
p.append(txt(4, 56, "rue de l'Ouest", 'small', rot=-90)); p.append(txt(70, 105, 'rue du Nord', 'small'))
p.append(txt(-2, 6, "l'avenue", 'small', a='start'))
# la station sous l'avenue, et les voies (en tirets : sous terre)
p.append(rect(20, 3.2, 90, 8.8, 'under')); p.append(txt(62, 6, 'la station, quai de 70 m, à −8 m', 'small'))
p.append(f'<path d="M{X(-12):.1f},{Y(4):.1f} L{X(20):.1f},{Y(4):.1f} M{X(90):.1f},{Y(4):.1f} L{X(99):.1f},{Y(4):.1f} Q{X(102):.1f},{Y(4):.1f} {X(102):.1f},{Y(10):.1f} L{X(102):.1f},{Y(22):.1f}" class="dashf"/>')
p.append(f'<path d="M{X(-12):.1f},{Y(8):.1f} L{X(20):.1f},{Y(8):.1f} M{X(90):.1f},{Y(8):.1f} L{X(101):.1f},{Y(8):.1f} Q{X(106):.1f},{Y(8):.1f} {X(106):.1f},{Y(14):.1f} L{X(106):.1f},{Y(22):.1f}" class="dashf"/>')
# l'entrée du métro, sur le parvis, en face de la ruelle
p.append(rect(31, -3.4, 40, 0.8, 'place'))
for i in range(8): p.append(line(31.6 + i * 1.1, -3.0, 31.6 + i * 1.1, 0.4, 'thin'))
p.append(txt(46, -1.4, 'entrée du métro', 'small', a='start'))
# la tranchée à l'est : la rame sort d'une arche
p.append(rect(98, 22, 110, 100, 'trench'))
p.append(line(102, 22, 102, 100, 'rail')); p.append(line(106, 22, 106, 100, 'rail'))
p.append(f'<path d="M{X(98):.1f},{Y(22):.1f} Q{X(104):.1f},{Y(27):.1f} {X(110):.1f},{Y(22):.1f}" class="arch"/>')
p.append(txt(104, 64, 'la tranchée : la rame sort du tunnel', 'small', rot=-90))
# les cours et passages
p.append(rect(8, 40, 34, 42, 'walk'))
p.append(rect(50, 44, 98, 56, 'walk')); p.append(rect(70, 40, 98, 44, 'walk')); p.append(rect(92, 56, 98, 100, 'walk')); p.append(rect(50, 88, 92, 100, 'walk'))
p.append(txt(74, 50, 'arrière-cours', 'small'))
# les îlots
p.append(rect(8, 12, 34, 40, 'b1')); p.append(txt(27, 33, 'A', 'big'))
p.append(rect(37, 12, 70, 44, 'b2')); p.append(txt(60, 33, 'B', 'big'))
p.append(rect(70, 12, 96, 40, 'b3')); p.append(txt(78, 16, 'C · la tour, 36 m', 'small', a='start'))
p.append(rect(8, 42, 34, 100, 'b1')); p.append(txt(21, 74, 'E', 'big')); p.append(txt(21, 68, 'logements', 'small'))
p.append(rect(34, 78, 50, 100, 'b1')); p.append(txt(42, 92, 'F', 'big'))
# la ruelle et la cour
p.append(rect(34, 12, 37, 44, 'alley')); p.append(rect(34, 44, 50, 78, 'walk'))
p.append(txt(35.5, 47.5, 'la ruelle', 'small', rot=-90))
p.append(txt(42, 75, 'la cour', 'small'))
p.append(f'<circle cx="{X(39.5):.1f}" cy="{Y(58):.1f}" r="{2.6*S:.1f}" class="plant"/>')
for i in range(6): p.append(line(44 + i, 70, 44 + i, 77, 'thin'))           # l'escalier vers la terrasse
p.append(rect(32.5, 22, 38.5, 24, 'dashr')); p.append(txt(27, 27, 'passerelle à 6 m', 'small'))
# les lieux (en blanc, trait épais)
p.append(rect(8, 12, 22, 24, 'place')); p.append(txt(15, 21.5, 'la supérette', 'small'))
p.append(rect(37, 26, 46, 36, 'place')); p.append(txt(41.5, 34, 'le bar', 'small'))
p.append(rect(50, 56, 92, 88, 'place')); p.append(txt(84, 84.5, 'le labo, 12 m', 'small'))
p.append(f'<circle cx="{X(71):.1f}" cy="{Y(72):.1f}" r="{5.5*S:.1f}" class="o"/><circle cx="{X(71):.1f}" cy="{Y(72):.1f}" r="{3*S:.1f}" class="o"/>')
p.append(line(52, 63, 90, 63, 'gantry')); p.append(line(52, 81, 90, 81, 'gantry'))
p.append(txt(80, 61, 'portiques et bras au plafond', 'small'))
p.append(line(50, 62, 50, 72, 'shutter')); p.append(txt(51, 59, 'rideau', 'small', a='start'))
p.append(rect(84, 27, 94, 37, 'place')); p.append(txt(89, 25.5, 'le bureau', 'small'))
for vx in (73, 77): p.append(rect(vx, 33, vx + 3, 36, 'o'))
p.append(txt(78.5, 38, 'ventilation', 'small'))
# les trajets de la visite (vols) et le scroll de la ruelle
traj = [(-4, -12), (35.5, 14), (41.5, 30), (60, 70), (15, 17), (89, 31), (76, 24)]
d = f'M{X(traj[0][0]):.1f},{Y(traj[0][1]):.1f}'
for (ax, ay), (bx, by) in zip(traj, traj[1:]):
    mx, my = (ax + bx) / 2, (ay + by) / 2 + 8
    d += f' Q{X(mx):.1f},{Y(my):.1f} {X(bx):.1f},{Y(by):.1f}'
p.append(f'<path d="{d}" class="fly"/>')
p.append(line(35.5, 14, 35.5, 43, 'scroll'))
# les stations de caméra
for (x, y, n) in [(-4, -12, 0), (35.5, 14, 1), (41.5, 30, 2), (60, 70, 3), (15, 17, 4), (89, 31, 5), (35.5, -1.4, 6), (76, 24, 7)]:
    p.append(pin(x, y, n))
p.append(txt(-1, -16, 'vue d\'ensemble, à 60 m de haut', 'small', a='start'))
# l'échelle et le nord
p.append(line(-10, 104, 10, 104, 'thick')); p.append(txt(0, 106.5, '20 m', 'small'))
p.append(f'<path d="M{X(-7):.1f},{Y(92):.1f} l6,-16 l6,16 z" class="dark"/>'); p.append(txt(-6, 90, 'N', 'small'))

PLAN = f'<svg width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}">' + ''.join(p) + '</svg>'

# ───────────────────────── la coupe, le long de la ruelle (regard vers l'est) ─────────────────────────
CS, CM = 6.6, 30
CY0, CY1, Z0, Z1 = -10, 108, -14, 42
CW, CH = (CY1 - CY0) * CS + 2 * CM + 40, (Z1 - Z0) * CS + 2 * CM

def U(y): return CM + 40 + (y - CY0) * CS
def V(z): return CM + (Z1 - z) * CS

def crect(y0, z0, y1, z1, c):
    return f'<rect x="{U(y0):.1f}" y="{V(z1):.1f}" width="{(y1-y0)*CS:.1f}" height="{(z1-z0)*CS:.1f}" class="{c}"/>'

def ctxt(y, z, s, c='small', a='middle'):
    return f'<text x="{U(y):.1f}" y="{V(z):.1f}" class="{c}" text-anchor="{a}" dominant-baseline="middle">{e(s)}</text>'

c = []
c.append(crect(CY0, Z0, CY1, 0, 'earth'))
# au fond (plus clair) : la tour C et le labo D, au-delà de la ruelle et de la cour
c.append(crect(12, 0, 40, 36, 'far')); c.append(crect(30, 36, 34, 38.6, 'o')); c.append(ctxt(28.5, 37.4, 'ventilation', a='end'))
c.append(crect(31, 32.8, 39, 36, 'placec')); c.append(ctxt(41, 34.4, 'le bureau, 11e', a='start'))
lab = f'M{U(56):.1f},{V(0):.1f} L{U(56):.1f},{V(10):.1f}'
for k in range(4):
    y = 56 + k * 8
    lab += f' L{U(y+8):.1f},{V(12.5):.1f} L{U(y+8):.1f},{V(10):.1f}'
lab += f' L{U(88):.1f},{V(0):.1f} Z'
c.append(f'<path d="{lab}" class="far"/>'); c.append(ctxt(67, 6, 'le labo, au fond'))
# devant : le mur de B le long de la ruelle, le bar, la passerelle, F
c.append(crect(-10, 0, -4, 15, 'decor'))
c.append(crect(12, 0, 44, 19, 'b2')); c.append(crect(26, 0, 36, 3.2, 'placec')); c.append(ctxt(31, 1.6, 'le bar'))
c.append(crect(22, 6, 24, 7.2, 'dark')); c.append(ctxt(23, 9, 'passerelle'))
for (a, b, z, sag) in [(12, 44, 9, 2.2), (14, 40, 11.5, 1.6), (16, 30, 13.5, 1.2)]:
    c.append(f'<path d="M{U(a):.1f},{V(z):.1f} Q{U((a+b)/2):.1f},{V(z-2*sag):.1f} {U(b):.1f},{V(z):.1f}" class="cable"/>')
c.append(crect(78, 0, 100, 14, 'b1')); c.append(ctxt(89, 7, 'F'))
c.append(f'<circle cx="{U(50):.1f}" cy="{V(3.2):.1f}" r="{2.6*CS:.1f}" class="plant"/>'); c.append(f'<line x1="{U(50):.1f}" y1="{V(0):.1f}" x2="{U(50):.1f}" y2="{V(1.2):.1f}" class="l"/>')
c.append(ctxt(60, -2.5, 'la cour')); c.append(ctxt(28, -2.5, 'la ruelle')); c.append(ctxt(5, 1.4, "l'avenue")); c.append(ctxt(104, -2.5, 'rue du Nord'))
# la station sous l'avenue et l'escalier
c.append(crect(-6, -12, 16, -3.5, 'o')); c.append(crect(-6, -12, 16, -8, 'hatch')); c.append(ctxt(4, -6, 'la station, −8 m'))
st = f'M{U(-3):.1f},{V(0):.1f}'
for k in range(10): st += f' L{U(-3+k*0.6):.1f},{V(-k*0.5-0.5):.1f} L{U(-3+(k+1)*0.6):.1f},{V(-k*0.5-0.5):.1f}'
c.append(f'<path d="{st}" class="stairs"/>')
# les niveaux
for z, s in [(-8, '−8'), (0, '0'), (6, '6'), (19, '19'), (36, '36 m')]:
    c.append(f'<line x1="{CM:.1f}" y1="{V(z):.1f}" x2="{U(CY1):.1f}" y2="{V(z):.1f}" class="lvl"/>')
    c.append(f'<text x="{CM:.1f}" y="{V(z)-4:.1f}" class="small">{s}</text>')
# les stations visibles dans la coupe
for (y, z, n) in [(15, 1.9, 1), (31, 5.4, 2), (13, -6, 6), (32, 40.8, 5), (37.5, 38.5, 7)]:
    c.append(pin(0, 0, n, U(y), V(z)))
COUPE = f'<svg width="{CW:.0f}" height="{CH:.0f}" viewBox="0 0 {CW:.0f} {CH:.0f}">' + ''.join(c) + '</svg>'

# ───────────────────────── l'écran : le menu en ligne de métro ─────────────────────────
SW_, SH_ = 640, 360
st_names = ['Plan', 'Ruelle', 'Bar', 'Labo', 'Magasin', 'Bureau', 'Métro', 'Toit']
m = [f'<rect x="0.5" y="0.5" width="{SW_-1}" height="{SH_-1}" class="o"/>',
     '<text x="20" y="28" class="t" font-weight="600">Studio</text>',
     f'<text x="{SW_-20}" y="28" class="t" text-anchor="end">FR · Écrire</text>',
     f'<rect x="{SW_/2-110}" y="120" width="220" height="70" fill="#fff" class="dashl"/>',
     f'<text x="{SW_/2}" y="148" class="small" text-anchor="middle">la ruelle, en 3D</text>',
     f'<text x="{SW_/2}" y="166" class="small" text-anchor="middle">une affiche s\'envole : un service</text>',
     '<circle cx="470" cy="96" r="5" class="tag"/><text x="480" y="97" class="small" dominant-baseline="middle">Le bar ↗</text>',
     '<text x="20" y="190" class="t">◀</text>', f'<text x="{SW_-20}" y="190" class="t" text-anchor="end">▶</text>',
     f'<rect x="20" y="236" width="{SW_-40}" height="2" fill="#E2E2E2"/><rect x="20" y="236" width="{(SW_-40)*0.35:.0f}" height="2" fill="#111"/>',
     '<text x="20" y="226" class="small">la séquence de la ruelle, au scroll</text>']
x0, x1, yl = 50, SW_ - 50, 300
m.append(f'<line x1="{x0}" y1="{yl}" x2="{x1}" y2="{yl}" class="thick"/>')
for i, n in enumerate(st_names):
    x = x0 + i * (x1 - x0) / (len(st_names) - 1)
    cur = i == 1
    m.append(f'<circle cx="{x:.1f}" cy="{yl}" r="{8 if cur else 6}" class="{"dark" if cur else "o"}" stroke-width="2"/>')
    m.append(f'<text x="{x:.1f}" y="{yl+24}" class="small" text-anchor="middle"{" font-weight=600 fill=#111" if cur else ""}>{i} {n}</text>')
MENU = f'<svg width="{SW_}" height="{SH_}" viewBox="0 0 {SW_} {SH_}">' + ''.join(m) + '</svg>'

# ───────────────────────── les contenus ─────────────────────────
REFS = [
    ('01-vue-aerienne-toits-baghdad-street-per-smedjeback.jpeg', 'Baghdad Street, Per Smedjeback', 'la plongée, les toits vivants, les câbles'),
    ('02-entree-metro-cyber-train-station.jpeg', 'Cyber Train Station', "l'entrée du métro, la lumière rasante"),
    ('03-bras-au-plafond-fuse-sketchbook.jpeg', 'FUSE Sketchbook', 'le bras sur rail au plafond'),
    ('04-bras-au-plafond-ecran-holodeck-gregor-kopka.jpeg', 'Holodeck, Gregor Kopka', "le bras qui tient l'écran du projet"),
    ('05-labo-plateforme-centrale.jpeg', 'Le labo en coupe', 'la plateforme ronde, les câbles au sol'),
    ('06-ruelle-marche-sam-donez.jpeg', 'Sci-Fi Market Alley, Sam Donez', 'les vitrines, les caisses'),
    ('07-ruelle-verticale-cables.jpeg', 'La ruelle verticale', 'LA référence de la ruelle'),
    ('08-ilot-dense-zero-parades-michel-donze.jpeg', 'Zero Parades, Michel Donze', "LA forme de l'îlot, l'arche, la cour"),
    ('09-garage-voiture-fil-de-fer.jpeg', 'Le garage', "l'atelier, le mur d'outils"),
    ('10-bar-dans-la-ruelle.jpeg', 'Le bar dans la ruelle', 'LE bar : comptoir, tabourets, lanterne'),
    ('11-portique-et-conteneur.jpeg', 'Le portique et le conteneur', 'les projets arrivent en conteneur'),
    ('12-ruelle-climatiseurs-affiches.jpeg', 'La ruelle aux climatiseurs', 'le point de fuite, les affiches'),
    ('13-ruelle-tuyaux-passerelle.png', 'La ruelle aux tuyaux', 'la rue industrielle du labo'),
    ('14-rue-en-argile-eliopsus-ange-pitisci.jpeg', 'Rue en argile, Ange Pitisci', "l'avenue, les passerelles"),
    ('15-superette-au-coin-rassvet-azamat-khairov.jpeg', 'Rassvet, Azamat Khairov', 'LE magasin, et une palette'),
    ('16-quai-de-metro-max-payne-tribute.jpeg', 'Max Payne Tribute', 'LE quai du métro'),
]
refgrid = ''.join(f'<figure><img src="references/{e(f)}" alt=""><div class="cap"><b>{i:02d}</b> {e(t)} · {e(k)}</div></figure>'
                  for i, (f, t, k) in enumerate(REFS, 1))

def th(*ns): return ''.join(f'<img class="th" src="references/{e(REFS[n-1][0])}" style="height:62px;width:92px">' for n in ns)

LIEUX = [
    ('0', 'La vue d\'ensemble', 'au chargement, l\'îlot se construit (fil de fer, argile, lumière)', '—', 'L\'accueil : le nom, une phrase, Visiter · Projets · Écrire', (1, 8)),
    ('1', 'La ruelle', 'de l\'avenue, la caméra entre dans la ruelle', 'une affiche par service s\'envole du mur ; puis au ras du sol, les feuilles de la méthode s\'envolent', 'Les services, la méthode, « Votre projet ici »', (7, 12)),
    ('2', 'Le bar', 'à mi-ruelle, sous le rideau d\'entrée', 'les ardoises, les sous-verres, les bouteilles', 'La carte (offres et prix), les avis, les outils, qui on est', (10,)),
    ('3', 'Le labo', 'le rideau de fer se lève sur la cour', 'un projet par étape : le conteneur arrive, les bras l\'ouvrent, vue éclatée, l\'écran', 'Les projets ; les rubriques sont les baies du labo', (5, 3, 4, 11)),
    ('4', 'Le magasin', 'un vol au-dessus des toits jusqu\'à l\'angle', 'le commerce grandit : en ligne, réservations, automatisation, fidélité, 3D et AR', 'Pour les commerces : ce qu\'on change pour eux', (15,)),
    ('5', 'Le bureau', 'le toit de la tour, puis la gaine de ventilation', 'le coin bureau du 19/11, ré-éclairé', 'Les coulisses, comment on travaille, le contact', (9,)),
    ('6', 'Le métro', 'l\'escalier, les portiques, le quai', 'le tableau des départs ; le trajet cache le chargement', 'Le menu (la ligne), les disponibilités, réserver un appel', (2, 16)),
    ('7', 'Le toit', 'du bureau, on sort sur le toit au crépuscule', 'la ville s\'allume', 'Les liens, les langues, les mentions, les crédits', (1,)),
]
lrows = ''.join(f'<tr><td><b class="n">{n}</b></td><td><b>{e(l)}</b></td><td>{e(en)}</td><td>{e(sc)}</td><td>{e(co)}</td><td><div class="thumbs">{th(*r)}</div></td></tr>'
                for n, l, en, sc, co, r in LIEUX)

SCENES = [
    ('1', "L'entrée du métro", 'une vue de face, déjà ta lumière dorée ; elle contient une grande partie du kit', (2, 14), 'demain matin'),
    ('2', 'La supérette au coin', 'la même lumière, la couleur, le commerce qui se développe', (15,), ''),
    ('3', 'La ruelle', 'elle part de l\'entrée du métro ; les affiches et les feuilles qui s\'envolent', (7, 12, 6, 13), 'avec 1, 2, 4'),
    ('4', 'Le bar dans la ruelle', 'dans une petite ruelle à l\'intérieur de la ruelle', (10,), ''),
    ('5', 'Le quai du métro', 'carrelage, néons, tableau des départs', (16,), ''),
    ('6', 'Le labo', 'portiques, bras au plafond, plateforme, conteneur', (5, 9, 3, 4, 11), ''),
    ('7', "La vue d'ensemble et les toits", 'citernes, paraboles, câbles, passerelles', (1, 8), ''),
    ('8', 'La tour, la ventilation, le bureau', 'le coin bureau du 19/11 dans la tour', (), ''),
    ('9', "L'assemblage", "les trajets entre les scènes, la vue d'ensemble, l'îlot", (), ''),
    ('10', 'Les animations', 'affiches, feuilles, magasin, rame, bras, ventilation, la vie ; les voitures plus tard', (), ''),
    ('11', "L'adaptation au site", 'les séquences au scroll, les recadrages 16:9 et 9:16, la profondeur, les masques', (), ''),
    ('12', 'La 2D', 'typo, menu en ligne de métro, repères, téléphone', (), ''),
]
erows = ''.join(f'<tr><td><b class="n">{n}</b></td><td><b>{e(t)}</b></td><td>{e(d)}</td><td><div class="thumbs">{th(*r)}</div></td><td class="tag2">{e(v)}</td></tr>' for n, t, d, r, v in SCENES)

BUREAU = '../hero/bureau/video/images/'

page = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>La ville, le plan</title>
<link rel="stylesheet" href="../hero/outils/plan_style.css">
<style>
body{{font-family:"Inter","Helvetica Neue",Helvetica,Arial,sans-serif}}
b{{font-weight:600;color:#111}}
.w1{{width:{W+80:.0f}px}} .w2{{width:1180px}} .w3{{width:1240px}} .w4{{width:760px}}
svg .decor{{fill:#F1F1F1;stroke:#B9B9B9;stroke-width:.8;stroke-dasharray:3 3}}
svg .walk{{fill:#FAFAFA;stroke:#CFCFCF;stroke-width:.6}}
svg .road{{fill:#ECECEC;stroke:none}}
svg .alley{{fill:#F6F6F6;stroke:none}}
svg .b1{{fill:#D6D6D6;stroke:#111;stroke-width:1}}
svg .b2{{fill:#C6C6C6;stroke:#111;stroke-width:1}}
svg .b3{{fill:#A8A8A8;stroke:#111;stroke-width:1}}
svg .place{{fill:#fff;stroke:#111;stroke-width:2}}
svg .placec{{fill:#fff;stroke:#111;stroke-width:1.5}}
svg .under{{fill:none;stroke:#111;stroke-width:1;stroke-dasharray:5 3}}
svg .dashf{{fill:none;stroke:#7A7A7A;stroke-width:1;stroke-dasharray:5 3}}
svg .dashr{{fill:none;stroke:#111;stroke-width:1;stroke-dasharray:3 2}}
svg .trench{{fill:#E4E4E4;stroke:#111;stroke-width:1}}
svg .rail{{stroke:#7A7A7A;stroke-width:1}}
svg .arch{{fill:none;stroke:#111;stroke-width:2.5}}
svg .gantry{{stroke:#111;stroke-width:1;stroke-dasharray:8 2 1 2}}
svg .shutter{{stroke:#111;stroke-width:4}}
svg .fly{{fill:none;stroke:#8A8A8A;stroke-width:1;stroke-dasharray:2 4}}
svg .big{{font-size:18px;font-weight:600;fill:#111;font-family:Inter,"Helvetica Neue",sans-serif}}
svg .earth{{fill:#F3F3F3;stroke:none}}
svg .far{{fill:#E6E6E6;stroke:#9A9A9A;stroke-width:.8}}
svg .cable{{fill:none;stroke:#111;stroke-width:.7}}
svg .stairs{{fill:none;stroke:#111;stroke-width:1}}
svg .lvl{{stroke:#D0D0D0;stroke-width:.6;stroke-dasharray:2 3}}
svg text{{font-family:Inter,"Helvetica Neue",sans-serif}}
.n{{display:inline-block;min-width:20px;height:20px;border-radius:10px;background:#111;color:#fff;font-size:11px;text-align:center;line-height:20px;padding:0 4px}}
td.tag2{{color:#6B6B6B;font-size:12px;white-space:nowrap}}
.refs{{display:flex;flex-wrap:wrap;gap:16px 12px}}
.refs figure{{display:inline-flex;flex-direction:column;gap:6px}}
.refs img{{height:180px;width:auto;max-width:330px;object-fit:cover;display:block}}
.refs .cap{{width:0;min-width:100%;font-size:11px}}
.da{{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}}
.da img{{width:100%;height:150px;object-fit:cover;display:block}}
.pair{{display:flex;gap:6px}} .pair img{{width:50%}}
.legend{{display:flex;gap:18px;flex-wrap:wrap;font-size:12px;color:#555;align-items:center}}
.legend i{{display:inline-block;width:18px;height:12px;border:1px solid #111;margin-right:6px;vertical-align:-2px}}
</style></head><body>

<div class="colw">
<section class="w1">
  <div class="stitle">La ville : le plan de l'îlot</div>
  <div class="snote">Vue du dessus, en mètres, nord en haut. Un seul îlot dense ; autour, la ville n'est qu'un décor. Les numéros sont les stations de la caméra, dans l'ordre de la visite.</div>
  {PLAN}
  <div class="legend">
    <span><i style="background:#D6D6D6"></i>4 à 6 étages</span><span><i style="background:#C6C6C6"></i>5 à 6 étages, commerces</span><span><i style="background:#A8A8A8"></i>la tour, 11 étages</span>
    <span><i style="background:#fff;border-width:2px"></i>un lieu à visiter</span><span><i style="background:#fff;border-style:dashed"></i>sous terre</span><span>· · · les vols de la caméra</span>
  </div>
</section>
<section class="w1">
  <div class="stitle">La coupe, le long de la ruelle</div>
  <div class="snote">Du sud (l'avenue) au nord. Devant, le mur de B et le bar ; au fond, plus clairs, la tour et le labo.</div>
  {COUPE}
</section>
</div>

<div class="colw">
<section class="w2">
  <div class="stitle">Les lieux</div>
  <div class="snote">Chaque lieu a une station de caméra, une entrée, une séquence au scroll et un contenu du site.</div>
  <table><tr><th></th><th>Lieu</th><th>L'entrée</th><th>Au scroll</th><th>Le contenu du site</th><th>Réf.</th></tr>{lrows}</table>
  <div class="txt"><b>Les projets dans les façades.</b> Chacun de tes projets devient une enseigne : le restaurant, la salle de jeux de Fauxvegas, la salle de sport (Fitness app, FitChallenge), l'école de langues (SpeakLoop), le cinéma (MyFlix). Au survol, l'enseigne s'allume ; au clic, on va au labo voir le projet.</div>
</section>
<section class="w2">
  <div class="stitle">La navigation</div>
  <div class="snote">Pas de promenade libre : des boutons, des repères qu'on clique, et le scroll dans chaque lieu.</div>
  <div class="row">
    {MENU}
    <ul class="list" style="width:480px">
      <li><b>La ligne de métro est le menu</b>, toujours en bas. Une station par lieu.</li>
      <li><b>Les repères dans la 3D</b> : au survol, le bâtiment s'éclaire ; au clic, la caméra y va.</li>
      <li><b>◀ ▶ et le clavier</b> pour le lieu précédent ou suivant.</li>
      <li><b>Dans un lieu, le scroll</b> fait avancer la séquence ; à la fin, « Station suivante ».</li>
      <li><b>Trois déplacements</b> : le vol (1,5 à 3 s), l'entrée faite dans Blender, le métro pour les grands sauts (il cache le chargement).</li>
      <li><b>Une adresse par lieu</b> (/ruelle, /labo…), le retour du navigateur, le référencement.</li>
      <li><b>Le texte reste en HTML</b>, posé sur la 3D : net, traduisible, lisible par Google.</li>
      <li><b>Une version sans 3D</b>, et des fondus si les animations sont réduites.</li>
    </ul>
  </div>
</section>
<section class="w2">
  <div class="stitle">Mon avis</div>
  <ul class="list">
    <li><b>L'idée rassemble tout.</b> Le bureau terminé devient un lieu, et le labo reçoit des bras accrochés au plafond (réf. 03 et 04).</li>
    <li><b>La visite guidée est le bon choix.</b> Chaque image est cadrée comme un rendu, le site marche sur téléphone, et personne ne se perd.</li>
    <li><b>Les risques :</b> la taille du travail (un seul îlot, décor de cinéma autour), le poids sur le web (des images précalculées, un lieu à la fois), trouver l'info (le menu, « Écrire » toujours visible), le texte dans la 3D (en HTML).</li>
    <li><b>Le temps :</b> plusieurs mois. On avance scène par scène, et chaque scène terminée est déjà une image montrable. Le métro permet ensuite d'agrandir la ville.</li>
  </ul>
</section>
</div>

<div class="colw">
<section class="w3">
  <div class="stitle">Tes références</div>
  <div class="snote">01 à 13 : ton dossier ~/Desktop/3D ; 14 à 16 : de Téléchargements, gardées. 02, 15 et 16 montrent le rendu voulu, en couleur ; l'argile des autres n'est que l'étape sans couleur. Ce qui revient : le kit des détails (clims, câbles, compteurs, tuyaux, enseignes), une lumière rasante, trois étages de lecture, la ruelle de face et la plongée en trois quarts.</div>
  <div class="refs">{refgrid}</div>
</section>
<section class="w3">
  <div class="stitle">La direction artistique : B, tout en couleur</div>
  <div class="snote">Décidée le 06/12 au soir. Le rendu voulu : ces trois images.</div>
  <div class="da">
    <div class="col"><img src="references/02-entree-metro-cyber-train-station.jpeg"><div class="cap"><b>02</b> la fin d'après-midi : le soleil doré entre de côté</div></div>
    <div class="col"><img src="references/15-superette-au-coin-rassvet-azamat-khairov.jpeg"><div class="cap"><b>15</b> la couleur, le ciel encore bleu, les câbles</div></div>
    <div class="col"><img src="references/16-quai-de-metro-max-payne-tribute.jpeg"><div class="cap"><b>16</b> l'intérieur : carrelage, néons, tableaux</div></div>
  </div>
  <ul class="list">
    <li><b>Une ville inventée</b>, dense comme Tokyo et Hong Kong ; les enseignes en lettres latines, des marques inventées.</li>
    <li><b>La fin d'après-midi</b> : soleil bas, longues ombres, les néons et les vitrines qui s'allument.</li>
    <li><b>Pas de personnages</b> : la vie passe par la vapeur, les clims, le linge, les néons, une rame, les oiseaux. Des voitures plus tard.</li>
    <li><b>Presque à l'identique, mais à nous</b> : la composition, la lumière et la densité de la référence ; nos objets, nos enseignes, nos détails. Pas de vraie marque, pas de copie d'une œuvre connue.</li>
  </ul>
</section>
<section class="w3">
  <div class="stitle">L'affichage : temps réel ou précalculé ?</div>
  <table>
    <tr><th></th><th>La 3D en temps réel</th><th>Les vidéos précalculées</th></tr>
    <tr><td><b>La qualité</b></td><td>celle d'un bon jeu ; les effets sont imités, le téléphone limite tout</td><td>celle de tes références, sur tous les appareils : lumière, reflets, volumes de lumière, profondeur de champ</td></tr>
    <tr><td><b>La souris</b></td><td>un vrai mouvement de caméra</td><td>un léger relief grâce à la profondeur rendue, et des boucles vivantes</td></tr>
    <tr><td><b>La densité</b></td><td>limitée par le téléphone, même en chargeant ce que voit la caméra</td><td>sans limite : seulement du temps de rendu</td></tr>
    <tr><td><b>Le poids</b></td><td>léger</td><td>15 à 30 Mo par lieu, chargés à la demande</td></tr>
    <tr><td><b>Le travail</b></td><td>long : tout réduire et refaire pour le web</td><td>plus court : on modélise comme le bureau</td></tr>
  </table>
  <div class="txt"><b>Ma recommandation : précalculé, avec trois couches de vie.</b> (1) À l'arrêt, une image en haute définition, une courte boucle et un relief à la souris. (2) Au survol, des masques rendus par Blender éclairent une enseigne ; les textes en HTML sont posés aux positions 3D exportées. (3) Les vols, les entrées et les séquences au scroll sont des suites d'images que le scroll avance ou recule. Une image carrée, recadrée en 16:9 et en 9:16. La caméra ne va que là où on l'a prévu : tout peut être rendu à l'avance.</div>
</section>
</div>

<div class="colw">
<section class="w4">
  <div class="stitle">Scène par scène, puis l'assemblage</div>
  <div class="snote">Chaque scène reproduit une image : caler la caméra sur la référence, les volumes, les objets, les matières, la lumière, un rendu comparé, ton choix, un commit. Comme au cinéma, chaque lieu est son propre décor ; les trajets les relient.</div>
  <table><tr><th></th><th>Scène</th><th>Ce qu'on y fait</th><th>Réf.</th><th></th></tr>{erows}</table>
</section>
<section class="w4">
  <div class="stitle">Les règles de modélisation</div>
  <ol class="list">
    <li>La vraie échelle en mètres, un étage de 3,2 m.</li>
    <li>La caméra calée sur la référence par ses points de fuite (méthode fSpy), l'image en fond.</li>
    <li>Un kit commun (clims, compteurs, câbles, rideaux, enseignes, caisses, poteaux), réutilisé partout.</li>
    <li>Les détails modélisés, de vraies matières.</li>
    <li>Rien ne se croise, rien ne flotte.</li>
    <li>Les scripts restent la source : un script et un .blend par scène.</li>
    <li>Les caméras et les repères en objets vides nommés, exportés pour le HTML.</li>
    <li>Les passes : l'image, la profondeur, les masques par objet.</li>
  </ol>
</section>
<section class="w4">
  <div class="stitle">Sur ton téléphone</div>
  <div class="txt">Pendant le travail, des captures du viewport (quelques secondes, sans rendu), envoyées directement. Le rendu Cycles seulement pour valider, à côté de la référence. Pas de vue 3D à tourner. Pour le visiteur sur téléphone : les images recadrées en 9:16 ; un site plus adapté viendra si le recadrage ne plaît pas.</div>
</section>
<section class="w4">
  <div class="stitle">Demain matin</div>
  <div class="txt">L'entrée du métro, d'après la référence 02 : caler la caméra sur l'image, poser les volumes en gris jusqu'à ce qu'ils se superposent à la référence, faire la liste des objets, t'envoyer les premières captures côte à côte avec la référence.</div>
</section>
<section class="w4">
  <div class="stitle">Décidé le 06/12</div>
  <ol class="list">
    <li>B, tout en couleur.</li>
    <li>Une ville inventée, dense comme Tokyo et Hong Kong, enseignes en lettres latines.</li>
    <li>La fin d'après-midi.</li>
    <li>Je modélise par scripts ; tu vois des captures.</li>
    <li>Pas de personnages ; des voitures plus tard.</li>
    <li>Pas de version 1 : scène par scène, puis l'assemblage.</li>
    <li>Le site blanc du 04/12 est oublié.</li>
    <li>Les images 14 à 16 sont gardées.</li>
  </ol>
  <div class="lbl">Décidé ensuite</div>
  <ol class="list" start="9">
    <li>L'affichage : les vidéos précalculées.</li>
    <li>La première scène : l'entrée du métro (02).</li>
    <li>Puis une ruelle qui part du métro, avec le bar dans une petite ruelle intérieure, et la supérette.</li>
    <li>D'autres scènes arriveront, au fil de tes designs.</li>
    <li>Sur le téléphone, des images recadrées ; un site plus adapté si besoin.</li>
  </ol>
</section>
</div>

</body></html>'''

out = DOS / 'planche.html'
out.write_text(page)
print('écrit', out)
subprocess.run(['node', str(RACINE / 'hero/synthese/export.mjs'), str(out), str(DOS / 'planche.png'), ECH], check=True)
