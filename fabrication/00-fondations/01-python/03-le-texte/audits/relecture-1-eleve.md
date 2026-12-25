# Relecture élève (persona Awa) — Module 0.1, Chapitre 3 : Le texte

**Fichier relu :** `00-fondations/01-python/cours/03-le-texte.mdx`  
**Prérequis supposés :** Module `0.0` (« Préparer son PC »), Chapitre 1 (« Premiers pas ») et Chapitre 2 (« Les nombres ») du module `0.1`.  
**Environnement de test :** Python 3.x sous Windows 10 (sans GPU, hors ligne).

---

## 1. Blocages, gênes et points de confort (dans l'ordre de lecture)

Aucun point **bloquant** (qui me ferait abandonner le chapitre) n'a été rencontré : tous les raisonnements principaux sont progressifs, les phrases sont courtes, et tous les exemples exécutés produisent exactement les sorties annoncées. Voici toutefois les points **gênants** et de **confort** relevés au fil de la lecture :

- **[gênant]** `03-le-texte.mdx:81` (et `306`, `461`, `686`, `930`, `1188`, `1414`) — Les sept schémas sont référencés avec `./assets/<nom>.svg` alors que le fichier `03-le-texte.mdx` est dans `cours/` et que les images sont placées dans `00-fondations/01-python/assets/` (`../assets/<nom>.svg`). En lisant directement le fichier dans le dépôt (VS Code ou GitHub), aucune image ne s'affiche — Corriger le chemin relatif ou expliquer comment afficher les schémas depuis le dépôt si la plateforme réécrit ces liens.
- **[gênant]** `03-le-texte.mdx:102, 113` (puis `709, 841`) — La fonction `repr()` apparaît dans le code de l'Exemple 1 (`repr(empty_note)`) puis dans la leçon 4 et le mini-exercice `methodes-chaines-1`, alors qu'elle n'a été enseignée ni dans les chapitres 1 et 2, ni dans le corps de la leçon 1 avant l'exemple. La parenthèse « (qui montre la représentation brute) » reste abstraite : je ne comprends pas tout de suite pourquoi `repr("")` affiche `''` avec des apostrophes alors que j'ai écrit `""` — Ajouter deux phrases d'explication avant l'Exemple 1 pour dire ce que fait `repr()` (afficher les guillemets et rendre visibles les espaces ou caractères spéciaux, comme en mode interactif).
- **[confort]** `03-le-texte.mdx:292` — L'expression « points de code Unicode » apparaît sans définition (la leçon 1 parlait simplement de « caractères Unicode »). De plus, la précision « Pour les lettres accentuées courantes saisies au clavier » laisse penser qu'il existe des accents qui ne comptent pas pour `1`, sans expliquer pourquoi — Rester à « caractères » ou préciser en un mot pourquoi (certains systèmes décomposent parfois une lettre et son accent en deux éléments).
- **[confort]** `03-le-texte.mdx:572` — L'encadré parle de `SyntaxWarning` en Python 3.12+, alors que le module `0.0` et les prérequis indiquent `Python 3.11+`. Si j'ai Python 3.11 sur mon PC, je ne verrai pas cet avertissement — Ce n'est pas faux puisque « Python 3.12+ » est précisé, mais rappeler brièvement qu'en Python 3.11 la chaîne reste simplement silencieuse éviterait un doute.
- **[gênant]** `03-le-texte.mdx:698` — Dans la partie sur `strip()`, il est conseillé d'utiliser `replace("prix", "", 1)` avant même que la méthode `replace()` et son troisième argument `count` n'aient été expliqués (ils n'arrivent qu'à la ligne 729). En lisant dans l'ordre, je ne comprends pas encore à quoi servent `""` et `1` — Ajouter un renvoi (« comme tu vas le voir juste ci-dessous avec `replace()` ») ou déplacer cette astuce dans la sous-section `replace()`.
- **[confort]** `03-le-texte.mdx:777` — Le commentaire `# Découpage sur un séparateur explicite (format CSV)` utilise le sigle `CSV` sans l'avoir expliqué — Glisser une courte définition (« format CSV, pour des tableaux séparés par des virgules ») ou parler simplement de « données séparées par des virgules ».
- **[gênant]** `03-le-texte.mdx:908, 993` — `phone.startswith(("+221", "+225"))` et `valid_prefixes = ("+221", "+225")` utilisent un tuple (`(...)`) juste après avoir découvert les listes (`[...]`) à la leçon 4. Si j'essaie d'écrire `["+221", "+225"]` avec des crochets, Python s'arrête avec `TypeError: startswith first arg must be str or a tuple of str, not list` et je ne sais pas pourquoi — Préciser explicitement que ce groupe entre parenthèses est un tuple (comme vu brièvement au chapitre 1/2) et qu'une liste entre crochets `[...]` ne fonctionne pas avec `startswith()` ou `endswith()`.
- **[confort]** `03-le-texte.mdx:1196` — La leçon 6 mentionne « `!s` pour `str()` et `!a` pour `ascii()` », mais `ascii()` n'a jamais été enseignée ni expliquée — Expliquer en quelques mots ce que fait `ascii()` (échapper les accents) ou se concentrer uniquement sur `!r`.
- **[gênant]** `03-le-texte.mdx:1210, 1212, 1261, 1288` — Les spécificateurs `:_d` et `:04d` utilisent la lettre `d` en parlant seulement du « type entier `d` », tandis que `{15000:,}` s'écrit sans `d`. Pour une francophone, `d` fait penser à « décimal » (nombre à virgule), ce qui peut prêter à confusion avec `.2f` — Préciser que `d` vient de l'anglais *decimal integer* (entier en base 10) et noter que `:_` ou `:04` fonctionnent aussi directement sur un entier.
- **[confort]** `03-le-texte.mdx:1196, 1208, 1216` — Trois options présentées dans le texte (`!r`, le format pourcentage `{ratio:.1%}`, et le remplissage centré `{title:.^20}`) n'apparaissent dans aucun des 3 exemples complets ni dans les mini-exercices — Ajouter au moins un court affichage pour `.1%` et `.^20` (ou une ligne dans l'Exemple 2/3) aiderait à vérifier qu'on sait s'en servir.
- **[confort]** `03-le-texte.mdx:1434, 1696` — Pour `EOFError`, la leçon parle de lire depuis un fichier vide et le tableau `<Vocabulaire>` parle de « fin d'un flux sans lire de données ». Le mot *flux* n'a pas été enseigné — Remplacer « d'un flux » par « d'une saisie ou d'un fichier » dans le vocabulaire pour rester accessible.
- **[gênant]** `03-le-texte.mdx:1707` — Dans `<Vocabulaire>`, l'entrée `séparateur` donne l'exemple `";".join(...)`, alors que la méthode `join()` n'est enseignée nulle part dans le chapitre 3 — Retirer `";".join(...)` de cette définition pour ne pas citer une méthode inconnue.

