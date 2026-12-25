# Journal de production — 0.1/for (« Répéter avec for »)

## Plan

- **Décisions** : s'appuyer uniquement sur les chaînes (`str`), listes (`[1500, 2000, 750, 3000]`) et tuples (`("beignet", "bissap", "gingembre")`) déjà rencontrés dans le fil rouge de Fatou et Ibrahima à Sandaga. Annoncer `range()` comme objet de la leçon suivante sans l'utiliser dans les exemples exécutables.
- **Écarté** : `enumerate()`, `break`, `continue`, `else` de boucle et déballage `for a, b in ...`, qui font l'objet de leçons dédiées ultérieures.
- **Doutes** : aucun ; tous les comportements de `for` sont sourcés dans la documentation officielle Python 3.15.2.

## Rédaction

- **Structure** : problème du compteur manuel avec `while` → mécanisme pas à pas + analogie des tickets → schéma `./assets/for-schema.svg` → 3 exemples progressifs → 2 erreurs fréquentes (`TypeError` non-itérable, `SyntaxError`/`IndentationError`) → 2 mini-exercices → « À retenir ».
- **Corrections après premier passage** : correction de deux balises fermantes `</Erreur>` écrites par erreur `</Exemple>`, mise à jour de la sortie de `loop_behavior.py` (`GINGEMBRE` conservé après la boucle), découpage des phrases de plus de 20 mots.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Elle parcourt les éléments d'une **séquence**… » | f1, f4 |
| « La boucle `for` fonctionne aussi sur tout objet **itérable**… » | f4 |
| « Python lit l'expression après `in` une unique fois… » | f5 |
| « Python demande l'élément suivant… » | f6 |
| « Python le range dans la variable placée entre `for` et `in`… » | f6 |
| « Le bloc ne s'exécute jamais. La variable de boucle n'est même pas créée… » | f8 |
| « Au tour suivant, Python réaffecte la variable… » | f7 |
| « Après la fin de la boucle, la variable de boucle n'est pas effacée… » | f8 |
| « La boucle `for` fonctionne de la même façon sur une liste… ou sur un tuple… » | f4 |
| « Python fournit la fonction intégrée `range()`… » | f3 |
| « La documentation Python conseille plutôt de parcourir une copie… » | f2 |
