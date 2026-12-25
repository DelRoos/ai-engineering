# Journal de production — 0.1/accumulateurs

## Plan

- **Décisions** :
  - Fil rouge ancré à Cotonou (Bénin) avec Aminata, gérante d'un kiosque de transfert d'argent et participante à une tontine au marché Dantokpa.
  - Aucune notion des chapitres suivants utilisée : pas de listes (`[...]`), pas de `sum()`, pas de `def`. Uniquement `for` sur `range()` et sur `str`, `while`, `if/elif/else`, et f-strings.
  - Trois exemples progressifs : somme simple (`for` + `range`), double compteur sur une chaîne (`for` + `if/elif` + `+= 1`), et double accumulateur dans `while` (objectif d'épargne).
- **Écarté** :
  - L'utilisation de `input()` dans une boucle `while` (réservée à la leçon `valider-saisie` en fin de chapitre, et non exécutable automatiquement sans blocage).
  - La fonction `sum()`, qui sera vue au chapitre 6 avec les listes.
- **Doutes** : aucun.

## Rédaction

- **Décisions** :
  - Analogie de la caisse en bois du kiosque (initialisée à 0 FCFA le matin, remplie au fil des clients), avec sa limite explicite (la variable ne garde que le total, pas chaque billet).
  - Schéma SVG en 3 étapes (`viewBox="0 0 360 310"`, police >= 14 px, fond neutre `#f1f5f9`).
  - Deux erreurs fréquentes vérifiables : réinitialisation dans la boucle, et oubli d'initialisation (`NameError`).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Ensuite, à l'intérieur de la boucle, tu mets à jour cette variable à chaque tour… » | f5 |
| « Python calcule d'abord l'expression située à droite du signe =, puis range ce résultat dans la variable à gauche. » | f1 |
| « Python propose un raccourci appelé affectation augmentée (augmented assignment). » | f2 |
| « Cet opérateur += combine l'addition et l'affectation en une seule instruction. » | f2 |
| « L'effet sur un nombre est le même que total = total + amount, mais le nom à gauche n'est évalué qu'une fois. » | f4 |
| « Python offre le même raccourci pour les autres opérations arithmétiques : -=, *=, /=, //=… » | f3 |
| « Dans une boucle for, Python parcourt chaque caractère d'une chaîne dans son ordre d'apparition. » | f7 |
| « Une boucle while est idéale quand tu ne connais pas le nombre de tours à l'avance. » | f6 |
| « range(1, 6) produit les cinq entiers 1, 2, 3, 4 et 5 (la borne finale 6 est exclue). » | f7 (tutoriel 4.3) |
