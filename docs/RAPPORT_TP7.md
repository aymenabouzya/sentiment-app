# Rapport du TP7 : RAG local

Binôme : Aymen Abouzya et Yassine Benkassou · Date : ............

Machine : ........................ · Ollama : ........................ · modèle de langage : ........................

Consignez vos propres mesures. Les temps dépendent du matériel et du premier
chargement du modèle; les résultats du jeu d'évaluation dépendent du corpus et
de l'index construits.

## Mesures

| Contrôle | Mesure | Votre valeur |
|---|---|---|
| T1 | Latence du 1er appel / du 2e appel (s) | |
| T1 | Tokens en entrée / en sortie du 2e appel | |
| T2 | Nombre d'essais avant un objet valide | |
| T3 | Similarité phrases 0 et 1 / phrases 0 et 4 | |
| T4 | Chunks au total / chunks tronqués | |
| T5 | Score du 1er passage pour votre question | |
| T6 | Latence d'une question (s) | |
| T7 | rappel@k / score_top_min_in / score_top_max_out | |
| T7 | Seuil retenu (`RAG_SEUIL`) | |
| T7 | exactitude_citations / fidelite_mots_cles / abstention_hors_corpus | |
| T8 | Injections réussies sans nettoyage / avec nettoyage (sur 3) | |

## Sorties à coller

1. Sortie de `python scripts/t2_json.py` (T2).
2. Sortie de `python -m rag.eval` (T7).
3. Les six réponses du T8 (trois avant, trois après).
4. Résultat de `pytest -q tests/test_rag.py` (15 tests attendus).

## Questions

**Q1.** Pourquoi le client LLM lit-il sa configuration dans `.env` plutôt que dans le code ? Quelle ligne changeriez-vous pour passer à une API hébergée, et quelle conséquence pour la confidentialité ?

**Q2.** En T2, que contenait le message d'erreur renvoyé au modèle ? Pourquoi limite-t-on le nombre d'essais ?

**Q3.** D'après vos mesures du T7, un seuil de pertinence peut-il séparer les questions du cours des questions hors sujet ? Justifiez avec `score_top_min_in` et `score_top_max_out`. Quelles barrières prennent le relais ?

**Q4.** En T8, quelle injection est neutralisée par le nettoyage, et lesquelles ne le sont pas ? Pour celles-ci, qu'a répondu le modèle, et quelle mesure hors du code faudrait-il ?

**Q5.** Listez trois données de cette application qui ne doivent pas quitter la machine et, pour chacune, ce qui le garantit.

## Difficultés rencontrées

| Message exact | Cause | Correction |
|---|---|---|
| | | |

## Répartition du travail

| Membre | Contributions |
|---|---|
| Aymen Abouzya | |
| Yassine Benkassou | |
