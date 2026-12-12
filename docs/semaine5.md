# Semaine 5 : interface Streamlit et intégration

## Architecture

- `ui/app.py` présente l'analyse d'un avis, l'analyse d'un CSV et, dans la
  version finale, un onglet d'assistant pour les supports TP6/TP7.
- `ui/client.py` encapsule les appels HTTP à FastAPI et traduit les réponses
  en verdicts ou messages d'erreur compréhensibles.
- L'API charge le modèle et calcule les prédictions; l'interface n'importe ni
  `predict()` ni le fichier `.joblib`.

## Pourquoi l'interface n'importe-t-elle jamais le modèle ?

Elle reste indépendante de scikit-learn, du modèle sérialisé et des détails
d'entraînement. Un modèle peut être remplacé sans modifier la page, et l'API
reste l'unique endroit qui applique le contrat de prédiction.

## Quel verdict est affiché ?

L'API peut renvoyer `POSITIVE`, `NEGATIVE` ou `INDETERMINE`. L'interface rend
le troisième verdict explicite : la confiance est sous le seuil d'abstention
et un humain doit trancher. Un score faible n'est pas présenté comme une
prédiction certaine.

## Que voit l'utilisateur quand l'API tombe ?

Le client vérifie la disponibilité de l'API et traduit une connexion
impossible en message indiquant de lancer FastAPI. Les erreurs de validation
et d'indisponibilité sont affichées sans prétendre qu'une prédiction a réussi.

## Analyse d'un fichier

L'onglet « Un fichier d'avis » accepte un CSV contenant une colonne `text`,
affiche les prédictions et le résumé des verdicts, puis permet de télécharger
les résultats sous forme de CSV. Les résultats dépendent du modèle présent sur
le poste; vérifiez-les avec `data/avis_exemple.csv`.

## Extension ajoutée après le TP5

Le TP7 ajoute « Assistant du cours ». Cet onglet appelle les routes RAG
`/v1/rag/*` quand l'API est démarrée avec `RAG_ENABLED=1`, que les dépendances
RAG et l'index sont prêts, et qu'Ollama est disponible localement. Le
déploiement Docker Compose du TP6 garde volontairement le RAG désactivé : son
image n'embarque ni Ollama ni les dépendances lourdes d'embedding.

## Validation

Les résultats historiques du TP5 sont consignés dans les contrôles T28 à T34
de `MARCHE-A-SUIVRE-TP5.md`. Le nombre de tests de la version finale évolue
avec les TP suivants; utilisez `python -m pytest -q` pour relever le résultat
de votre propre checkout plutôt que de reprendre un ancien total.
