# sentiment-app

Application pédagogique fil rouge pour le cours *Développement et déploiement
d'applications intelligentes*. Le dépôt réunit le cadrage, le modèle de
sentiment, l'API FastAPI, l'interface Streamlit, le déploiement Docker Compose
(TP6) et un assistant RAG local sur les supports de cours (TP7).

## Architecture

- `src/`: entraînement, évaluation et prédiction du modèle de sentiment.
- `api/`: API FastAPI (`/health`, `/predict`) et routes RAG (`/v1/rag/*`).
- `ui/`: interface Streamlit pour un avis, un fichier CSV et l'assistant du cours.
- `rag/`, `llm/`: index Chroma, embeddings, génération locale et validation des citations.
- `TP6/`, `data/corpus/`, `docs/`: énoncés, guides, supports et comptes rendus.
- `tests/`: tests API, interface, modèle, conteneurisation et RAG.

## Installation locale

Python 3.11 ou plus récent est recommandé. Depuis la racine du dépôt :

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\make_demo.py
python src\train.py
Copy-Item .env.example .env
```

Sous Linux/macOS, activez l'environnement avec `source .venv/bin/activate` et
remplacez les séparateurs Windows par `/`.

Lancer l'API et l'interface dans deux terminaux :

```powershell
uvicorn api.main:app --reload
streamlit run ui/app.py
```

L'API est disponible sur `http://localhost:8000`; l'interface sur
`http://localhost:8501`.

## Assistant RAG local (TP7)

Le RAG est facultatif. Il utilise Ollama sur la machine et un modèle
d'embeddings téléchargé une fois. Suivez `data/corpus/TP7_prerequis.md` pour
installer Ollama, PyTorch CPU et les dépendances de `requirements-rag.txt`.
Après avoir préparé ces dépendances et le modèle d'embedding :

1. Dans `.env`, réglez `RAG_ENABLED=1` (la valeur par défaut est `0`).
2. Vérifiez les valeurs `LLM_BASE_URL`, `LLM_MODEL` et `EMB_MODEL`.
3. Lancez `python -m rag.ingest`, puis redémarrez `uvicorn api.main:app`.

L'onglet « Assistant du cours » utilise alors `/v1/rag/ask`. En l'absence de
serveur Ollama, d'index ou de dépendances RAG, utilisez l'application de
sentiment seule.

## Docker Compose (TP6)

Avec Docker démarré, un modèle entraîné et un `.env` local :

```powershell
docker compose up --build --wait
```

Compose lance l'API de sentiment et l'interface. L'image de base n'embarque
pas les dépendances RAG ni Ollama : le RAG reste désactivé dans Compose afin de
garder le déploiement léger. Les autres paramètres sont dans `.env.example`.
Ne versionnez jamais `.env`, les modèles `.joblib` ou l'index `data/chroma/`.

## Vérification

```powershell
python -m pytest -q
python -m pytest -q tests\test_api.py tests\test_tp6_conformite.py
python -m pytest -q tests\test_rag.py
```

Les tests du RAG utilisent un faux LLM et un index temporaire; ils ne
n'appellent pas Ollama. Le test de réception Docker est distinct :
`python scripts\smoke_test.py`.

Les énoncés, marches à suivre et rapports des TP1 à TP7 sont conservés dans le
dépôt. Les comptes rendus `docs/semaine*.md` sont des éléments pédagogiques
historiques; adaptez les mesures à vos propres exécutions.
