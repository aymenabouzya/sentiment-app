# Semaine 2 : modèle de sentiment, observations

Sur le jeu de démonstration de 58 avis de test, le modèle a commis 7 erreurs.
Elles concernaient surtout des avis mitigés dont la seconde partie inverse le
sentiment initial : TF-IDF compte les mots, mais ne représente pas leur ordre
ni le retournement introduit par « mais » ou « sauf que ». Une représentation
qui prend en compte le contexte ou l'ordre des mots pourrait mieux traiter ces
cas, au prix d'un modèle plus complexe.