# Journal de production — 0.1 / chercher-texte

## Plan

- **Décisions** : centrer la leçon sur `in` / `not in`, `startswith()` / `endswith()`, `count()` et `find()` (avec `index()` en contraste pour expliquer pourquoi `find()` renvoie `-1`). Fil rouge : Aminata à Dakar qui trie des SMS de paiement mobile money.
- **Écarté** : les conditions `if` et boucles `for` (enseignées aux chapitres 4 et 5), `rfind()` / `rindex()`, et les expressions régulières (hors programme de cette notion).
- **Doutes** : aucun.

## Rédaction

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « L'expression `x in y` renvoie `True` uniquement si `x` est une sous-chaîne de `y`. » | f1 |
| « L'opérateur `not in` fait exactement l'inverse. » | f2 |
| « Ensuite, une chaîne vide `""` est toujours considérée comme une sous-chaîne de n'importe quel texte. » | f3 |
| « Elle vérifie si la chaîne débute par un **préfixe** (*prefix*), c'est-à-dire un morceau placé tout au début. » | f4 |
| « De la même façon, la méthode `endswith()` teste la fin du texte avec un **suffixe** (*suffix*). » | f6 |
| « Python renvoie `True` dès que l'un des choix correspond. » | f4 |
| « Tu peux aussi limiter la recherche à une portion de la chaîne grâce aux arguments optionnels `start` et `end`. » | f5 |
| « La méthode `count()` renvoie le nombre d'occurrences d'une sous-chaîne dans le texte. » | f7 |
| « Python compte uniquement les apparitions qui ne se chevauchent pas. » | f7 |
| « Comme pour `startswith()`, tu peux ajouter `start` et `end` pour compter dans une zone précise. » | f7 |
| « Enfin, si tu cherches une chaîne vide `""`, `count("")` renvoie la longueur du texte plus un, car Python compte un vide avant chaque caractère et après le dernier. » | f8 |
| « La méthode `find()` renvoie le plus petit indice où la sous-chaîne est trouvée. » | f9 |
| « Elle ne plante pas et renvoie `-1`. » | f9 |
| « Tu peux aussi passer `start` et `end` à `find()` pour chercher dans une tranche précise `s[start:end]`. » | f9 |
| « Elle cherche exactement comme `find()`, mais elle lève une **ValueError** si la sous-chaîne n'est pas trouvée. » | f11 |
| « Utilise `find()` seulement si tu as besoin de connaître la position du texte. » | f10 |
| « Pour vérifier simplement si un mot est présent, préfère toujours l'opérateur `in`, beaucoup plus lisible. » | f10 |
