# Journal de production — 0.1/methodes-listes (« Ajouter et retirer des éléments : les méthodes de liste »)

## Plan

- **Décisions** : centrer la leçon sur les 6 méthodes de modification d'une liste (`append`, `extend`, `insert`, `remove`, `pop`, `clear`) et sur le concept fondamental de mutabilité et de modification en place (retour `None` sauf `pop()`). S'appuyer sur le fil rouge de Fatou et Ibrahima au marché de Sandaga (gestion des commandes et des ventes).
- **Écarté** : `sort()`, `reverse()` et `copy()` qui ont leurs propres leçons plus loin dans le chapitre 6 (`trier` et `copie-listes`), ainsi que l'instruction `del` pour garder la leçon focalisée sur les méthodes de liste.
- **Doutes** : aucun ; tous les comportements des méthodes et les exceptions (`ValueError`, `IndexError`) sont sourcés dans la documentation officielle Python 3.

## Rédaction

- **Structure** : problème de la file de commandes à Sandaga → mécanisme (mutable vs immuable, modification en place, analogie de l'ardoise, 3 méthodes d'ajout, 3 méthodes de retrait, règle du retour `None`) → schéma `./assets/methodes-listes-schema.svg` → 3 exemples progressifs → 2 erreurs fréquentes (`AttributeError` sur `NoneType`, `ValueError`/`IndexError`) → 2 mini-exercices → « À retenir ».

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Avec une liste, c'est l'inverse : une liste est **mutable**… » | f9 |
| « Elles renvoient `None` par défaut. » | f7 |
| « La première est `append(valeur)`. Elle ajoute un seul élément tout à la fin… » | f1 |
| « La deuxième est `extend(itérable)`. Elle parcourt un autre itérable… » | f2 |
| « La troisième méthode d'ajout est `insert(indice, valeur)`… » | f3 |
| « Si tu passes `0` comme indice, l'élément se glisse tout au début… » | f3 |
| « Utiliser `insert()` avec la longueur actuelle de la liste revient au même que d'appeler `append()`. » | f3 |
| « Cette méthode cherche le premier élément égal à `valeur` et le supprime. » | f4 |
| « Si la valeur n'existe pas dans la liste, Python arrête le programme avec une erreur `ValueError`. » | f4 |
| « Sans argument, `pop()` retire le dernier élément de la liste et te le renvoie. » | f5 |
| « Si tu lui donnes un indice, par exemple `pop(0)`, elle retire l'élément à cette position et te le renvoie. » | f5 |
| « Si la liste est vide ou que l'indice dépasse les limites, `pop()` lève une erreur `IndexError`. » | f5 |
| « Enfin, la méthode `clear()` vide complètement la liste d'un seul coup. » | f6 |
| « Toutes les méthodes qui modifient une liste mutable en place sans renvoyer un élément précis renvoient toujours `None`… » | f8 |
