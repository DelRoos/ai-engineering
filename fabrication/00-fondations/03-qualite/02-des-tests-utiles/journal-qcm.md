# Journal du QCM du chapitre 2 (0.3)

Écrit le 27 décembre 2026. 18 questions, `0.3-q19` à `0.3-q36`. O2 : 4 questions ; O1 : 14. Non relu.

## Relevés

Python 3.14.8, pytest 9.0.3, pytest-cov 7.1.0, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`, sur un Mac. Un dossier `qNN` par question, dans le dossier temporaire `ch2/qcm/` (non gardé dans le dépôt). Les blocs de code et de sortie du QCM ont été comparés aux fichiers lancés et aux relevés par un script. Les sorties sont des extraits, sans retouche. Seul écart : q25, où le relevé fait varier `expected` avec `parametrize`.

## Preuves

| Question | Leçon (`notion`) | Objectif | Piège testé | Phrase du cours | Relevé |
| --- | --- | --- | --- | --- | --- |
| 0.3-q19 | 2.1 `couverture` | O2 | Lire `7->9` comme une suite de lignes, ou prendre le chemin à l'envers | « `6->8` donne le chemin oublié » | `91%   7->9` ; avec `("seconde", 1)` : 100 % |
| 0.3-q20 | 2.1 `couverture` | O2 | Croire que l'outil connaît la règle | « Il lit ton fichier et liste les lignes qui auraient pu être exécutées. » | 100 % avec les branches ; 3 ans : `assert 300 == 0` ; `--cov-fail-under=100` : réussi |
| 0.3-q21 | 2.1 `couverture` | O2 | Prendre 78 % pour un bon résultat | « Un pourcentage moyen peut donc cacher une fonction jamais appelée. » | 9 instructions, 2 manquées, `13-14` ; le test importe sans appeler |
| 0.3-q22 | 2.1 `couverture` | O2 | Faire monter le chiffre au lieu de tester | « Quand le pourcentage devient l'objectif, on écrit des tests faciles pour le faire monter. » | départ : 64 %, code 1. a : 100 %. b : 100 %, 3 verts. d : 100 %. Seuil de 50 (au lieu de 60) : code 0 |
| 0.3-q23 | 2.2 `tester-fichiers` | O1 | Croire que `tmp_path` change le dossier de travail | « `tmp_path` ne change pas ce dossier : il te donne seulement une adresse. » | départ : `FileNotFoundError`, `orders.txt` créé dans le dossier courant. a : rouge. b : vert, fichier dans le dossier courant. c : vert, rien dehors. d : `ImportError` |
| 0.3-q24 | 2.2 `tester-fichiers` | O1 | Oublier l'en-tête dans le fichier de test | « Par défaut, il prend la première ligne du fichier comme noms de colonnes. » | `KeyError: 'name'` ; avec `name,city` : vert ; fichier vide : `[]` |
| 0.3-q25 | 2.3 `capsys` | O1 | Oublier le dernier `\n`, ou attendre une liste | « Seuls les sauts de ligne `\n` y séparent les lignes. » | a : vert ; b et d : rouges ; c non lancé (une liste n'est jamais égale à un texte) |
| 0.3-q26 | 2.3 `capsys` | O1 | Confondre renvoyer et afficher | « `print` affiche un texte, mais ne le renvoie pas » | `assert '' == …` ; `print` : vert ; `-s` : rouge ; `captured.err` : vide aussi |
| 0.3-q27 | 2.4 `monkeypatch` | O1 | Viser le mauvais module ; double sans argument ; valeur au lieu d'une fonction | « Le double doit accepter les mêmes arguments que la vraie fonction » | a : `AttributeError` ; b : vert ; c et d : `TypeError` |
| 0.3-q28 | 2.4 `monkeypatch` | O1 | Changer l'environnement à la main | « Dans le même lancement, les tests suivants resteraient bloqués sur ton dimanche. » | groupe : 1 failed, 1 passed ; second seul : vert ; `setenv` : 2 passed |
| 0.3-q29 | 2.5 `marqueurs` | O1 | Croire que `skip` ou un `xfail` simple préviennent en rouge | « une réussite inattendue devient un échec » | avec le bug : strict `x`, simple `x`, skip `s`, perso `F` ; réparé : `F`, `X`, `s`, `.` |
| 0.3-q30 | 2.5 `marqueurs` | O1 | Croire que `xfail` accepte toute erreur | « Si le test échoue avec une autre exception, pytest le compte comme un échec ordinaire » | avant : `x` ; après : `F`, `TypeError` |
| 0.3-q31 | 2.6 `doctest` | O1 | Laisser une ligne vide dans le texte attendu | « Celui-ci s'arrête au prochain `>>>` ou à la première ligne vide » | `<BLANKLINE>` : silence, code 0 ; les trois autres : échec, code 1 |
| 0.3-q32 | 2.6 `doctest` | O1 | Compter les exemples au lieu des docstrings | « une docstring avec des exemples compte pour un seul test » | `collected 4 items` ; sans l'option : 2 |
| 0.3-q33 | 2.7 `organiser-tests` | O1 | Tester un détail interne | « Vérifie le résultat visible » | avant : 4 passed ; après : 1 failed (`split_line`), 3 passed |
| 0.3-q34 | 2.7 `organiser-tests` | O1 | Tester une limite dans le bilan ; tester une constante | « Un test unitaire n'en désigne qu'un. » | a et c rouges ; b et d verts |
| 0.3-q35 | 2.8 `tdd` | O1 | Passer au code sur un rouge sans rapport avec la règle | « Un bon rouge montre un résultat faux, pas une faute de nom ou d'import. » | les quatre messages, un dossier chacun |
| 0.3-q36 | 2.8 `tdd` | O1 | Changer le résultat attendu pour retrouver du vert | « Si un test devient rouge, ton rangement a changé un résultat » | avant : 3 passed ; après : `assert 700 == 1000` |

## Questions liées à une commande ou à une sortie précise

À revoir si la leçon change :

- 2.1 : q19 (flèche de `Missing`), q20 (`--cov-fail-under`), q21 et q22 (tableau, ligne `FAIL Required test coverage`).
- 2.2 : q23 et q24 (noms des erreurs).
- 2.3 : q25 et q26 (texte de la capture).
- 2.4 : q27 (`setattr` avec trois arguments), q28 (`setenv`).
- 2.5 : q29 et q30 (lettres `x`, `X`, `F`, `s`, options `strict` et `raises`).
- 2.6 : q31 (`<BLANKLINE>`), q32 (compte de `--doctest-modules`).
- 2.8 : q35 (messages d'erreur).

q33, q34 et q36 dépendent surtout d'une idée. Aucune question ne dépend du jour de lecture, ni de l'exception de doctest entre `1` et `True`.

## Points à faire juger par l'expert

- q19 : l'exercice 06 fait aussi traduire une flèche de `Missing`. Le code et la question sont différents, le geste est proche.
- q22 et q36 : le bon geste se devine plus facilement que dans les autres questions.
- q31 : la réponse est dans un tableau de la leçon 2.6. L'énoncé ne montre pas la sortie de doctest, car elle contient `<BLANKLINE>`.
- Les énoncés des exercices 09 et 10 n'existaient pas encore. Seuls leur code et leurs tests ont été lus.

## Équilibre

Bonne réponse : a 4, b 5, c 5, d 4. Longueur (égalités comprises) : la plus longue 3 fois, la plus courte 4 fois, entre les deux 11 fois. Niveaux : 1 × 1, 2 × 12, 3 × 5.

## Contrôle

`outils/qcm.py … --valider` : 0 bloquant, 0 alerte.

## Corrections après la relecture expert (27 décembre 2026)

Rapport : `relecture-expert-qcm.md` (0 bloquant, 6 importants, 1 mineur). Tout est appliqué, avec les textes de l'expert, relus par la session principale. Les lignes du tableau ci-dessus décrivent la première version de ces questions.

| Question | Raison | Nouvelle question | Preuve |
| --- | --- | --- | --- |
| q22 | réponse devinable | seuil atteint, refus toujours sans test | rejouée : 82 %, `Missing` = 7, code de sortie 0 |
| q29 | copie de l'ex09 | combien de tests ont vraiment tourné | sortie relevée : 4 réussis, 1 sauté, 1 écarté, 1 `xfail` |
| q31 | mémoire d'une ligne de tableau | ce que montre `Expected` après une ligne vide | relevé : `Adama` seul |
| q33 | réponse donnée par l'énoncé | que faire du test d'un détail interne supprimé | sortie relevée : 1 échec, 3 réussis |
| q35 | réponse écrite dans l'ex10 | `TypeError` : ajouter le paramètre d'abord | rejouée |
| q36 | réponse devinable | quelle ligne garde les mêmes résultats | comparée au code de départ de 0 à 40 kg |
| q20 | « FC » non expliqué | « francs congolais (FC) » | — |

Bonnes réponses : a 4, b 5, c 5, d 4 ; la plus longue 3 fois, la plus courte 4 fois.