---

## 2. Vérification des exemples de code

Tous les exemples et scripts de démonstration du chapitre ont été vérifiés avec l'interpréteur Python :

- **42 blocs Python sans `input()`** (exemples normaux, exemples d'erreurs attendues et solutions de mini-exercices) : **42/42 conformes** aux sorties et messages d'erreur affichés dans le cours (`TypeError`, `IndexError`, `SyntaxError`, `ValueError`).
- **5 blocs Python avec `input()`** (Exemples 1 et 2 de la leçon 7, plus les mini-exercices `input-1` et `input-2`) testés en simulant les saisies clavier indiquées (`  Moussa `, `8` et `1.5`, `4`, `18500` et `3`) : **5/5 conformes** aux résultats attendus.
- **7 schémas SVG** (`chaines-schema.svg`, `indices-chaines-schema.svg`, `caracteres-speciaux-schema.svg`, `methodes-chaines-schema.svg`, `chercher-texte-schema.svg`, `f-strings-schema.svg`, `input-schema.svg`) : tous présents dans `00-fondations/01-python/assets/`, lisibles et cohérents avec le texte (indices exacts sur `DAKAR` et `RECU 5000 FCFA`), sous réserve du chemin relatif `./assets/` vs `../assets/` signalé plus haut.

---

## 3. Mini-exercices (faits avant de lire la solution)

Les 14 mini-exercices du chapitre ont tous été traités avant lecture des solutions :

| Leçon | Mini-exercice | Ma réponse / démarche | Résultat |
| --- | --- | --- | --- |
| 1. Chaînes | `chaines-1` | Concaténation avec `+`, `str(price)` et `"=" * 20` | **Réussi** |
| 1. Chaînes | `chaines-2` | Prédit `"105"`, `"HaHaHa"`, et `SyntaxError` corrigée par `"Aujourd'hui à Lomé"` | **Réussi** |
| 2. Indices et `len` | `indices-chaines-1` | `8`, `"A"`, `"-"`, `"6"` | **Réussi** |
| 2. Indices et `len` | `indices-chaines-2` | `len(message)` (16), `message[0]` (`S`), `message[-1]` (`A`), `message[-2]` (`F`) | **Réussi** |
| 3. Caractères spéciaux | `caracteres-speciaux-1` | `"""\` avec `\t` devant `2 500 FCFA` | **Réussi** |
| 3. Caractères spéciaux | `caracteres-speciaux-2` | `r"C:\rapports\avril\total.txt"` et `len("A\tB\nC") == 5` | **Réussi** |
| 4. Méthodes | `methodes-chaines-1` | Prédit `ABIDJAN` puis `'  abidjan  '` (immuabilité) | **Réussi** |
| 4. Méthodes | `methodes-chaines-2` | `raw.strip().replace("fcfa", "XOF").upper().split(" ; ")` | **Réussi** |
| 5. Chercher | `chercher-texte-1` | `True`, `False`, `2`, `25` | **Réussi** |
| 5. Chercher | `chercher-texte-2` | `startswith(("+229", "+228"))`, `count("BFA")`, `find("BFA", 1)` (`9`) | **Réussi** |
| 6. f-strings | `f-strings-1` | `(fuel_liters / distance_km) * 100` puis `f"... {consumption:.1f} ..."` | **Réussi** |
| 6. f-strings | `f-strings-2` | `total=4500`, `  4500`, `{ok}` | **Réussi** |
| 7. `input()` | `input-1` | Prédit `44` puis corrigé avec `int(input(...))` pour obtenir `8` | **Réussi** |
| 7. `input()` | `input-2` | Deux `int(input(...))`, multiplication puis affichage en *f-string* | **Réussi** |

**Bilan mini-exercices :** 14/14 réussis du premier coup.  
**Indices utilisés :** sans objet (lecture du cours uniquement, pas d'exercice séparé).

---

## 4. Ce que je sais faire maintenant

Après ce chapitre, je sais créer et assembler des chaînes de caractères (`str`), lire un caractère par son indice positif ou négatif, mesurer la longueur avec `len()`, gérer les retours à la ligne et chemins Windows (`\n`, `\t`, `"""..."""`, `r"..."`), nettoyer, remplacer et découper du texte sans modifier l'original (`strip()`, `upper()`, `lower()`, `replace()`, `split()`), chercher des motifs (`in`, `startswith()`, `endswith()`, `count()`, `find()`), mettre en forme des tableaux ou nombres avec les *f-strings*, et demander une valeur numérique ou textuelle à l'utilisateur avec `input()` en la convertissant proprement.
