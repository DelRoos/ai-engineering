# Journal de fabrication — `0.3/pytest-raises`

## Recherche — 27 décembre 2026

### Décisions
- Pages retenues : la référence de `pytest.raises` et le guide sur les assertions, en version 9.0.x (celle de la formation) ; la règle PT012 de Ruff pour « une seule instruction » ; `re` de Python 3.14 pour `re.escape`.
- Le fait « le raise doit être la dernière ligne du bloc » vient de la référence de pytest. La règle « un seul appel » vient de Ruff (outil d'Astral), car pytest ne l'écrit pas sous cette forme.

### Écarté
- OpenClassrooms, « Allez plus loin avec Pytest » (français) : lue, n'apporte rien de plus que la documentation officielle.
- Règle PT011 de Ruff (`match` conseillé pour les types courants) : lue, non citée. L'exemple 2 montre le problème par l'exécution.
- Tutoriel Python sur les erreurs et page des exceptions : lus, non cités. `except` et l'héritage sont déjà enseignés au 0.1.
- Articles de blog trouvés par la recherche (dev.to, labex.io, qaskills.sh) : non lus.

### Doutes
- La page de Ruff ne donne pas sa licence : notée « inconnue ». La leçon la paraphrase sans la recopier.

## Plan — 27 décembre 2026

### Décisions
- Partir de deux essais qui échouent (appel seul, `try`/`except`) avant de montrer `pytest.raises`.
- Exemple 2 : `int("499 FCFA")` lève lui aussi une `ValueError`. Ce cas justifie à la fois `match` et la règle d'une seule instruction.

### Écarté
- `check=`, `RaisesGroup`, `excinfo.type`, `excinfo.traceback` et l'ancienne forme `pytest.raises(E, func, …)` : trop pour une première leçon.
- `parametrize` pour regrouper 499 et 500 001 : leçon 8.

### Doutes
- Aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés faits le 27 décembre 2026 avec Python 3.14.8 et pytest 9.0.3 sur macOS, `COLUMNS=80`, `NO_COLOR=1`. Ils sont dans `audits/releves/`. Les lignes `platform` et `rootdir` y ont été remplacées par `linux` et `/home/awa/frais-pytest-raises`. Aucune n'est montrée dans la leçon.
- Les fichiers titrés de la leçon ont été extraits du MDX et relancés ensemble dans un dossier neuf : 5 tests verts.
- Les relevés 08 à 10 viennent de fichiers `test_broad.py` et `test_after.py`, que la leçon ne fait pas créer : elle ne montre que le bloc `with` et la ligne d'erreur.
- Le message avec parenthèses (`fees.py` modifié) est un cas à lire, pour que le `fees.py` d'Awa reste la version B.
- `contenu.py` et `sources.py` lancés. Lu dans `contenu.py` : la fonction qui compte les mots, seulement pour mesurer la longueur.

### Écarté
- Montrer le rapport entier de l'échec de `match` : il contient deux traces enchaînées. La fin suffit pour conclure.

### Doutes
- `re.escape` échappe aussi les espaces (`délai\ dépassé`). Sans effet sur la recherche ; non dit dans la leçon.
- La prononciation proposée pour `pytest.raises` est une approximation de l'auteur.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « pytest déclare un échec » (appel seul) | relevé 01 |
| « Le test est vert » (`try`/`except` avec 500) | relevé 02 |
| « Il y a trois cas » (attrapée, aucune erreur, autre erreur) | f1, f2 ; relevés 03, 04, 09 |
| « `DID NOT RAISE` signifie… » | relevé 04 |
| « `int("abc")` en lève une aussi » | déjà enseigné (0.1) ; relevé 06 pour `"499 FCFA"` |
| « Il reçoit une regex, que pytest cherche avec `re.search` » | f3, f4 |
| « le test est vert (`1 passed`) » (formulaire) | relevé 05 |
| « L'erreur venait de `int` » | relevé 06 |
| « le bloc contient seulement l'appel qui doit lever l'erreur » | f9, f10 |
| « Les lignes placées après… ne sont jamais exécutées » | f8 ; relevé 10 |
| « Ce nom… désigne un objet qui entoure l'erreur attrapée » | f7 |
| « accepte le type annoncé et ses sous-classes, comme `except` » | f11 |
| « `pytest.raises(LookupError)` accepte une `KeyError`… L'inverse est faux » | relevé 15 |
| « presque toutes les exceptions descendent d'`Exception` » | f12 ; relevé 08 |
| « Les parenthèses y forment un groupe » | déjà enseigné (0.1) ; relevé 11 |
| « `re.escape` place un antislash devant les caractères spéciaux » | f6, f5 ; relevé 12 |
| Réponses du mini-exercice 1 | relevé 13 |
| Réponse du mini-exercice 2 | relevé 14 |
| « pytest est déjà installé » | règle de la formation |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| `pytest.raises` | A | — | Outil de pytest, employé avec `with`, qui fait réussir un test seulement si le bloc lève l'exception annoncée ou une de ses sous-classes | « paï-test rèï-ziz » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

Version d'avant : `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`.

- **M1** : la section s'appelle « Un seul appel dans le bloc ». La règle de Ruff (une seule instruction simple, f9) garde son renvoi ; la règle plus stricte (un seul appel) est donnée comme un conseil de la leçon, sans renvoi. La première raison dit que `compute_fee(int("499 FCFA"))` est une instruction avec deux appels.
- **M2** : les deux messages du `.venv` non activé, « n'installe rien », relancer `source`. Placé après la première commande pytest. `Command 'python' not found` vient des règles communes (règle 7), non relevé ici (macOS).
- **M3** : sortie `DID NOT RAISE` datée et annoncée comme extrait ; la fin `1 failed, 1 passed` est dite (relevé 04).
- **m1, m6** : « avec ou sans `ValueError` », et `assert False` « dans le `try` ».
- **m2** : nom à changer dans `mkdir` et `cd`, fichiers créés dans le dossier, enregistrés, commandes dans le terminal où `.venv` est activé.
- **m3** : le client des 499 FCFA devient Clarisse.
- **m4** : commande `python -m pytest test_quiz.py` ajoutée ; le fichier est à supprimer ensuite, à cause de ses tests rouges.
- **m5** : une phrase sur les antislashs devant les espaces (relevé : `montant\ hors\ limites\ \(499\ FCFA\)`). Le doute de la rédaction est levé.
- **m7** : renvois posés sur chaque cas ; « le rapport montre cette autre erreur » est annoncé comme montré plus bas (relevé 09).
- **m8** : fonds clairs opaques et textes foncés.
- **m9** : définition du `<Vocabulaire>` alignée sur celle du glossaire proposé. L'entrée du glossaire commun reste à l'intégrateur.
- **m10** : licence MIT, lue dans le fichier LICENSE du dépôt `astral-sh/ruff`. La page de la règle, elle, ne l'affiche pas.
- Refusé : rien.
