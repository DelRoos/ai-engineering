# Journal de production — 0.1/fonctions-pures

## Plan

- **Décisions** :
  - Un seul sujet : écrire des fonctions pures (sans effet de bord) en Python, en comprenant le passage par référence d'objet, la distinction mutable/immuable, la séparation calcul/affichage et le gain pour les tests.
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga (prix des beignets, jus de bissap, thiakry en FCFA).
  - Analogie : la calculatrice de poche vs le cahier de comptes rayé au stylo.
- **Écarté** :
  - `pytest` et `assert` (enseignés plus tard dans le module) : les tests dans les exemples et mini-exercices utilisent de simples comparaisons `==` affichées par `print()`.
  - `copy.deepcopy()` (hors programme immédiat, `.copy()` et `[:]` suffisent pour les exemples à un niveau).
- **Doutes** : Aucun.

## Rédaction

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Toute action visible à l'extérieur d'une fonction… » | f9, f10 |
| « À l'inverse, une fonction pure respecte deux règles simples… » | f9 |
| « En Python, une variable est un nom qui pointe vers un objet en mémoire. » | f3 |
| « Quand tu passes un argument à une fonction, Python transmet une référence… » | f1 |
| « Le paramètre de la fonction et la variable d'origine désignent alors… » | f3 |
| « Si l'objet est immuable… » | f5 |
| « Si l'objet est modifiable… » | f4 |
| « À l'intérieur d'une fonction pure, tu as tout à fait le droit d'utiliser… » | f11 |
| « La méthode list.sort() modifie la liste sur place et renvoie None… » | f8 |
| « Tu peux copier une liste avec le découpage [:] et un dictionnaire avec .copy(). » | f7 |
| « Et si ta fonction doit renvoyer plusieurs résultats… » | f6 |
| « D'abord, une fonction sans return renvoie automatiquement None. » | f2 |
| « En effet, une fonction pure est beaucoup plus simple à tester. » | f12 |
| « Le débogage devient lui aussi plus rapide. » | f13 |
