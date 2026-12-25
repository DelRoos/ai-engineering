# Journal de fabrication — 0.1/parcourir-dict

## Plan

- **Décisions** : centrer la leçon sur les trois modes de parcours (`for k in d`, `.values()`, `.items()`), la notion de vue dynamique et l'interdiction de modifier la taille du dictionnaire pendant l'itération (`RuntimeError`).
- **Écarté** : `reversed(d)` et les opérations ensemblistes sur `keys()`/`items()`, car `ensembles` et `operations-ensembles` arrivent plus tard dans le chapitre 7.
- **Doutes** : aucun.

## Rédaction

- **Décisions** : reprise du fil rouge de Fatou et Ibrahima à Sandaga pour les exemples, et variation avec Aminata (Abidjan) et Moussa (Bamako) pour les mini-exercices.
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Quand tu écris `for key in sales:`, Python parcourt directement les clés du dictionnaire » | f1 |
| « Pour travailler uniquement sur les montants, tu appelles la méthode `values()` » | f3 |
| « Pour savoir à la fois quel produit s'est vendu et pour combien, tu utilises la méthode `items()` » | f4, f5 |
| « Comme tu as déjà vu le déballage (`unpacking`), tu peux écrire `for flavor, amount in sales.items():` » | f5 |
| « Depuis Python 3.7, l'ordre d'insertion est garanti lors du parcours » | f7 |
| « Elles renvoient chacune une vue (`dictionary view`), un objet léger qui regarde directement le dictionnaire d'origine » | f6 |
| « En Python, ajouter ou supprimer des clés pendant qu'une boucle parcourt une vue perturbe l'itération » | f8 |
| « Elles restent liées au dictionnaire en direct, et elles acceptent le test d'appartenance `in` » | f6, f9 |
| « Python refuse qu'on ajoute ou qu'on retire des entrées pendant qu'une boucle lit les clés » | f8 |
| « ajoute toujours `.items()` dès que tu écris deux variables après `for` » | f5 |
