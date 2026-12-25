# Journal de production — `0.1/lire-erreur`

## Plan

- **Décisions** :
  - Approfondir la lecture d'un traceback multi-appels (suite de l'initiation vue dans `0.0/lire-erreur` et `0.1/erreurs-debutant`), sans anticiper `try`/`except`, `raise`, `raise from` ni `assert` qui viennent dans les leçons suivantes du chapitre 14.
  - Structurer la leçon autour de : distinction `SyntaxError` vs exception à l'exécution, lecture du traceback de bas en haut (dernière ligne, dernière frame, remontée de la pile d'appels), repères fins `~` et `^` (Python 3.11+), et lecture des exceptions enchaînées et des notes d'exception.
  - Fil rouge : Mariam qui gère les comptes d'une coopérative de karité à Bobo-Dioulasso (Burkina Faso), complété par des exemples à Dakar et Abidjan.
  - Analogie de la chaîne de postes dans un atelier d'emballage, avec limite explicite pour `SyntaxError`.
  - Nouveaux termes proposés pour le glossaire : `pile d'appels` (B, *call stack*) et `frame` (A, cadre d'appel).
- **Écarté** :
  - L'utilisation programmatique du module `traceback` (`print_exc`, `TracebackException`), hors de portée à ce stade et non demandée par l'objectif `O5`.
  - La syntaxe `try/except`, `raise` et `raise ... from ...`, enseignées dans les leçons suivantes du chapitre 14.
- **Doutes** :
  - Aucun : tous les faits sont vérifiés dans la documentation officielle Python 3 (`tutorial/errors.html`, `library/exceptions.html`, `library/traceback.html`, `whatsnew/3.11.html`).

## Rédaction

- **Décisions** :
  - Trois exemples exécutables autonomes qui lèvent chacun une exception réelle (`ZeroDivisionError`, `KeyError`, `ValueError`), avec leur dernière ligne vérifiée par `--executer`.
  - Un mini-exercice d'analyse d'un traceback complet (`lire-erreur-1`) et un mini-exercice pratique de débogage et correction (`lire-erreur-2`).
  - Schéma SVG `360 x 360` montrant l'ordre de lecture de bas en haut (`1. Quoi`, `2. Où`, `3. Qui`), texte >= 14 px, couleurs contrastées sur fond clair et sombre.
  - Corrections appliquées suite à la relecture expert : ajout de `f14` (`IndentationError`) dans `sources.yaml` ; affichage des tracebacks complets relevés sous Python 3.13.4 le 17 décembre 2026 dans les 3 exemples et `MiniExercice 1` ; correction de `~~~~~~~~~~~^~~~~~~~~~~` dans l'Exemple 1 et de `line 17, in <module>` dans l'Erreur 1 ; nuance sur `KeyError` vs `TypeError`, notes au-dessus/en-dessous, exemple visuel de note, `SyntaxError` sur liste multi-ligne sans virgule, tutoiement dans `MiniExercice 2`, et ajustement des marges/contrastes du SVG.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python distingue deux sortes d'erreurs très différentes : les erreurs de syntaxe et les exceptions » | f1 |
| « Une erreur de syntaxe (`SyntaxError`, ou sa variante `IndentationError`) arrive avant même que le programme démarre » | f1, f4 |
| « Dans ce cas, Python affiche le nom du fichier, le numéro de ligne, la ligne fautive et des flèches `^` sous l'endroit détecté » | f2, f3 |
| « À l'inverse, un code bien écrit sur le plan grammatical peut quand même échouer pendant qu'il tourne » | f4 |
| « Ces erreurs détectées pendant l'exécution s'appellent des **exceptions** (*exceptions*) » | f4 |
| « Quand une exception n'est pas gérée, Python arrête le programme et affiche un **traceback** (trace d'appels) » | f6 |
| « Un traceback montre le contexte complet du plantage » | f6 |
| « C'est elle qui indique *ce qui* s'est passé » | f5 |
| « Elle commence par le nom du type d'exception (`ZeroDivisionError`, `KeyError`, `ValueError`, `TypeError`), suivi de deux-points et d'un détail précis » | f5 |
| « L'en-tête tout en haut dit `Traceback (most recent call last):` » | f7 |
| « Une frame donne quatre informations : le chemin du fichier, le numéro de ligne, le nom de la fonction (ou `<module>` au niveau principal) et la ligne de code exécutée » | f8 |
| « Depuis Python 3.11, l'interpréteur ajoute sous la ligne fautive des signes `~` et `^` » | f9 |
| « Ils soulignent exactement la sous-expression qui a provoqué l'exception » | f9 |
| « Python affiche `During handling of the above exception, another exception occurred:` lorsqu'une seconde erreur éclate pendant le traitement d'une première » | f10 |
| « Il affiche `The above exception was the direct cause of the following exception:` quand une erreur en a directement déclenché une autre » | f11 |
| « Dans les deux cas, l'erreur d'origine est en haut, et la dernière ligne tout en bas reste la dernière exception levée » | f12 |
| « Enfin, depuis Python 3.11, un programme ou une bibliothèque peut ajouter des notes textuelles à une exception » | f13 |
| « Ces notes s'affichent juste sous la dernière ligne du message pour apporter du contexte, comme le numéro de lot ou le nom du client traité » | f13 |
| « l'analyseur signale l'endroit où il comprend que la syntaxe ne colle plus » | f2 |
