# Les textures retouchées des modèles de Sketchfab qui remplacent une partie du mobilier du quai (scène 5, élément 4 ; voir
# ville/outils/blender/quai_modeles.py) : on y efface les marques réelles et les graffitis trop appuyés, on y pose nos plaques.
#   25-panneau-sol-glissant  les deux logos du fabricant et le code-barres, recouverts du jaune voisin ;
#   26-cabine-telephonique   les tags, les autocollants (une publicité d'appels en PCV, un club de course, un « hello »), le « A »
#                            anarchiste, la carte d'un opérateur réel : effacés (le métal voisin) ; la carte remplacée par la plaque
#                            Namitel, la notice par la nôtre (ville/textures/quai_mobilier/A/plaque_tel.png, notice_tel.png).
#   23-distributeur-quai     le bleu de son ancienne livrée, sur les rebords qui gardent leur texture, passé au rouge (sa façade,
#                            ses côtés et ses touches reçoivent nos matières : quai_modeles.py).
#   28-extincteur            (mur du fond B, 12/12) l'étiquette, qui portait le logo d'un fabricant réel et « call 911 », remplacée
#                            par la nôtre (ville/textures/quai_fond/B/etiquette_extincteur.png) ; le bloc des caractéristiques à
#                            gauche (des distributeurs, leurs adresses) repeint du rouge uni du corps. Ce modèle-là arrive en
#                            Collada avec ses images à part (textures/) : on retouche l'image source, posée à l'endroit.
# Les images sont lues dans le .glb (dans l'ordre du glTF : Image_N pour Blender) ; elles s'affichent retournées de haut en bas
# sur les modèles, d'où nos plaques collées tête en bas. Les copies retouchées vont dans ville/modeles/sketchfab/<dossier>/retouche/
# (hors du dépôt, comme les modèles).
# usage : python3 ville/outils/quai_modeles_textures.py
import io, json, struct
from pathlib import Path
from PIL import Image, ImageChops, ImageFilter, ImageOps, ImageStat

RACINE = Path(__file__).resolve().parents[2]
MODELES = RACINE / 'ville/modeles/sketchfab'
FACES = RACINE / 'ville/textures/quai_mobilier/A'

def images(glb):
    """Les images d'un .glb, dans l'ordre du glTF."""
    b = glb.read_bytes(); n = struct.unpack_from('<I', b, 12)[0]; js = json.loads(b[20:20 + n]); bin0 = 20 + n + 8
    out = []
    for im in js.get('images', []):
        bv = js['bufferViews'][im['bufferView']]; o = bin0 + bv.get('byteOffset', 0)
        im = Image.open(io.BytesIO(b[o:o + bv['byteLength']]))
        out.append(im.convert('RGBA' if 'A' in im.getbands() else 'RGB'))
    return out

def boucher(img, cible, source, flou=6, accorder=True):
    """Recouvre le rectangle cible d'un morceau propre (la source, répétée s'il le faut), accordé à la teinte de son pourtour,
    les bords fondus."""
    x0, y0, x1, y1 = cible; w, h = x1 - x0, y1 - y0
    s = img.crop(source); patch = Image.new('RGB', (w, h))
    for x in range(0, w, s.width):
        for y in range(0, h, s.height): patch.paste(s, (x, y))
    if accorder:
        m = 10; tour = img.crop((x0 - m, y0 - m, x1 + m, y1 + m))
        masque = Image.new('L', tour.size, 255); masque.paste(0, (m, m, m + w, m + h))
        a = ImageStat.Stat(tour, masque).mean; b = ImageStat.Stat(patch).mean
        patch = Image.merge('RGB', [c.point(lambda v, r=(a[i] / max(b[i], 1)): min(255, int(v * r))) for i, c in enumerate(patch.split())])
    masque = Image.new('L', (w, h), 0); masque.paste(255, (flou, flou, w - flou, h - flou)); masque = masque.filter(ImageFilter.GaussianBlur(flou / 2))
    img.paste(patch, (x0, y0), masque)

def coller(img, cible, face):
    """Pose une de nos plaques, tête en bas (les textures sont retournées sur le modèle)."""
    x0, y0, x1, y1 = cible
    img.paste(ImageOps.flip(Image.open(face).convert('RGB').resize((x1 - x0, y1 - y0), Image.LANCZOS)), (x0, y0))

