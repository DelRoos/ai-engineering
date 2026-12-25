# Journal de production — 0.1/trier

## Plan

- **Décisions** :
  - Fil rouge poursuivi à Dakar (marché de Sandaga) avec Fatou et Ibrahima, puis Abidjan (écarts de caisse) et Cotonou (Nadia, gestion de stock).
  - Aucune notion des chapitres suivants utilisée : pas de `def` (chapitre 10), pas de `lambda` (chapitre 11), pas de tuples/dictionnaires (chapitre 7), pas de compréhension de liste (chapitre 8).
  - Pour `key=...`, utilisation exclusive de fonctions et méthodes déjà connues (`len`, `str.lower`, `str.casefold`, `abs`), avec mention explicite que la création de ses propres clés sera vue au chapitre sur les fonctions.
  - Trois exemples progressifs : tri croissant/décroissant avec `sorted()` vs `.sort()`, tri avec `key=str.lower` et `key=len` (stabilité), et tri avec `key=abs` + `reverse=True` suivi du piège `TypeError` sur types mélangés.
- **Écarté** :
  - `lambda` et `operator.itemgetter` / `attrgetter` (chapitres 7, 10 et 11).
  - `functools.cmp_to_key` et `locale.strxfrm` (hors niveau débutant).
- **Doutes** : aucun.

## Rédaction

- **Décisions** :
  - Analogie des fiches de produits sur un comptoir avec des post-it portant la clé de comparaison, en précisant la limite (les fiches physiques sont déplacées, alors que `sorted()` renvoie une nouvelle liste et laisse l'originale intacte).
  - Schéma SVG `assets/trier-schema.svg` (`viewBox="0 0 360 332"`, police 14 px, palette pastel contrastée compatible fond clair et sombre).
  - Trois termes techniques introduits : `key` (catégorie A, en français : clé de tri), `tri en place` (*in-place sort*, catégorie B) et `tri stable` (*stable sort*, catégorie B).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour ranger des éléments dans l'ordre, Python propose la fonction intégrée sorted(). » | f1 |
| « Tu lui donnes une liste entre parenthèses, et elle renvoie une nouvelle liste triée. » | f1 |
| « De plus, sorted() fonctionne sur n'importe quel itérable... » | f7 |
| « Par défaut, sorted() range les nombres du plus petit au plus grand. » | f3 |
| « Cette méthode réalise un tri en place : elle modifie directement la liste existante et renvoie None. » | f6 |
| « Par ailleurs, .sort() n'existe que pour les listes. » | f7 |
| « En pratique, si tu n'as pas besoin de garder l'ordre initial, .sort() économise un peu de mémoire. » | f6 |
| « Pour classer les recettes de la plus élevée à la plus basse, tu ajoutes l'argument nommé reverse=True. » | f4 |
| « Par défaut, ce paramètre vaut False. » | f4 |
| « Quand tu passes reverse=True, Python renverse le sens des comparaisons et trie en ordre décroissant. » | f4 |
| « Les paramètres key et reverse de sorted() doivent obligatoirement être écrits avec leur nom suivi du signe =. » | f2 |
| « C'est le rôle de la key (en français : clé de tri). » | f3 |
| « Tu lui donnes le nom d'une fonction qui prend un seul élément et renvoie une valeur de comparaison. » | f3 |
| « Pendant le tri, Python appelle cette fonction une seule fois sur chaque élément pour obtenir sa clé. » | f8 |
| « Ensuite, il compare ces clés entre elles et range les éléments d'origine dans l'ordre obtenu. » | f3 |
| « key=str.lower trie des chaînes sans tenir compte des majuscules ni des minuscules. » | f3 |
| « Tu peux aussi utiliser key=str.casefold pour comparer sans tenir compte de la casse. » | f11 |
| « Pour du texte, elle classe les mots selon le numéro Unicode de chaque caractère. » | f12 |
| « Python refuserait cet appel avec une TypeError. » | f2 |
| « Parce que sorted() garantit un tri stable. » | f5 |
| « Quand deux éléments obtiennent la même clé de comparaison, Python conserve toujours leur ordre d'arrivée dans la liste d'origine. » | f5 |
| « Cette règle reste vraie même quand tu ajoutes reverse=True. » | f9 |
| « Python lève une exception TypeError car il ne sait pas si un nombre est plus petit ou plus grand qu'un mot. » | f10 |
