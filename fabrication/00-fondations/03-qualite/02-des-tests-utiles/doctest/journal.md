# Journal de fabrication — `0.3/doctest`

## Recherche — 27 décembre 2026

### Décisions
- Pages retenues : `doctest` de Python 3.14 (elle couvre presque tout), le guide de pytest 9.0.x sur les doctests, et `sys.displayhook` pour prouver que le mode interactif affiche le `repr()`.
- La page de Python est annoncée pour la 3.14.11, les relevés viennent de la 3.14.8.

### Écarté
- Page française de `doctest` (3.14) : lue. L'introduction et la partie « Avertissements », les plus utiles ici, y sont restées en anglais. La page anglaise est citée.
- Cours CSC110/111 de l'université de Toronto (« Testing Functions I ») : lu, non cité. Version archivée de 2022-2023, licence non indiquée. Il fait le même partage : exemples simples dans la docstring, tests complets avec pytest.
- Real Python, dev.to et autres articles trouvés par la recherche : non lus.

### Doutes
- Aucun.

## Plan — 27 décembre 2026

### Décisions
- L'exemple faux est celui des 21 000 FCFA de Salif : 232 était la réponse de la version A. Petit écart de récit : au chapitre 1, la docstring de `compute_fee` n'avait pas d'exemple. La leçon annonce avant le code que seule la docstring change.
- Lien avec le module 0.1, qui dit que Python ne vérifie jamais qu'une docstring correspond au code.
- Exemple 2 : guillemets et ensemble, deux échecs qui ne viennent pas du code. Les autres pièges sont dans un tableau.

### Écarté
- `if __name__ == "__main__": doctest.testmod()` : une deuxième façon de lancer, inutile ici.
- `NORMALIZE_WHITESPACE`, `SKIP`, `NUMBER`, `doctest_optionflags`, `getfixture` : trop pour une première leçon.
- `addopts = ["--doctest-modules"]` : la configuration est aux leçons 2.5 et 2.7.
- Comment rédiger une docstring : chapitre 5.

### Doutes
- Aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés du 27 décembre 2026, Python 3.14.8, pytest 9.0.3, macOS, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Dans `audits/releves/`, le dossier est remplacé par `/home/awa/frais-doctest`, `platform darwin` par `linux`, et le chemin de Python dans le relevé 15 par `/usr/lib/python3.14/`. La leçon montre un seul chemin (exemple 1) et le dit.
- Les fichiers titrés et les lignes à ajouter ont été extraits du MDX et rejoués dans l'ordre de la leçon, dans un dossier neuf.
- Les relevés 13 à 16 et 18 à 21 viennent d'un petit `demo.py`, que la leçon ne fait pas créer.
- `list_cities` : sur 8 lancements du même fichier (série du 27 décembre refaite après la relecture), 5 ont montré deux échecs et 3 un seul (`split_name`). La première série donnait 4 et 4. Les deux cas sont gardés (06 et 06b). La leçon prévient avant la sortie.
- « un Python plus ancien peut écrire `1 items` » : vu avec le Python 3.9.6 de macOS, sur un autre petit fichier.
- Couleurs : la page de Python dit que la sortie est colorée par défaut depuis la 3.13. Les relevés sont faits sans couleur.

### Écarté
- Montrer un échec de `pytest --doctest-modules` : la leçon donne déjà la forme `Expected` / `Got`. Relevé fait pendant les essais.

