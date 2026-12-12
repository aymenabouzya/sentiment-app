# Semaine 3 : l'API, notes du binôme

> Deux questions, quelques phrases chacune. Répondez avec ce que vous avez observé, pas avec le cours.

## 1. Pourquoi l'API refuse-t-elle de démarrer sans `models/sentiment.joblib`, plutôt que de démarrer et de répondre 503 ?

Le `lifespan` charge le modèle avant que l'API accepte des requêtes. En
refusant de démarrer lorsque le fichier manque, le service signale immédiatement
une configuration incomplète au lieu de paraître disponible tout en répondant
503 à chaque appel. Le 503 reste utile si le modèle devient indisponible après
le démarrage.

## 2. Un texte vide est refusé deux fois : par Pydantic, puis par `predict()`. Est-ce redondant ?

La validation Pydantic protège le contrat HTTP : elle renvoie un 422 avant
d'appeler le modèle. La vérification de `predict()` protège aussi ses appels
directs depuis d'autres modules et garde la fonction correcte hors de l'API.
Les deux contrôles se recoupent, mais se situent à des frontières différentes.