def aplat(img, cible, grain=None, flou=4, couleur=None):
    """Remplit le rectangle cible d'un aplat (la teinte médiane de son pourtour, ou la couleur donnée), puis lui rend le grain
    d'un morceau propre (ses seuls détails : le morceau moins son flou) ; les bords fondus."""
    x0, y0, x1, y1 = cible; w, h = x1 - x0, y1 - y0; m = 12
    if couleur is None:
        tour = img.crop((x0 - m, y0 - m, x1 + m, y1 + m)); masque = Image.new('L', tour.size, 255); masque.paste(0, (m, m, m + w, m + h))
        couleur = tuple(int(v) for v in ImageStat.Stat(tour, masque).median)
    rempli = Image.new('RGB', (w, h), couleur)
    if grain:
        s = img.crop(grain).resize((w, h), Image.LANCZOS)
        rempli = ImageChops.add(rempli, ImageChops.subtract(s, s.filter(ImageFilter.GaussianBlur(4)), 1.0, 128), 1.0, -128)
    masque = Image.new('L', (w, h), 0); masque.paste(255, (flou, flou, w - flou, h - flou)); masque = masque.filter(ImageFilter.GaussianBlur(flou / 2))
    img.paste(rempli, (x0, y0), masque)

def rougir(img, de=140, a=190, sat=90):
    """Passe au rouge les pixels bleus (la teinte de 200° à 270°, assez saturés), en gardant leur clarté."""
    alpha = img.getchannel('A') if img.mode == 'RGBA' else None
    h, s_, v = img.convert('RGB').convert('HSV').split()
    masque = ImageChops.multiply(h.point(lambda t: 255 if de <= t <= a else 0), s_.point(lambda t: 255 if t > sat else 0))
    h.paste(1, (0, 0) + h.size, masque)
    out = Image.merge('HSV', (h, s_, v)).convert('RGB')
    if alpha: out.putalpha(alpha)
    return out

def distributeur():
    d = MODELES / '23-distributeur-quai'; ims = images(d / 'modele.glb'); (d / 'retouche').mkdir(exist_ok=True)
    rougir(ims[0]).save(d / 'retouche' / 'Image_0.png')

def panneau():
    d = MODELES / '25-panneau-sol-glissant'; ims = images(d / 'modele.glb'); (d / 'retouche').mkdir(exist_ok=True)
    zones = [(570, 597, 792, 676),                                  # le logo du fabricant, devant (sous CAUTION), son « cleaners »
             (90, 196, 300, 290),                                   # le même, derrière
             (872, 70, 958, 126)]                                   # le code-barres
    grain = (600, 150, 760, 215)                                    # un jaune propre (au-dessus de WET FLOOR)
    for k in (0, 2):                                                # la couleur (un aplat, son grain), le relief (plat)
        im = ims[k]
        for cible in zones: aplat(im, cible, grain if k == 0 else None, couleur=None if k == 0 else (128, 128, 255))
        im.save(d / 'retouche' / f'Image_{k}.png')

def telephone():
    d = MODELES / '26-cabine-telephonique'; ims = images(d / 'modele.glb'); (d / 'retouche').mkdir(exist_ok=True)
    metal = (600, 300, 680, 420)                                    # le métal propre de la façade
    zones = [(815, 35, 980, 252),                                   # le tag et la publicité d'appels en PCV
             (695, 80, 725, 152),                                   # un griffonnage
             (676, 220, 760, 340),                                  # deux autocollants (dont un club de course)
             (774, 638, 852, 734),                                  # un autocollant bleu, le « A » anarchiste
             (16, 854, 104, 926)]                                   # l'autocollant « hello »
    for k in (6, 8):                                                # la couleur, le relief
        im = ims[k]
        for cible in zones: boucher(im, cible, metal, accorder=(k == 6))
        if k == 6:
            coller(im, (212, 862, 345, 940), FACES / 'plaque_tel.png')   # à la place de la carte d'un opérateur réel
            coller(im, (222, 615, 420, 700), FACES / 'notice_tel.png')   # à la place de l'ancienne notice
        else:
            for c in ((212, 862, 345, 940), (222, 615, 420, 700)): im.paste((128, 128, 255), c)   # (plates)
        im.save(d / 'retouche' / f'Image_{k}.png')

def extincteur():
    d = MODELES / '28-extincteur'; (d / 'retouche').mkdir(exist_ok=True)
    im = Image.open(d / 'textures' / 'extincteur_albedo.jpeg').convert('RGB')
    im.paste((185, 27, 26), (0, 1000, 428, 2048))                                   # les caractéristiques, les distributeurs
    im.paste(Image.open(RACINE / 'ville/textures/quai_fond/B/etiquette_extincteur.png').convert('RGB').resize((570, 854), Image.LANCZOS), (428, 1098))
    im.save(d / 'retouche' / 'extincteur_albedo.png')

if __name__ == '__main__':
    distributeur(); panneau(); telephone(); extincteur(); print('retouches écrites')