### Doutes
- La prononciation proposée pour « doctest » est une approximation de l'auteur.
- Ubuntu et Windows n'ont pas été essayés ; la leçon ne montre rien qui dépende du système, sauf le chemin.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python ne vérifie jamais qu'une docstring dit encore vrai » | déjà enseigné (0.1, `docstrings`) |
| « Les trois chevrons sont l'invite du mode interactif » | déjà enseigné (0.1, `mode-interactif`) |
| « Il cherche ces morceaux de séance, les exécute et vérifie… » | f1 |
| « Il lit la docstring du fichier et celles de ses fonctions… » | f2 |
| « Les noms du fichier sont déjà disponibles » | f4 |
| « Celui-ci s'arrête au prochain `>>>` ou à la première ligne vide » | f3 |
| « doctest, lui, refuse un seul caractère de différence » | f5 |
| Échec `Expected` / `Got`, `line 14`, code `1` | relevé 01 |
| « le silence veut dire qu'aucun exemple n'a échoué », code `0` | f6 ; relevé 02 |
| « Une docstring sans exemple donne aussi un silence » | relevé 20 |
| « Ajoute `-v` : doctest détaille chaque essai et finit par un bilan » | f7 ; relevé 03 |
| « Il vérifie la première ligne de la trace, puis le type et le message » | f8, f9, f10 |
| « le bilan annonce `3 passed` » ; « Si tu écris `montant refusé`, l'exemple échoue » | relevés 04, 05 |
| « En mode interactif, Python affiche le `repr()` du résultat, sauf si c'est `None` » | f16 ; relevé 19 |
| « Il l'exécute pour de vrai » | f1 ; relevé 21 (l'exemple crée un fichier) |
| « Placé juste sous un autre exemple, `>>` se colle à son résultat » | relevé 18 |
| « Sinon, il va jusqu'à la fin de la docstring » | déduction ; relevé 01 (`232` finit la docstring) |
| « Python ne garantit pas l'ordre d'affichage d'un ensemble » | f11 ; relevés 06, 06b |
| « Relance : le silence revient, à chaque fois » | relevé 07 (5 lancements) |
| Tableau : flottant, `round`, `<BLANKLINE>` | f12 ; relevé 16 |
| « `ELLIPSIS`, qui accepte `...` à la place d'un morceau de texte » | f13 |
| « `python -m pytest` affiche `2 passed` » | relevé 08 |
| « l'option `--doctest-modules`, qui les cherche dans les fichiers Python » | f17 ; relevé 09 |
| « une docstring avec des exemples compte pour un seul test » | relevé 09 (3 exemples, 1 point) |
| « il ne montre par défaut que le premier exemple faux de chaque docstring » | f18 |
| « une docstring remplie de cas obscurs… » | f15 |
| « deux ou trois exemples » | conseil de la leçon |
| Erreur « Ma phrase se retrouve dans Expected » | f3 ; relevé 13 |
| Erreur « doctest ne dit rien » (`>>`, `doctest.py`, espace oublié) | relevés 14, 17, 15 |
| Réponses du mini-exercice 1 | relevé 10 |
| Réponses du mini-exercice 2 | relevés 11, 12 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| doctest (le) | A | — | Module de Python qui lance les exemples écrits après `>>>` dans les docstrings et compare ce qui s'affiche au texte attendu ; aussi, un de ces exemples | « dok-test » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

Version d'avant : `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`. Toute la leçon a été rejouée après les corrections.

- **1** : phrase sur le README supprimée, avec le fait f14 et son relevé. Une clôture Markdown collée au résultat fait échouer un exemple juste.
- **2** : « une docstring avec des exemples compte pour un seul test », et « par défaut » ajouté.
- **3** : « ou un nombre plus petit que prévu », et le cas du `>>` collé sous un autre exemple (relevé 18).
- **4** : la dernière ligne de la trace « contient » `lacks blank after >>>` (relevé 15).
- **5** : « sauf si c'est `None` » (relevé 19).
- **6** : « Dans `assert a == b`, Python compare deux valeurs. »
- **7** : la fin de la docstring termine aussi le texte attendu. Phrase à part, sans renvoi : la page citée ne le dit pas.
- **8** : exception notée ici, pas dans la leçon. Par défaut, `1` attendu accepte `True`, et `0` accepte `False` (`DONT_ACCEPT_TRUE_FOR_1`, page `python-doctest` ; relevé 19). Aucune question de QCM ne doit en dépendre.
- **9** : avertissement ajouté à l'étape 2 (relevé 21).
- **10** : longueur mesurée après corrections avec les fonctions de `contenu.py` : 1667 mots. Rien d'autre à couper.
- **11** : le glossaire est ajouté par l'intégrateur.
- Refusé : rien.

## Corrections après la relecture élève (27 décembre 2026)

Passages corrigés par la session principale, d'après `../relecture-eleve-chapitre-2.md`. Version précédente : `brouillons/avant-awa.mdx`.
