# Relecture expert : 0.3 / chapitre 1 / `conftest` (27 décembre 2026)

**Verdict : 0 bloquant, 5 majeurs, 8 mineurs.** Le code, les sorties et les solutions sont justes. Les défauts portent sur les gestes d'ouverture du dossier, une phrase fausse, un diagnostic incomplet, le schéma et une annonce de relevé.

Fichier relu : `fabrication/00-fondations/03-qualite/01-tester-avec-pytest/conftest/lecon.mdx` (« L » = ligne).

## Rejeu
Fichiers extraits de la leçon, dossier neuf, Python 3.14.8, pytest 9.0.3, macOS, `COLUMNS=80`. Tout concorde, hors durées et chemins.

| Geste | Résultat obtenu |
| --- | --- |
| Exemple 1 | `4 passed`, même ordre et mêmes pourcentages |
| Depuis `tests/`, puis `pytest` seul à la racine | `No module named 'history'` dans les deux cas |
| Préparations par scope (`--setup-show`) | 4, 2 et 1 |
| Exemple 2 (`-v`) | `5 passed`, identique |
| Exemple 3 | `session` : 3 failed, 2 passed ; `test_total.py` seul : 2 passed ; `module` : seul `test_cancel_unknown_client` échoue ; remise en état : 5 passed |
| `confest.py` | `E` et `fixture 'transfers' not found` ; `--fixtures` finit bien par `fixtures defined from conftest` |
| Deux `test_total.py` | `import file mismatch`, fichiers dans l'ordre montré |
| Mini-exercice 1 | question 2 : `not found` ; question 3 : 347 contre 5 550. La question 1 découle de l'exemple 1 |
| Mini-exercice 2 | `7 passed` ; avec le nom `test_total.py`, `import file mismatch` comme annoncé |

Contrôles automatiques :
- `contenu.py --lecon 0.3 conftest --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 4 alertes « fait-sans-renvoi ». Les deux que j'ai lues visent des relevés et sont sans objet ; je n'ai pas affiché les deux autres.

## Bloquants
Aucun.

## Majeurs

- **[majeur] L11-20 : ouverture du dossier incomplète.**
  - Preuve : `code .` manque. Rien ne dit d'enregistrer les fichiers, ni de lancer les commandes dans le terminal où `.venv` est activé. L20 dit « choisis un autre nom » sans préciser `mkdir` **et** `cd`. Ce sont deux écarts aux « Ajouts en cours de chapitre » ; la leçon précédente, corrigée ce matin, les respecte. Ici le risque est plus fort, car il y a des sous-dossiers.
  - Correction : ajouter `code .` après `mkdir tests`, puis reprendre le paragraphe de `fixtures-parametrize`. Préciser que `tests/conftest.py` se crée **dans** `tests`. En L155, écrire « reviens à la racine de ton projet, par exemple `cd ~/frais-conftest` ».

- **[majeur] L270 : « Pytest n'ouvre tout seul que `conftest.py` » est faux.**
  - Preuve : pytest ouvre aussi seul les `test_*.py`. Toute la leçon en dépend, et `--collect-only` le montre. Le fait f2, cité au journal, dit que les fixtures de `conftest.py` sont découvertes, pas que ce fichier est le seul ouvert.
  - Correction : « À part les fichiers de tests, pytest n'ouvre tout seul que les fichiers nommés exactement `conftest.py`. »

- **[majeur] L270-272 : la deuxième cause (`conftest.py` dans un sous-dossier) n'a pas de correction, et la vérification proposée trompe.**
  - Preuve : j'ai laissé `conftest.py` seulement dans les sous-dossiers. Les 4 tests de `tests/` affichent `not found`, mais `python -m pytest --fixtures` liste quand même `transfers -- tests/limits/conftest.py:7`. Awa conclurait que tout va bien. (Défauts 5 et 22 de `redaction.md`.)
  - Correction : ajouter « Si le fichier est dans un sous-dossier, déplace la fixture dans le `conftest.py` d'un dossier qui contient le test. » Puis : « Lis le chemin affiché : le `conftest.py` doit être dans le dossier du test ou au-dessus. » Dire aussi que `transfers` apparaît deux fois après l'exemple 2, une par `conftest.py`.

- **[majeur] Schéma `assets/conftest-schema.svg` : désaccord avec le texte et contraste faible.**
  - Ordre : la flèche pleine, légendée « d'abord », va du fichier de tests au `conftest.py`. Or L66 dit que pytest regarde d'abord dans le fichier du test. Numéroter comme le texte : 1 dans la case du fichier de tests, 2 sur la flèche pleine, 3 sur la flèche en pointillés. Adapter la légende, l'`alt` (L72) et `<desc>`.
  - Contraste calculé sur fond blanc : gris `#64748b` à 4,38 sur `tests/`, 3,63 sur la case bleue, 3,30 sur la case orange ; titre orange à 3,49, titre bleu à 3,94. Le seuil usuel est 4,5.
  - Écart aux ajouts : les cases sont transparentes (`fill-opacity` de 0,06 à 0,14, ou `fill="none"`). Il faut des textes foncés sur des cases claires opaques.
  - Le reste est juste : emboîtement, contenu des cases, sens de la remontée, taille des textes.

