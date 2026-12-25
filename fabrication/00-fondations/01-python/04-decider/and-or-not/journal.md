# Journal de production — 0.1 / and-or-not

## Plan

- **Décisions** : centrer la leçon sur les trois opérateurs booléens `and`, `or` et `not`, leur priorité (`comparaisons > not > and > or`), l'évaluation en court-circuit et la valeur réellement renvoyée par `and` et `or` (dernier opérande évalué). Fil rouge : Moussa à Abidjan qui gère les règles de livraison et de paiement de sa boutique en ligne.
- **Écarté** : les opérateurs bit à bit (`&`, `|`, `^`) qui appartiennent à un autre niveau, les compréhensions et `any()` / `all()` (chapitre 8).
- **Doutes** : aucun.

## Rédaction

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python propose trois mots-clés pour combiner plusieurs conditions en une seule ligne : `and`, `or` et `not`. » | f1 |
| « En Python, le fonctionnement suit exactement cette logique : `x and y`… `x or y`… `not x`… » | f2, f3, f4 |
| « En Python, il existe aussi une **priorité des opérateurs** (*operator precedence*). » | f1 |
| « Python suit cet ordre précis, du plus prioritaire au moins prioritaire… » | f1, f5 |
| « C'est pour cela que `not a == b` veut dire `not (a == b)`. » | f5 |
| « Par ailleurs, Python permet d'enchaîner les comparaisons comme en mathématiques. » | f10 |
| « C'est équivalent à `5000 <= price and price <= 20000`, mais `price` n'est évalué qu'une seule fois. » | f10 |
| « Python fait pareil grâce à l'évaluation en **court-circuit** (*short-circuit*). » | f2, f3 |
| « Avec `x and y`, Python évalue `x` en premier. » | f3 |
| « Python s'arrête donc tout de suite et ne touche même pas à `y`. » | f3 |
| « Avec `x or y`, Python évalue aussi `x` en premier. » | f2 |
| « Python s'arrête là et ignore complètement `y`. » | f2 |
| « Les valeurs considérées comme fausses sont `False`, `None`, zéro (`0`, `0.0`) et les chaînes ou conteneurs vides comme `""`. » | f8 |
| « Toutes les autres valeurs sont considérées comme vraies. » | f9 |
| « Ils renvoient tout simplement le dernier **opérande** (*operand*) qu'ils ont évalué. » | f6 |
| « Pour `x and y`, si `x` est faux, Python renvoie `x` ; sinon, il renvoie `y`. » | f3 |
| « Pour `x or y`, si `x` est vrai, Python renvoie `x` ; sinon, il renvoie `y`. » | f2 |
| « Seul `not` fabrique une nouvelle valeur et renvoie toujours `True` ou `False`. » | f7 |
| « Cela permet une astuce très pratique en Python pour donner une valeur par défaut. » | f6 |
| « Or la chaîne `"Bouaké"` n'est pas vide, donc elle est toujours considérée comme vraie. » | f9 |
| « Si tu écris `if status == not is_blocked:`, Python s'arrête avant même de lancer le script avec une `SyntaxError`. » | f5 |
| « La cause vient de la priorité : `==` est plus prioritaire que `not`. » | f5 |
| « L'opérateur `not` renvoie toujours un booléen inversé, soit `False`. » | f7 |
