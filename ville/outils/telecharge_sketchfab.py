# Télécharge les modèles 3D de ville/modeles/sketchfab/liste.json par l'API de Sketchfab (le format glTF), chacun dans son
# dossier. Les modèles exclus (licence non commerciale, origine douteuse) sont sautés ; un dossier déjà rempli n'est pas refait.
# Le jeton d'API Sketchfab (Paramètres → Password & API) est lu dans la variable SKETCHFAB_TOKEN, jamais écrit sur le disque.
# Les fichiers restent hors du dépôt ; liste.json garde, pour chaque modèle, le nom, l'auteur, la licence et le lien (les crédits).
# usage : SKETCHFAB_TOKEN=… /opt/homebrew/bin/python3.14 -I ville/outils/telecharge_sketchfab.py
import json, os, sys, time, urllib.request, zipfile
from pathlib import Path

DOS = Path(__file__).resolve().parents[1] / 'modeles' / 'sketchfab'
UA = 'model-downloader/1.0'

def api(chemin, jeton):
    req = urllib.request.Request(f'https://api.sketchfab.com/v3/{chemin}', headers={'User-Agent': UA, 'Authorization': f'Token {jeton}'})
    return json.load(urllib.request.urlopen(req, timeout=60))

def telecharger(url, f):
    req = urllib.request.Request(url, headers={'User-Agent': UA})          # (une adresse signée : sans le jeton)
    with urllib.request.urlopen(req, timeout=600) as r, open(f, 'wb') as o:
        while bloc := r.read(1 << 20): o.write(bloc)

def main():
    jeton = os.environ.get('SKETCHFAB_TOKEN', '').strip()
    if not jeton: sys.exit('il manque SKETCHFAB_TOKEN')
    liste = json.loads((DOS / 'liste.json').read_text())
    for m in liste:
        if not m.get('dossier'): print('exclu  ', m['nom'], '—', m['exclu']); continue
        d = DOS / m['dossier']
        if d.exists() and any(d.iterdir()): print('déjà là', m['dossier']); continue
        d.mkdir(parents=True, exist_ok=True)
        try:
            liens = api(f"models/{m['uid']}/download", jeton)
            if 'glb' in liens: telecharger(liens['glb']['url'], d / 'modele.glb')
            else:
                z = d / 'gltf.zip'; telecharger(liens['gltf']['url'], z)
                with zipfile.ZipFile(z) as zz: zz.extractall(d)
                z.unlink()
            taille = sum(f.stat().st_size for f in d.rglob('*') if f.is_file()) / 1e6
            print('gardé  ', m['dossier'], f'{taille:.1f} Mo')
        except Exception as e:
            print('ÉCHEC  ', m['dossier'], e)
        time.sleep(1)

if __name__ == '__main__':
    main()