- **[majeur] L278 : sortie adaptée sans le dire.**
  - Preuve : l'extrait montre `/home/awa/frais-conftest/…`, alors que le journal dit que les chemins ont été remplacés. La règle commune impose la mention.
  - Correction : « Extrait relevé le 27 décembre 2026 (dossier adapté à Ubuntu) », puis « chez toi, les chemins seront différents ».

## Mineurs

- **[mineur] L62 et L70 : même renvoi deux fois dans un paragraphe** (`[^pytest-fixtures-ref]`), contre la règle « Sources » de `redaction.md`. Garder celui de la fin.
- **[mineur] L280-286 : extrait coupé sans `…`.** La vraie sortie continue par `HINT: remove __pycache__ / .pyc files and/or use a unique basename for your test file modules`. Awa la verra et pourra croire qu'il faut supprimer `__pycache__`. Montrer la ligne et dire que c'est la seconde moitié du conseil (nom unique) qui règle ce cas.
- **[mineur] L262 : le `E` annoncé n'est pas montré.** Ajouter la ligne relevée `tests/test_cancel.py EE   [ 60%]`. Préciser que ce `E` signale une erreur pendant la préparation, avant le test (nouvel ajout aux règles communes).
- **[mineur] L68 : la recherche semble s'arrêter au dossier parent.** Ajouter « et ainsi de suite, de dossier en dossier », comme en L358.
- **[mineur] L242 : les `2 passed` de l'exemple 3 ne sont pas expliqués.** Une phrase suffit : `test_cancel_client` passe en premier sur la liste complète, et `test_limits.py` utilise sa propre fixture.
- **[mineur] L219-224 : `"module"` n'est pas relié au mot « fichier » avant le tableau.** Préciser « un module, c'est ici un fichier Python ».
- **[mineur] « Pytest » et « pytest » en début de phrase.** La leçon précédente garde toujours la minuscule ; choisir une forme pour le chapitre.
- **[mineur] Glossaire : `conftest.py` et « scope d'une fixture » (en gras) sont absents de `docs/glossaire.md`.** Les deux entrées proposées au journal sont justes, en catégorie A, et bien distinguées de « portée » (B, 0.1). Les ajouter au plus tard à l'assemblage.

## Vérifié, rien à corriger

- **Sources** : les faits cités sont fidèles aux pages 9.0.x lues (dossier entier, sans import, remontée sans descente, premier trouvé, scopes, `sys.path`, noms uniques). La condition « sans `__init__.py` » est bien gardée en L288.
- **`conftest.py` multiples (L288)** : la source dit qu'ils sont importés sous le nom `conftest` ; la leçon s'appuie sur l'observation de l'exemple 2, ce qui est correct.
- **Conformité** : code du fil rouge identique aux règles communes, périmètre respecté, commande unique `python -m pytest`, aucun chemin réel, notes vers `/en/9.0.x/`.
- **Longueur** : environ 1 745 mots, donc de la place pour les ajouts.
- **Sécurité, éthique, licences** : aucune commande dangereuse, aucun secret, pas de recopie repérée ; pytest est sous licence MIT.
- **Pédagogie** : le mécanisme est expliqué, et l'exemple 3 montre bien la dépendance entre tests. Les mini-exercices n'ont qu'une réponse défendable, et le second fait écrire du code.

## Non vérifié

- Rien n'a été lancé sous Ubuntu (WSL) : ni `code .`, ni `source`, ni les messages du shell.
- Rendu du schéma dans la plateforme : j'ai seulement converti le SVG en image et calculé les contrastes.
- Prononciations proposées pour le glossaire.
- Aucune recherche web : les faits viennent des pages 9.0.x lues le 27 décembre 2026.

## À savoir

- `regles-communes.md` et `fixtures-parametrize/lecon.mdx` ont changé pendant ma relecture (11 h 40 et 11 h 41). Mes commandes n'écrivaient que dans mon dossier temporaire. J'ai relu les nouveaux ajouts et les passages utiles de la leçon précédente.
- Un `package-lock.json` non suivi se trouve à la racine du dépôt. Je ne sais pas d'où il vient ; à regarder avant le commit.
- Rejeu conservé dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch1/expert-conftest/`.
