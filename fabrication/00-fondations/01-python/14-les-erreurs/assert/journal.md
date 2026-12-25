# Journal de production — `0.1/assert`

## Plan

- **Décisions** :
  - Traiter `assert` comme outil de détection de bugs internes (invariants), en insistant sur la séparation nette avec `if ...: raise ValueError(...)` pour les données externes.
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga à Dakar (calcul de prix net et prix unitaire des sachets de beignets en FCFA).
  - Analogie : les traits de contrôle à la craie sur le plan de travail du menuisier (effacés avant livraison) face à la serrure (qui reste en place chez le client).
  - Montrer explicitement le fonctionnement de `__debug__`, l'effet de `python -O` / `-OO` / `PYTHONOPTIMIZE`, et le piège syntaxique classique `assert (cond, msg)` qui crée un tuple toujours vrai.
- **Écarté** :
  - L'écriture de suites de tests avec `pytest` (enseignée plus tard dans la formation).
  - Les groupes d'exceptions ou la création de classes d'exceptions personnalisées (déjà vus dans `exceptions-perso`, hors sujet ici).
- **Doutes** :
  - Aucun : tous les faits techniques proviennent directement de la documentation officielle Python (`reference/simple_stmts.html`, `library/exceptions.html`, `using/cmdline.html`, `library/constants.html`).

## Rédaction

- **Décisions** :
  - Trois exemples exécutables autonomes : forme simple et étendue d'`assert` avec `AssertionError`, distinction `if ...: raise ValueError` (entrée externe) vs `assert` (invariant interne), et piège du tuple `assert (cond, msg)`.
  - Deux encadrés `<Erreur>` : parenthèses autour d'`assert` et validation d'entrée externe supprimée par `-O`.
  - Schéma SVG `assert-schema.svg` (`360 × 360`, police >= 14 px, couleurs moyennes contrastées sur fond clair et sombre).
- **Écarté** :
  - Aucun bloc non exécutable nécessaire : les commandes shell (`python -O script.py`) sont intégrées en code en ligne dans le texte.
- **Doutes** :
  - Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour repérer ce type de bug interne dès qu'il apparaît, Python propose l'instruction `assert` » | f1 |
| « L'instruction `assert` s'écrit avec une condition, ou toute expression » | f2 |
| « Tu peux ajouter une virgule et un message d'erreur après cette expression » | f3 |
| « Il lève alors l'exception `AssertionError`, qui signale l'échec d'une assertion » | f8 |
| « Dans sa forme simple, `assert condition` vérifie uniquement la vérité de `condition` » | f2 |
| « Dans sa forme étendue, `assert condition, message` transmet `message` » | f3 |
| « Python affiche déjà le code de l'expression qui a échoué dans la trace d'appels » | f6 |
| « En Python, toutes les exceptions intégrées non fatales héritent de `Exception` » | f9 |
| « L'instruction `assert condition, message` équivaut à tester d'abord la constante intégrée `__debug__` » | f2, f3 |
| « Si `__debug__` vaut `True`, Python teste `if not condition:` et lève `AssertionError(message)` » | f3 |
| « La valeur de `__debug__` est fixée une seule fois au démarrage de l'interpréteur » | f7 |
| « En fonctionnement normal, elle vaut `True` » | f4 |
| « Tenter de réaffecter `__debug__` déclenche une `SyntaxError` » | f12 |
| « Si tu lances ton script avec l'option `-O` (`python -O script.py`), `__debug__` passe à `False` » | f4 |
| « Python n'émet alors aucun code pour les instructions `assert` » | f5 |
| « Il en va de même pour tout bloc placé sous `if __debug__:` » | f10 |
| « Tu peux aussi activer ce mode optimisé avec la variable d'environnement `PYTHONOPTIMIZE` » | f13 |
| « Par exemple, `PYTHONOPTIMIZE=1` équivaut à `-O`, et `PYTHONOPTIMIZE=2` équivaut à `-OO` » | f13 |
| « L'option `-OO` applique `-O` et supprime en plus les docstrings » | f11 |
| « Avec `-O`, l'appel à `pop()` ne serait même plus exécuté » | f5 |
| « Si tu les vérifies avec `assert`, un lancement avec `python -O` supprime toute protection » | f10 |
| « L'analogie s'arrête sur un point : l'option `-O` efface toutes les assertions d'un coup » | f5 |
| « Or l'option `-O` supprime toutes les assertions à la compilation » | f5, f10 |

## Relecture expert

- **Verdict initial** : 1 bloquant, 6 majeurs, 6 mineurs.
- **Corrections appliquées** :
  - Suppression du conseil erroné « coupe la ligne après la virgule » (qui provoquerait une `SyntaxError`) ; remplacement par l'usage de parenthèses autour du message seul (`assert cond, ("...")`) ou de l'antislash `\`.
  - Ajout de la mention explicite du `SyntaxWarning` affiché sur `stderr` dans l'Exemple 3 et l'Erreur 1.
  - Ajout du fait `f13` dans `sources.yaml` pour `PYTHONOPTIMIZE` (`PYTHONOPTIMIZE=1` et `PYTHONOPTIMIZE=2`) et complétion des citations de `f2` et `f3` dans `sources.yaml`.
  - Retrait du renvoi `[^python-ref-assert]` sur le conseil de conception (ne pas attraper `AssertionError`), et reformulation de l'héritage de `Exception` pour coller exactement à `f9`.
  - Clarification du mini-exercice `assert-2` (`box_price` déjà validé en amont, `count` saisi par l'utilisateur) et reformulation de `if not condition:` pour lever toute ambiguïté.
  - Enrichissement pédagogique (précision sur `pytest`, glose de « compilation », exemple concret d'effet de bord `assert items.pop() > 0`, mention de `python -O caisse_sandaga.py`, note sur le traceback abrégé), raccourcissement de la phrase > 20 mots dans `assert-1`, enrichissement du texte alternatif du schéma SVG et synchronisation de la table des affirmations dans `journal.md`.
