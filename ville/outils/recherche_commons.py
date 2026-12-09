# La ville : chercher des références réelles et libres sur Wikimedia Commons, pour un élément d'une scène.
#   candidats : pour chaque thème d'un plan, interroge des catégories et des recherches, garde les photos (sans doublons),
#               télécharge leurs vignettes et en fait des planches numérotées, pour choisir à l'œil ;
#   garder    : télécharge les photos choisies (1280 px) dans recherche/<élément>/<thème>/NN.jpg et écrit sources.json
#               (titre, page, licence, auteur, d'où elle vient), comme pour les éléments précédents.
# Le plan (JSON) : {"themes": [{"nom": "1-les-trottoirs", "requetes": ["cat:Sidewalks in Tokyo", "cherche:sidewalk tiles Tokyo"],
#                   "max": 40}]}. Le choix (JSON) : {"1-les-trottoirs": [3, 7, 12]} (les numéros des planches).
# usage : /opt/homebrew/bin/python3.14 ville/outils/recherche_commons.py candidats <plan.json> <dossier de travail>
#         /opt/homebrew/bin/python3.14 ville/outils/recherche_commons.py garder <choix.json> <dossier de travail> <dossier recherche>
# Les images restent hors du dépôt (.gitignore) ; sources.json y entre.
import html, json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image, ImageDraw, ImageFont

API = 'https://commons.wikimedia.org/w/api.php'
AGENT = 'city-reference-research/1.0 (personal design research; low volume)'
EXT = ('.jpg', '.jpeg', '.png', '.webp')

def appel(params, essais=5):
    url = API + '?' + urllib.parse.urlencode({**params, 'format': 'json', 'formatversion': 2})
    for k in range(essais):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': AGENT}), timeout=40) as r:
                txt = r.read().decode()
            time.sleep(1.0)                                              # poliment : une requête par seconde
            return json.loads(txt)
        except Exception as e:
            print('  (nouvel essai)', e); time.sleep(5 * (k + 1))
    raise RuntimeError('Commons ne répond pas : ' + url)

def texte(v):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', v or ''))).strip()

def pages(requete, n):
    """Les fichiers d'une catégorie (cat:…) ou d'une recherche (cherche:…), avec leur vignette et leur licence."""
    genre, q = requete.split(':', 1)
    base = dict(action='query', prop='imageinfo', iiprop='url|extmetadata|size', iiurlwidth=1280)
    if genre == 'cat': base.update(generator='categorymembers', gcmtitle='Category:' + q, gcmtype='file', gcmlimit=min(n, 50))
    else: base.update(generator='search', gsrsearch=q, gsrnamespace=6, gsrlimit=min(n, 50))
    sortie, suite = [], {}
    while len(sortie) < n:
        r = appel({**base, **suite})
        for p in (r.get('query') or {}).get('pages', []):
            ii = (p.get('imageinfo') or [{}])[0]; m = ii.get('extmetadata', {})
            if not p['title'].lower().endswith(EXT) or not ii.get('thumburl') or ii.get('width', 0) < 800: continue
            sortie.append(dict(titre=p['title'][5:], page=ii.get('descriptionurl'), image=ii['thumburl'],
                               licence=texte(m.get('LicenseShortName', {}).get('value')),
                               auteur=texte(m.get('Artist', {}).get('value'))[:120], categorie=q))
        if 'continue' not in r: break
        suite = r['continue']
    return sortie[:n]

def telecharger(url, chemin, largeur=None):
    if os.path.exists(chemin): return
    if largeur: url = re.sub(r'/(\d+)px-', f'/{largeur}px-', url)
    for k in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': AGENT}), timeout=60) as r:
                data = r.read()
            open(chemin, 'wb').write(data); time.sleep(0.5); return
        except Exception as e:
            print('  (nouvel essai)', e); time.sleep(5 * (k + 1))

def planche(fichiers, sortie, cote=300, cols=6):
    lignes = (len(fichiers) + cols - 1) // cols
    p = Image.new('RGB', (cols * cote, lignes * cote), (30, 30, 30)); d = ImageDraw.Draw(p)
    try: police = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 28)
    except Exception: police = ImageFont.load_default()
    for i, f in enumerate(fichiers):
        try: im = Image.open(f).convert('RGB'); im.thumbnail((cote - 6, cote - 6))
        except Exception: continue
        x, y = (i % cols) * cote, (i // cols) * cote
        p.paste(im, (x + (cote - im.width) // 2, y + (cote - im.height) // 2))
        d.rectangle((x, y, x + 52, y + 36), fill=(0, 0, 0)); d.text((x + 6, y + 3), str(i + 1), fill=(255, 220, 0), font=police)
    p.save(sortie, quality=85)

def candidats(plan, travail):
    plan = json.load(open(plan)); tout = {}; vus = set()
    for th in plan['themes']:
        liste = []
        for q in th['requetes']:
            for c in pages(q, th.get('max', 40)):
                if c['titre'] in vus: continue
                vus.add(c['titre']); liste.append(c)
        liste = liste[:th.get('max', 40) * 2]
        dos = os.path.join(travail, 'vignettes', th['nom']); os.makedirs(dos, exist_ok=True)
        fs = []
        for i, c in enumerate(liste, 1):
            f = os.path.join(dos, f'{i:03d}.jpg'); telecharger(c['image'], f, 330); fs.append(f)
        if fs: planche(fs, os.path.join(travail, f'planche-{th["nom"]}.jpg'))          # (un thème sans résultat : pas de planche)
        tout[th['nom']] = liste; print(th['nom'], len(liste), 'candidats')
        json.dump(tout, open(os.path.join(travail, 'candidats.json'), 'w'), ensure_ascii=False, indent=1)   # thème après thème

def garder(choix, travail, recherche):
    choix = json.load(open(choix)); cands = json.load(open(os.path.join(travail, 'candidats.json')))
    fs = os.path.join(recherche, 'sources.json')                    # (on ajoute aux sources déjà gardées)
    sources = [x for x in (json.load(open(fs)) if os.path.exists(fs) else []) if x['fichier'].split('/')[0] not in choix]
    for th, nums in choix.items():
        dos = os.path.join(recherche, th); os.makedirs(dos, exist_ok=True)
        for k, n in enumerate(nums, 1):
            c = cands[th][n - 1]; f = f'{th}/{k:02d}.jpg'
            telecharger(c['image'], os.path.join(recherche, f))
            sources.append(dict(fichier=f, titre=c['titre'], page=c['page'], licence=c['licence'], auteur=c['auteur'],
                                categorie=c['categorie']))
        print(th, len(nums), 'gardées')
    sources.sort(key=lambda x: (int(x['fichier'].split('-')[0]), x['fichier']))
    json.dump(sources, open(fs, 'w'), ensure_ascii=False, indent=1)

if __name__ == '__main__':
    {'candidats': candidats, 'garder': garder}[sys.argv[1]](*sys.argv[2:])
