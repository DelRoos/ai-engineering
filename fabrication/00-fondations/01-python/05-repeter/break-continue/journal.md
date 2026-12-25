# Journal de production — 0.1/break-continue

## Plan

- **Décisions** :
  - Fil rouge Sandaga conservé avec Ibrahima qui vérifie le cahier de ventes et les codes de reçus de Fatou.
  - Exemples limités aux notions déjà enseignées (chapitres 1 à 5 : `for`, `while`, `range`, chaînes `str`, `if`, accumulateurs, `f-strings`) sans anticiper les listes (chapitre 6) ni la clause `else` des boucles (leçon suivante `0.1/else-boucles`).
  - Trois exemples progressifs : `break` dans `for` + `range` avec conservation de la variable de boucle ; `continue` pour filtrer des caractères dans une chaîne ; `while` combinant `continue` (compteur incrémenté avant) et `break`.
- **Écarté** :
  - Détail de la clause `else` sur les boucles (réservée à `0.1/else-boucles`, juste évoquée en une phrase entre parenthèses).
  - Boucles imbriquées (vues à la leçon `0.1/boucles-imbriquees`).
  - Exemples avec `input()` pour garder tous les blocs exécutables automatiquement.
- **Doutes** : aucun.

## Rédaction

- **Décisions** :
  - Schéma SVG centré sur la comparaison visuelle entre `continue` (retour au début du tour) et `break` (sortie immédiate vers la suite du script).
  - Définition claire de la différence entre `pass`, `continue` et `break`.
  - Deux erreurs fréquentes : `SyntaxError: 'break' outside loop` (avec bloc exécutable) et boucle infinie `while` avec `continue`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le mot-clé **break** permet d'arrêter une boucle avant sa fin normale » | f1 |
| « Dès que Python rencontre `break` à l'intérieur d'une boucle `for` ou `while`, il coupe court » | f1, f2 |
| « Les tours restants sont abandonnés, et le script reprend juste après la boucle » | f2 |
| « Si `break` interrompt une boucle `for`, la variable de boucle garde la valeur qu'elle avait à cet instant » | f3 |
| « Le deuxième mot-clé est **continue**, qui agit de façon plus ciblée » | f4 |
| « Dès que Python lit `continue`, il ignore le reste des lignes du bloc pour ce tour » | f4 |
| « Il remonte tout de suite en haut de la boucle pour passer au tour suivant » | f5 |
| « `break` et `continue` agissent toujours sur la boucle `for` ou `while` la plus proche qui les contient » | f1, f5 |
| « Ils ne peuvent être écrits qu'à l'intérieur d'une boucle » | f6, f7 |
| « Tu ne peux pas non plus les placer dans une fonction ou une classe définie à l'intérieur d'une boucle » | f6, f7 |
| « (Nous verrons dans la prochaine leçon comment réagir avec `else` quand une boucle se termine sans jamais exécuter `break`) » | f2 |
