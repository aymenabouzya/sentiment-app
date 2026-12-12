# Rapport de TP6 : conteneuriser l'API et la déployer avec Docker Compose

Binôme : Aymen Abouzya et Yassine Benkassou · Date : 12/12/2026

Environnement : Windows 11 Professionnel, Python 3.11.9, Docker 29.1.3,
Docker Compose 2.40.3.

## 1. Mesures

| Mesure | Valeur relevée | Contrôle |
|---|---|---|
| Contexte v1 sans `.dockerignore` | Non mesuré : le build enverrait le `.env` local et l'environnement `.venv` (2,17 Go) à Docker. | T3 |
| Contexte v1 avec `.dockerignore` | Non mesuré pour une image v1; le contexte de la construction finale n'a pas été consigné. | T3 |
| Fichier `.env` visible dans l'image v1 sans `.dockerignore` | Oui avec `COPY . .`; non vérifié dans une image v1 afin de ne pas embarquer le vrai `.env`. | T3 |
| Taille de l'image v1 | Non mesurée : image intermédiaire absente. | T4 |
| Temps de build v1 à froid (s) | Non mesuré : image intermédiaire absente. | T4 |
| Temps de build v1 après modification de `api/main.py` (s) | Non mesuré : expérience non rejouée. | T4 |
| Taille de l'image v2 | Non mesurée : image intermédiaire absente. | T5 |
| Temps de build v2 à froid (s) | Non mesuré : expérience non rejouée. | T5 |
| Temps de build v2 après modification de `api/main.py` (s) | Non mesuré : expérience non rejouée. | T5 |
| Temps de build v2 après modification de `requirements-api.txt` (s) | Non mesuré : expérience non rejouée. | T5 |
| Taille de l'image v3 (multi-étapes) | 607 Mo (`docker image ls sentiment-api`, tag local `tp6`). | T7 |

Les étapes v1 et v2 n'existent plus dans le dépôt courant; il ne serait pas
honnête de remplacer leurs mesures manquantes par les ordres de grandeur du
guide. Le build v1 sans exclusion n'a pas été rejoué, car le contexte local
contient un `.env` réel, un `.venv` de 2,17 Go et des éléments locaux non suivis.
La règle `COPY . .` implique que le `.env` serait copié sans `.dockerignore`.

## 2. Test de réception

Exécution de `python scripts/smoke_test.py` le 12/12/2026 :

```text
== Test de réception TP6 ==
1) Démarrage : docker compose up -d --wait --wait-timeout 180 --build
  [OK    ] docker compose up --wait (services healthy)
2) API
  [OK    ] GET /health répond 200 (code 200)
  [OK    ] l'API annonce son modèle ({"status":"OK","model":"tfidf-logreg (TP2, models/sentiment.joblib)","model_load)
  [OK    ] POST /predict avis positif (pas NEGATIVE) ({"text":"Livraison rapide, produit conforme, très satisfait","label":"POSITIVE",)
  [OK    ] POST /predict avis négatif (pas POSITIVE) ({"text":"Produit cassé et service injoignable, à fuir","label":"NEGATIVE","score)
  [OK    ] POST /predict texte vide refusé (422) (code 422)
3) Interface
  [OK    ] Streamlit répond (/_stcore/health) (code 200)
4) Hygiène de l'image
  [OK    ] l'API ne tourne pas en root (uid 10001)
  [OK    ] aucun .env dans l'image

5) Arrêt : docker compose down

Résultat : 9/9 vérifications réussies
```

Tests complémentaires : `tests/test_api.py` et `tests/test_tp6_conformite.py`,
**32 passed**. Les tests TP7 ont également été exécutés séparément : **15
passed**.

## 3. Réponses aux questions

1. En v1, `COPY . .` précède `RUN pip install`; toute modification copiée, y
   compris `api/main.py`, invalide donc la couche d'installation suivante. En
   v2, `requirements-api.txt` est copié et installé avant le code : une
   modification de `api/main.py` conserve la couche des dépendances, tandis
   qu'une modification de `requirements-api.txt` la reconstruit.
2. `0.0.0.0` écoute sur les interfaces du conteneur et rend le service
   accessible via le port publié. `127.0.0.1` ne serait accessible que depuis
   le conteneur lui-même. Dans Compose, `api` est le nom DNS du service sur le
   réseau partagé; `localhost` dans le conteneur UI désignerait l'UI.
3. La v3 mesurée fait 607 Mo. La taille v2 et les anciennes images v1/v2
   n'étant pas disponibles, la comparaison v3/v2 ne peut pas être vérifiée.
   Deux étapes réduisent surtout l'image si des compilateurs, en-têtes ou
   caches de construction ne sont pas nécessaires à l'exécution; ici Python et
   les dépendances d'exécution restent dans l'image finale.
4. Le volume garde le modèle hors de l'image et permet de le remplacer sans
   rebuild. En contrepartie, le déploiement doit fournir le bon fichier et les
   bonnes permissions; un volume absent ou incorrect empêche le démarrage et
   rend l'image moins autonome. Embarquer le modèle est préférable si l'on
   veut un artefact versionné, immuable et déployé/rollbacké atomiquement.
5. Sans `.dockerignore`, le build peut embarquer `.env` et ses secrets, ainsi
   que `.venv`, données et fichiers sans utilité à l'exécution. Une clé de
   service doit être fournie au runtime par un gestionnaire de secrets ou un
   secret Docker/Compose, jamais par `COPY`, Git ou un argument de build.

## 4. Difficultés rencontrées

| Symptôme (message exact) | Cause | Correction |
|---|---|---|
| Mesures v1/v2 absentes | Seules l'image finale et le Dockerfile multi-étapes sont présents; reconstruire la v1 sur le contexte local exposerait `.env` et `.venv`. | Ne pas fabriquer de valeurs; noter les mesures intermédiaires comme non mesurées. Le smoke test final a réussi 9/9. |

## 5. Extension (facultative)

Extension facultative non réalisée.

## 6. Répartition du travail

| Membre | Contributions |
|---|---|
| Aymen Abouzya | Réalisation en binôme; répartition individuelle non consignée. |
| Yassine Benkassou | Réalisation en binôme; répartition individuelle non consignée. |
