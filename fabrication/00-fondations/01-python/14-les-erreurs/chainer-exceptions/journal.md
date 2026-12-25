# Journal de production — `0.1/chainer-exceptions`

## Plan

- **Décisions** :
  - Couvrir le mécanisme complet du chaînage d'exceptions en trois branches : enchaînement implicite (`__context__`), enchaînement explicite (`raise ... from err` via `__cause__`), et suppression de l'affichage (`raise ... from None` via `__suppress_context__`).
  - Fil rouge : Koffi à Lomé, qui écrit un outil de calcul de tarifs de livraison par quartier (dictionnaire de zones, chargement de configuration).
  - Analogie : le bon de réclamation chez un transporteur à Lomé (agrafer le constat d'origine = `from err`, rédiger un bon neuf sans montrer les notes internes = `from None`).
  - Schéma SVG montrant les 3 chemins à partir d'un bloc `except` et les messages exacts produits par Python.
- **Écarté** :
  - Les classes d'exceptions personnalisées (`exceptions-perso` est la leçon suivante). Les exemples utilisent donc des exceptions standard (`KeyError`, `ValueError`, `OSError`, `RuntimeError`).
  - `except*` / `ExceptionGroup` (hors programme 0.1).
- **Doutes** :
  - Aucun : tous les faits sont sourcés dans la documentation officielle Python (`tutorial/errors.html`, `reference/simple_stmts.html`, `fr/3/tutorial/errors.html`).

## Rédaction

- **Décisions** :
  - Trois exemples exécutables : inspection de `__context__`, `__cause__` et `__suppress_context__` sur les tarifs de livraison à Lomé ; transformation d'une `KeyError` en `ValueError` lors d'une conversion en FCFA (`XOF`) ; enchaînement implicite dans un bloc `finally`.
  - Deux encadrés `<Erreur>` : levée sans `from` dans `except` (`During handling...`), et abus de `from None` qui masque la cause d'une panne technique.
  - Schéma SVG `chainer-exceptions-schema.svg` (`400 × 360`, texte 16 px, 3 branches depuis `except`).
- **Écarté** :
  - Classes d'exceptions personnalisées (leçon suivante `exceptions-perso`).
- **Doutes** :
  - Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour relier proprement une nouvelle erreur à celle qui l'a provoquée, Python propose le chaînage d'exceptions » | f13 |
| « Cette situation arrive dans un bloc except, dans un bloc finally, ou dans un bloc with » | f2 |
| « Python ne jette pas la première erreur à la poubelle » | f1 |
| « Il attache automatiquement l'erreur précédente à la nouvelle exception, dans un attribut nommé __context__ » | f2 |
| « On appelle ce mécanisme l'enchaînement implicite, car tu n'as rien demandé de spécial » | f2 |
| « Si cette nouvelle exception remonte jusqu'au sommet sans être attrapée, Python affiche les deux tracebacks l'un après l'autre » | f1 |
| « Entre les deux, il écrit cette phrase exacte en anglais : « During handling of the above exception, another exception occurred: » » | f3 |
| « Quand tu transformes une erreur technique en une erreur plus claire, la seconde est la conséquence directe de la première » | f4, f5 |
| « Pour le dire à Python, tu ajoutes la clause from à ton instruction raise » | f4 |
| « Tu écris alors raise NouvelleErreur(...) from err » | f4 |
| « Python attend après from une autre instance d'exception, ou une classe d'exception » | f6 |
| « Si tu donnes une classe, Python crée l'instance sans argument avant de l'attacher » | f7 |
| « Dans les deux cas, il range cette cause dans l'attribut __cause__ de la nouvelle exception » | f7 |
| « Cet attribut reste d'ailleurs modifiable après coup » | f7 |
| « Si la nouvelle exception n'est pas attrapée, Python affiche encore les deux tracebacks » | f8 |
| « Il écrit cette fois : « The above exception was the direct cause of the following exception: » » | f9 |
| « Elle est la cause directe de l'erreur finale » | f4 |
| « Python permet alors de désactiver l'affichage de la chaîne avec l'écriture raise NouvelleErreur(...) from None » | f10, f11 |
| « Depuis Python 3.3, la valeur None est autorisée après from » | f12 |
| « Elle active un indicateur interne nommé __suppress_context__ sur la nouvelle exception » | f12 |
| « Lorsque __suppress_context__ est actif, Python n'affiche pas le traceback de l'erreur précédente » | f12 |
| « Seule la nouvelle exception apparaît à l'écran » | f11 |
| « En Python, avec from None, l'attribut __context__ garde toujours l'erreur d'origine en mémoire, mais __suppress_context__ cache simplement son affichage » | f12 |

## Relecture expert

- **Verdict initial** : 0 bloquant, 3 majeurs, 6 mineurs.
- **Corrections appliquées** :
  - Séparation de `f12` et `f12b` dans `sources.yaml` pour inclure la citation exacte sur Python 3.3 et `None` dans `raise X from Y`.
  - Remplacement de `supprimé` par `contexte masqué` dans `assets/chainer-exceptions-schema.svg`, raccourcissement du titre, suppression du `1.` orphelin, et alignement du texte alternatif dans `lecon.mdx`.
  - Suppression de la précision isolée sur la modification de `__cause__` après coup.
  - Ajout d'un exemple de code corrigé dans le deuxième encadré `<Erreur>`.
  - Remplacement des blocs `text` dans `<MiniExercice id="chainer-exceptions-1">` par `{/* ne pas exécuter : ... */}` pour ne pas dévoiler la sortie.
  - Précision de la condition « Quand une erreur est déjà en cours de traitement » dans « À retenir ».
  - Note : les trois nouveaux termes (`chaînage d'exceptions`, `__cause__`, `__context__`) sont signalés pour ajout ultérieur dans `docs/glossaire.md` (fichier non modifié dans cette tâche).
