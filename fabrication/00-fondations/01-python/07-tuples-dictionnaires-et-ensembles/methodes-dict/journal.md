# Journal de production — 0.1/methodes-dict (« Lire sans erreur et mettre à jour : get, setdefault, update »)

## Plan

- **Décisions** : centrer la leçon sur les trois méthodes du titre (`get`, `setdefault`, `update`) en expliquant clairement ce qui les distingue (lecture seule vs insertion conditionnelle vs mise à jour en place qui écrase). Utiliser le fil rouge de Fatou et Ibrahima au marché de Sandaga (gestion des prix et des stocks de beignets et boissons).
- **Écarté** : `keys()`, `values()`, `items()` (vus dans la leçon suivante `parcourir-dict`) et `pop()` / `popitem()` / l'opérateur `|` pour rester focalisé sur les trois méthodes demandées et traiter chacune en profondeur.
- **Doutes** : aucun ; tous les comportements (`get`, `setdefault`, `update`, `KeyError`, ordre d'insertion, retour `None`) sont sourcés dans la documentation officielle Python 3.

## Rédaction

- **Structure** : problème de lecture d'un parfum absent à Sandaga → mécanisme (`get`, `setdefault`, `update`, analogie du classeur d'Ibrahima et limite avec `[]`) → schéma `./assets/methodes-dict-schema.svg` → 3 exemples progressifs → 2 erreurs fréquentes (`update()` réaffecté à `None`, `get(k, [])` qui n'insère pas la liste) → 2 mini-exercices → « À retenir ».

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Quand tu demandes une clé absente avec des crochets `d[cle]`, Python lève une **KeyError**… » | f1 |
| « Elle cherche la clé dans le dictionnaire et renvoie sa valeur si elle existe… » | f2 |
| « Si la clé manque, `get()` renvoie `defaut` au lieu de planter… » | f2 |
| « Sans second argument, cette **valeur par défaut** (*default value*) vaut `None`… » | f2 |
| « Si la clé existe déjà, elle renvoie simplement sa valeur actuelle sans rien changer… » | f3 |
| « Si la clé est absente, elle insère cette **paire clé-valeur** (*key-value pair*) avec `defaut`, puis renvoie `defaut`… » | f3 |
| « Là encore, `defaut` vaut `None` par défaut si tu ne le précises pas… » | f3 |
| « Tu peux lui passer un autre dictionnaire, une suite de paires de deux éléments (comme des tuples), ou des arguments nommés comme `bissap=500`… » | f5 |
| « Si la clé existe déjà, `update()` écrase l'ancienne valeur avec la nouvelle… » | f4 |
| « Un dictionnaire conserve l'ordre d'insertion de ses clés… » | f6 |
| « Quand `update()` modifie une clé déjà présente, cette clé garde sa place d'origine… » | f6 |
| « Comme `append()` sur une liste, `update()` modifie le dictionnaire **en place** (*in-place*) et renvoie toujours `None`… » | f4, f7 |
