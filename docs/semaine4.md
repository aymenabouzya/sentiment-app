# Semaine 4 : tests approfondis et qualité, notes du binôme

> Mesures historiques du point de contrôle TP4. Refaire les commandes sur le
> dépôt et le modèle de démonstration utilisés pour la séance avant de comparer
> les résultats.

## 1. Couverture

- Avant les nouveaux tests : 91 % sur `api/`, avec six lignes non exécutées.
- Après les tests d'intégration : 97,75 %. Les lignes restantes se trouvaient
  dans le bloc de lancement direct `if __name__ == "__main__"`.

## 2. Défauts trouvés

| Symptôme | Test qui l'a révélé | Correction |
|---|---|---|
| Un texte composé de blancs était accepté par le contrat | `tests/test_limites.py` avec Hypothesis | Validation Pydantic après `strip()` |
| Le démarrage sans modèle n'était pas testé automatiquement | Tests d'intégration du chargement | Le démarrage échoue explicitement si le fichier manque |
| Des étiquettes hors contrat pouvaient atteindre la réponse | Test des classes inattendues | Correspondance explicite et type d'étiquette limité |
| Les erreurs du modèle sur des cas difficiles n'étaient pas visibles | Jeu d'or | Conservation des cas et annotation stricte de l'erreur connue |

## 3. Seuil d'abstention

La courbe mesurée sur le jeu de test de démonstration comptait 58 avis :

| Seuil | Avis traités | Exactitude des avis traités | Erreurs |
|---:|---:|---:|---:|
| 0,50 | 58 (100 %) | 87,9 % | 7 |
| 0,60 | 42 (72 %) | 95,2 % | 2 |
| 0,70 | 37 (64 %) | 100 % | 0 |

Le seuil retenu était 0,60 : 16 avis sur 58 étaient renvoyés à un humain, et
cinq erreurs de moins étaient observées sur ce jeu. Ce résultat décrit ce jeu
de test; il ne garantit pas la même précision en production.

## 4. Jeu d'or

Le bilan relevé sur 20 avis était de 8 réponses justes, 11 abstentions et une
erreur franche déclarée avec `xfail(strict=True)`. Le modèle répondait peu sur
les formulations difficiles; conserver l'erreur connue rend cette limite
visible plutôt que de l'effacer du jeu.

## 5. Outils statiques

Au départ, Ruff signalait 11 problèmes (9 après sa première passe de
correction); les corrections finales ont ramené le total à zéro. Mypy ne
signalait pas d'erreur sur les quatre fichiers API mesurés. Les défauts
comportementaux, notamment le texte composé de blancs, ont été trouvés par les
tests et Hypothesis : l'analyse statique complète les tests sans les remplacer.
