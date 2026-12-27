# Exercice 0.3-ex09 — Trier et documenter

Rédigé le 27 décembre 2026, d'après `consignes-exercices.md`. Leçons entraînées : `marqueurs`, `doctest`,
`organiser-tests`. Aucun réseau, aucune dépendance nouvelle.

## Conception

Radio de quartier à Bobo-Dioulasso (règles inventées) ; prénoms : Issouf, Alizèta. Awa ne change ni le code des
fonctions, ni le contenu des quatre tests. Elle corrige un exemple (`'4:5'`), en écrit un, range
`test_duration.py` dans `tests/`, marque et déclare `slow`, marque le bug connu (`1:05:30` refusé).

- Le test lent parcourt les 86 400 secondes d'une journée. Une semaine prenait 2 à 3 s sous forte charge : abandonné.
- `testpaths = ["tests"]` cacherait les exemples de `duration.py` avec `--doctest-modules` : l'énoncé le
  déconseille. Le contrôle lance pytest sur `.`, donc ce réglage est quand même accepté.

## Le contrôle

Cinq pytest imbriqués, trois à la fois au plus, sur des copies dans un dossier temporaire :

1. `duration.py --doctest-modules` sur son code : les deux exemples réussissent ;
2. le même lancement, avec des fonctions qui répondent faux (docstrings gardées) : les deux échouent. Cela
   refuse un exemple qui ne montre pas de réponse ;
3. tout le projet, avec `--strict-markers` ;
4. `-m "not slow"` : le test lent est écarté, lui seul ;
5. le bug réparé (`versions/repaired.py`) : le test marqué doit donner `XPASS(strict)`. `strict=True` sur le
   marqueur et le réglage strict du fichier sont donc acceptés tous les deux.

Un seul message : la première étape à revoir. Le code et le contenu des tests donnés sont comparés par
`ast.dump`, sans docstrings, marqueurs, commentaires ni mise en forme : l'énoncé interdit de les changer.
La raison doit avoir au moins deux mots (« quelques mots » dans l'énoncé).

## Variantes jouées (`tests/` copié, dossier `starter/` fabriqué)

- Toutes rejouées sur la version finale du contrôle. Acceptées (7) : solution ; `strict = true` avec `testpaths`, `addopts` et marqueur sans description ;
  `xfail(True, reason=…)` avec `xfail_strict` ; autres exemples (`print`, `== …` donne `True`, erreur en plus) ;
  tests en deux fichiers dont une classe ; `pytest.ini` et `__init__.py` ; test en plus.
- Refusées à la bonne étape (39). Exemples : effacé, sans réponse, affectation, `>>`, `>>>` collé, guillemets
  doubles, `+SKIP`, sans appel ; code changé ou bug réparé ; TOML invalide (3 cas) ; erreur de syntaxe.
  Rangement : copie à la racine, non déplacé, test vidé, attendu changé, test effacé, `pytest.xfail()` dans le
  test. `slow` : pas de `pytest.toml`, mauvais dossier, sans `[pytest]`, `slwo`, absent, tout le fichier, mauvais
  test, toujours écarté, import oublié. Bug : test lent sauté, `skip`, rien, sans raison, raison `.`, mauvais
  `raises`, raison sans `reason=`, autre test en `xfail` ; pas strict, `run=False`.
- Configuration extérieure : aucune dans les dossiers parents du dépôt. Avec un `pytest.toml` strict qui déclare
  `slow` dans le dossier parent de l'essai, les variantes rejouées (11) donnent les mêmes résultats.

## Contrôles

- `check.py --cible solution` : 5 réussis, 7,3 s avec une charge de 30 ; 17 s avec une charge de 118.
- Starter : 5 échecs, un seul message, aucun test réussi.
- `ruff check` et `ruff format --check` : verts.
- **`check.py --production` : non lancé**, à la demande de l'intégrateur.
- Sorties de l'énoncé : Python 3.15.0, pytest 9.0.3, `COLUMNS=80` ; la raison y est remplacée par `…`.

## Limites

- Le sens de la raison n'est pas jugé (dit dans l'énoncé).
- Un exemple trop vague (`parse_duration("2:30") > 0`) est accepté s'il change quand la réponse est fausse.
- La réponse de l'exemple n'est vérifiée que contre le code, qui est juste et ne peut pas changer.
