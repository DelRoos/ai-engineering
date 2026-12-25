# Journal de production — 0.1 / booleens

## Plan

- **Décisions** : centrer la leçon sur le type `bool` (`True` et `False`), les 6 opérateurs de comparaison (`==`, `!=`, `<`, `<=`, `>`, `>=`), la distinction `=` vs `==`, les comparaisons enchaînées (`1000 <= price <= 2500`), la comparaison des nombres et des chaînes (ordre lexicographique Unicode) et la conversion `bool()`. Fil rouge : Fatou et Ibrahima au marché de Sandaga à Dakar (stock de beignets, recette en FCFA), avec un mini-exercice à Bafoussam.
- **Écarté** : `None` (notion suivante `none`), les blocs `if`/`elif`/`else` (notion `if`), les opérateurs logiques `and`/`or`/`not` (notion `and-or-not`) et `is`/`in` (notions ultérieures).
- **Doutes** : aucun.

## Rédaction

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python représente cette réponse à l'aide d'un type de valeur dédié : le **booléen** (*boolean*), noté **bool**. » | f1 |
| « Contrairement aux nombres entiers ou aux chaînes de caractères qui comptent une infinité de valeurs, le type `bool` ne possède que deux constantes : `True` (vrai) et `False` (faux). » | f1 |
| « En Python, un booléen tranche toujours : sa valeur vaut soit `True`, soit `False`. » | f1 |
| « Les calculs arithmétiques (`+`, `-`, `*`, `/`) s'exécutent toujours avant les comparaisons. » | f15 |
| « En coulisses, `bool` est une sous-classe de `int`. » | f6 |
| « Dans les calculs numériques, `False` se comporte comme `0` et `True` comme `1`. Toutefois, la documentation officielle déconseille de compter sur ce comportement : si tu veux convertir un booléen en nombre, utilise explicitement `int()`. » | f6 |
| « Python propose six opérateurs pour comparer des valeurs : » | f11 |
| « Chacun de ces opérateurs compare deux valeurs et renvoie un booléen : `True` ou `False`. » | f10 |
| « Python accepte exactement cette écriture ! » | f12 |
| « Python l'interprète comme deux comparaisons liées par un « et » logique : `1000 <= price` et `price <= 2500`. » | f12 |
| « Ensuite, Python n'évalue l'expression du milieu qu'une seule fois, et s'arrête tout de suite si la première partie est déjà fausse. » | f12 |
| « D'abord, `500` et `500.0` ont des types différents (`int` et `float`), mais Python compare leurs valeurs numériques exactes et répond `True`. » | f9 |
| « Enfin, `"dakar" < "Dakar"` donne `False`, car Python compare les chaînes caractère par caractère selon leur code numérique Unicode : » | f13 |
| « Sauf exceptions prévues comme `int` et `float`, deux objets de types différents ne sont jamais égaux. » | f8 |
| « Python refuse de deviner et lève immédiatement une `TypeError`. » | f14 |
| « Python fournit la fonction intégrée `bool()`, qui convertit une valeur en booléen si cette valeur peut être interprétée comme une valeur de vérité. » | f2 |
| « les constantes `False` et `None` ; » | f3 |
| « le zéro de tout type numérique, comme `0` (`int`) ou `0.0` (`float`) ; » | f4 |
| « les chaînes de caractères vides `""` et les collections vides. » | f5 |
