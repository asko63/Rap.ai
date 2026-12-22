# RAP.AI V1

Application web progressive (PWA) pensée pour Android. Elle peut être ajoutée à l'écran d'accueil depuis Chrome une fois déployée en HTTPS.

## Ce qui fonctionne
- Interface mobile responsive
- Paramètres d'écriture (8/16/32 mesures, ambiance, densité des rimes, débit)
- Copie et export TXT
- Historique local sur l'appareil
- Mode démo si le serveur IA n'est pas configuré

## Activer le vrai moteur IA
Le navigateur ne reçoit jamais la clé API. Elle doit être stockée uniquement côté serveur.

Variables d'environnement :
- `OPENAI_API_KEY` : clé API du fournisseur
- `OPENAI_BASE_URL` : par défaut `https://api.openai.com/v1`
- `OPENAI_MODEL` : par défaut `gpt-4.1-mini`

Le backend utilise l'API compatible Chat Completions (`/chat/completions`).

## Lancement local
1. Installer Python 3.10+.
2. `pip install -r requirements.txt`
3. Définir les variables d'environnement ci-dessus.
4. `uvicorn main:app --host 0.0.0.0 --port 8000`
5. Ouvrir `http://localhost:8000`.

## Installation Android
Déployer le dossier sur un hébergeur prenant en charge FastAPI, avec HTTPS. Ouvrir l'URL dans Chrome Android, puis menu ⋮ > Ajouter à l'écran d'accueil / Installer l'application.

## Important
Ce paquet est la V1 du projet, pas un APK natif. L'application PWA est installable depuis le navigateur après déploiement. L'utilisation du vrai moteur IA nécessite un compte fournisseur et une clé API avec facturation/quotas éventuellement applicables. Ne mets jamais la clé API dans `static/app.js` ou dans le navigateur.
