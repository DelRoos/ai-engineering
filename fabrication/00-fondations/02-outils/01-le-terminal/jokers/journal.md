# Journal de production — 0.2 / jokers

## Recherche

- **Décisions** : Utilisation des chapitres officiels du GNU Bash Reference Manual (`Shell Expansions`, `Filename Expansion`, `Pattern Matching`, `Double Quotes`) et du livre de référence *The Linux Command Line* (William E. Shotts, Jr., cité dans `fiche.md`), ainsi que la page `glob(7)` de man7.org.
- **Écarté** : Blogs généralistes non officiels.
- **Doutes** : Aucun doute majeur ; l'interaction entre `LC_COLLATE` / `globasciiranges` et `[a-z]` sous Ubuntu est bien documentée dans `Pattern Matching`.

## Extraction

- **Décisions** : 14 faits extraits avec citations mot pour mot depuis les 5 sources retenues dans `sources.yaml`.
- **Écarté** : Options avancées `extglob` et `globstar` hors programme pour ce niveau d'introduction (notions de base `*`, `?`, `[abc]`, `[a-z]`).
- **Doutes** : Aucun.

## Plan

- **Décisions** : Fil rouge avec Koffi et Aïcha à Lomé sur le site de la coopérative de karité de Kara. Progression du problème (12 brouillons Markdown) vers le mécanisme d'expansion par le shell, le tableau des jokers, les règles de frontière (`.` et `/`), les guillemets/espaces, et la sécurité avec `rm`.
- **Écarté** : `extglob` (`?(...)`, `@(...)`) et `**` (`globstar`), réservés à un usage avancé pour ne pas surcharger la leçon.
- **Doutes** : Vérifier que les exemples bash et leurs sorties sont testés en vrai dans un shell bash (via WSL ou Git Bash) pour dater exactement le relevé.

## Rédaction

- **Décisions** : Leçon rédigée autour du fil rouge de Koffi et Aïcha à Lomé (site de la coopérative de karité de Kara). Schéma SVG en 4 étapes cohérent avec les 4 étapes du texte. Sorties bash relevées en réel le 18 décembre 2026 via Git Bash.
- **Écarté** : Mention de `extglob` et `globstar` pour rester concentré sur les jokers de base (`*`, `?`, `[abc]`, `[a-z]`).
- **Doutes** : Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Ils servent à décrire un **motif** (*pattern*) pour sélectionner… » | f1 |
| « C'est `bash`, ton **shell**, qui lit le motif… » | f1 |
| « Il remplace ensuite le motif par la liste triée… » | f1 |
| « Cette opération porte le nom d'**expansion des noms de fichiers**… » | f1 |
| « 1. Tu tapes une commande contenant un caractère spécial… » | f1 |
| « 2. Juste après avoir découpé ta ligne en mots… » | f2 |
| « 3. Il remplace le mot contenant le joker… » | f1 |
| « 4. Seulement ensuite, `bash` lance la commande… » | f1 |
| « D'abord, l'assistant n'ouvre pas les tiroirs fermés… » | f5 |
| « Les fichiers commençant par un point `.` sont ignorés… » | f4 |
| « Pour construire tes motifs, `bash` reconnaît trois mécanismes… » | f6, f7, f8 |
| « Le joker `*` remplace n'importe quelle suite… » | f6 |
| « Le joker `?` est plus strict : il exige *exactement un caractère*… » | f7 |
| « Les crochets `[...]` sélectionnent *un seul caractère*… » | f8 |
| « Tu peux lister les caractères un par un… » | f9 |
| « Un `!` juste après le crochet ouvrant… » | f9 |
| « L'ordre des caractères dépend de la langue configurée… » | f9 |
| « Dans beaucoup de configurations système (locales), le tri mélange… » | f10 |
| « Le séparateur `/` doit toujours être écrit explicitement… » | f5 |
| « Ensuite, les fichiers cachés dont le nom commence par un point… » | f4 |
| « Pour les inclure, le point initial doit apparaître… » | f4 |
| « Enfin, si aucun fichier ne correspond, `bash` ne renvoie pas… » | f3 |
| « Les guillemets doubles (`"..."`) protègent un texte… » | f12 |
| « Si tu entoures un joker de guillemets… » | f1 |
| « C'est alors la commande (`ls`) qui cherche… » | f11 |
| « Quand tu tapes `ls *karite*` sans guillemets… » | f2 |
| « Il n'existe pas de corbeille ni de commande pour annuler… » | f13 |
| « Combiner `rm` avec un joker comme `*` peut donc effacer… » | f13 |
| « Tape d'abord la commande avec `ls` à la place de `rm`. » | f14 |
| « Si la liste est exacte, rappelle la ligne… » | f14 |

## Relecture expert

- **Bloquant corrigé** : Dans le tableau des jokers, `.md` a été retiré de la colonne « Correspond à » pour `*.md` (remplacé par `karite.md`, et `.gitignore` ajouté dans « Ne correspond pas à »), car un fichier commençant par `.` est ignoré par défaut sans `dotglob`.
- **Mineurs corrigés** : Précision sur les locales (sans restreindre à Ubuntu), distinction entre guillemets doubles (`f12`) et commande (`ls`) qui cherche le motif littéral, nuance sur l'erreur selon la commande, cohérence « trois mécanismes / quatre formes », clarification de l'énoncé de `jokers-2` et mention d'une variante valide dans la solution, raccourcissement des deux dernières phrases > 20 mots.
