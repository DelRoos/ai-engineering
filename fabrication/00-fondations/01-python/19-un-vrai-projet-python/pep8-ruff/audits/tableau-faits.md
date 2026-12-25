# Tableau des faits — pep8-ruff

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, le code est lu bien plus souvent qu'il n'est écrit. | `pep8` | f1 | One of Guido’s key insights is that code is read much more often than it is written. The guidelines provided here are intended to improve the readability of code and make it consistent across the wide spectrum of Python… | 100% |
| | |  | f9 | Like linters, type checkers are optional, separate tools. Python interpreters by default should not issue any messages due to type checking and should not alter their behavior based on annotations. | 14% |
| 2 | Python propose donc un guide de style officiel : **PEP 8**. | `pep8` | f1 | One of Guido’s key insights is that code is read much more often than it is written. The guidelines provided here are intended to improve the readability of code and make it consistent across the wide spectrum of Python… | 29% |
| | |  | f2 | Use 4 spaces per indentation level. | 14% |
| 3 | Ce guide fixe la présentation du code et les conventions de nommage. | `pep8` | f1 | One of Guido’s key insights is that code is read much more often than it is written. The guidelines provided here are intended to improve the readability of code and make it consistent across the wide spectrum of Python… | 17% |
| | |  | f2 | Use 4 spaces per indentation level. | 0% |
| 4 | ### Les règles essentielles de PEP 8 PEP 8 vise deux objectifs : la **lisibilité** (*readability*) et la cohérence entre fichiers. | `pep8` | f1 | One of Guido’s key insights is that code is read much more often than it is written. The guidelines provided here are intended to improve the readability of code and make it consistent across the wide spectrum of Python… | 45% |
| | |  | f3 | Surround top-level function and class definitions with two blank lines. | 18% |
| 5 | Voici les règles que tu appliqueras dans chaque script : - L'**indentation** (*indentation*) : utilise toujours 4 espaces par niveau, jamais de tabulations mélangées. | `pep8` | f2 | Use 4 spaces per indentation level. | 23% |
| | |  | f3 | Surround top-level function and class definitions with two blank lines. | 8% |
| 6 | - Longueur des lignes : PEP 8 recommande 79 caractères au plus pour le code, et 72 pour les commentaires. | `pep8` | f2 | Use 4 spaces per indentation level. | 71% |
| | |  | f1 | One of Guido’s key insights is that code is read much more often than it is written. The guidelines provided here are intended to improve the readability of code and make it consistent across the wide spectrum of Python… | 29% |
| 7 | En équipe, un maximum jusqu'à 99 caractères reste toléré pour le code. | `pep8` | f2 | Use 4 spaces per indentation level. | 71% |
| | |  | f1 | One of Guido’s key insights is that code is read much more often than it is written. The guidelines provided here are intended to improve the readability of code and make it consistent across the wide spectrum of Python… | 14% |
| 8 | - Lignes vides : place deux lignes vides avant et après chaque fonction ou classe de haut niveau. | `pep8` | f3 | Surround top-level function and class definitions with two blank lines. | 45% |
| | |  | f4 | Imports are always put at the top of the file, just after any module comments and docstrings, and before module globals and constants. | 27% |
| 9 | À l'intérieur d'une classe, sépare les méthodes par une seule ligne vide. | `pep8` | f3 | Surround top-level function and class definitions with two blank lines. | 62% |
| | |  | f5 | Avoid extraneous whitespace in the following situations: Immediately inside parentheses, brackets or braces: | 12% |
| 10 | - Espaces : évite les espaces superflus juste à l'intérieur des parenthèses, crochets ou accolades. | `pep8` | f5 | Avoid extraneous whitespace in the following situations: Immediately inside parentheses, brackets or braces: | 75% |
| | |  | f2 | Use 4 spaces per indentation level. | 12% |
| 11 | Évite-les aussi avant une virgule, avant la parenthèse d'un appel, et avant deux-points hors *slicing*. | `pep8` | f5 | Avoid extraneous whitespace in the following situations: Immediately inside parentheses, brackets or braces: | 82% |
| | |  | f3 | Surround top-level function and class definitions with two blank lines. | 9% |
| 12 | - Imports : place les imports en haut du fichier, en général sur des lignes séparées (ou ). | `pep8` | f4 | Imports are always put at the top of the file, just after any module comments and docstrings, and before module globals and constants. | 86% |
| | |  | f2 | Use 4 spaces per indentation level. | 14% |
| 13 | Classe-les en trois groupes séparés par une ligne vide : bibliothèque standard, tiers, puis modules locaux. | `pep8` | f4 | Imports are always put at the top of the file, just after any module comments and docstrings, and before module globals and constants. | 33% |
| | |  | f3 | Surround top-level function and class definitions with two blank lines. | 25% |
| 14 | - Comparaisons à : écris toujours ou , jamais ni . | `pep8` | f8 | Comparisons to singletons like None should always be done with is or is not, never the equality operators. | 25% |
| | |  | f1 | One of Guido’s key insights is that code is read much more often than it is written. The guidelines provided here are intended to improve the readability of code and make it consistent across the wide spectrum of Python… | 0% |
| 15 | À l'inverse, l'opérateur peut être redéfini par certaines bibliothèques, ce qui fausse parfois la comparaison. | `ruff-e711` | f19 | This rule's fix is marked as unsafe, as it may alter runtime behavior when used with libraries that override the ==/__eq__ or !=/__ne__ operators. | 10% |
| 16 | Pour le nommage, PEP 8 distingue quatre cas selon le rôle du nom : \| Élément \| Convention \| Exemple \| \| --- \| --- \| --- \| \| Variable, fonction, méthode \| **snake_case** (minuscules et tirets bas) \| , \| \| Cl… | `pep8` | f6 | Class names should normally use the CapWords convention. | 18% |
| | |  | f25 | Constants are usually defined on a module level and written in all capital letters with underscores separating words. | 12% |
| 17 | Un **linter** (outil qui vérifie le style et repère des erreurs dans le code sans le lancer) fait l'inverse. | `pep8` | f1 | One of Guido’s key insights is that code is read much more often than it is written. The guidelines provided here are intended to improve the readability of code and make it consistent across the wide spectrum of Python… | 10% |
| | |  | f2 | Use 4 spaces per indentation level. | 0% |
| 18 | L'outil utilisé ici s'appelle **ruff** (un linter Python très rapide écrit en Rust, installable avec ). | `ruff-overview` | f10 | An extremely fast Python linter and code formatter, written in Rust. | 67% |
| | |  | f26 | Installable via pip | 17% |
| 19 | ### Vérifier et corriger avec Dans ton terminal (environnement virtuel actif), la commande principale est . | `ruff-linter` | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 25% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 0% |
| 20 | Sans argument, elle analyse récursivement tous les fichiers Python du dossier courant. | `ruff-linter` | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 62% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 0% |
| 21 | Tu peux aussi viser un fichier précis avec . | `ruff-linter` | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 0% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 0% |
| 22 | Si un fichier existe à la racine, Ruff lit ses règles automatiquement. | `ruff-config` | f22 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 29% |
| | |  | f23 | # Same as Black. line-length = 88 indent-width = 4 # Assume Python 3.11 target-version = "py311" | 14% |
| 23 | Chaque anomalie détectée porte un code composé de lettres et d'un numéro. | `ruff-linter` | f14 | 2 if Ruff terminates abnormally due to invalid configuration, invalid CLI options, or an internal error. | 11% |
| | |  | f15 | Ruff's linter uses Flake8-style rule codes: an alphabetic prefix followed by digits (e.g., F401). The prefix indicates the source of the rule (e.g., F for Pyflakes, E for pycodestyle, ANN for flake8-annotations). | 11% |
| 24 | Les lettres indiquent l'outil historique dont vient la règle. | `ruff-linter` | f15 | Ruff's linter uses Flake8-style rule codes: an alphabetic prefix followed by digits (e.g., F401). The prefix indicates the source of the rule (e.g., F for Pyflakes, E for pycodestyle, ANN for flake8-annotations). | 29% |
| | |  | f24 | Ruff supports multiple forms of suppression comments, including inline and file-level noqa and ruff: ignore comments, and range suppressions. | 14% |
| 25 | Voici les quatre préfixes les plus courants : - (Pyflakes) : repère des oublis ou des erreurs probables sans exécuter le code. | `ruff-linter` | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 9% |
| | |  | f14 | 2 if Ruff terminates abnormally due to invalid configuration, invalid CLI options, or an internal error. | 9% |
| 26 | Par exemple, signale un import inutilisé. | `ruff-f401` | f16 | Checks for unused imports. | 50% |
| 27 | De même, signale une variable locale affectée mais jamais lue. | `ruff-f841` | f17 | Checks for the presence of unused variables in function scopes. | 50% |
| 28 | - (pycodestyle, erreurs de style) : vérifie la mise en page PEP 8. | `ruff-linter` | f15 | Ruff's linter uses Flake8-style rule codes: an alphabetic prefix followed by digits (e.g., F401). The prefix indicates the source of the rule (e.g., F for Pyflakes, E for pycodestyle, ANN for flake8-annotations). | 29% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 14% |
| 29 | Par exemple, signale une ligne trop longue. | `ruff-e501` | f18 | By default, this rule enforces a limit of 88 characters for compatibility with Black and the Ruff formatter, though that limit is configurable via the line-length setting. | 0% |
| 30 | Ruff fixe cette limite à 88 caractères par défaut, par compatibilité avec des outils de mise en forme comme Black. | `ruff-e501` | f18 | By default, this rule enforces a limit of 88 characters for compatibility with Black and the Ruff formatter, though that limit is configurable via the line-length setting. | 45% |
| 31 | La règle signale une comparaison ou . | `ruff-e711` | f19 | This rule's fix is marked as unsafe, as it may alter runtime behavior when used with libraries that override the ==/__eq__ or !=/__ne__ operators. | 67% |
| 32 | - (pycodestyle, avertissements) : signale des défauts discrets comme , les espaces invisibles en fin de ligne. | `ruff-w291` | f20 | Checks for superfluous trailing whitespace. | 30% |
| 33 | - (isort) : vérifie l'ordre et le regroupement des imports ( ). | `ruff-i001` | f21 | De-duplicates, groups, and sorts imports based on the provided isort settings. | 40% |
| 34 | Il vaut si aucune erreur n'est trouvée, ou si toutes ont été corrigées. | `ruff-linter` | f14 | 2 if Ruff terminates abnormally due to invalid configuration, invalid CLI options, or an internal error. | 88% |
| | |  | f13 | Specifically, an unsafe fix could lead to a change in runtime behavior, the removal of comments, or both, while safe fixes are intended to preserve runtime behavior and will only remove comments when deleting entire sta… | 12% |
| 35 | Il vaut s'il reste des anomalies. | `ruff-linter` | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 0% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 0% |
| 36 | Il vaut si Ruff s'arrête anormalement (configuration invalide, option invalide ou erreur interne). | `ruff-linter` | f14 | 2 if Ruff terminates abnormally due to invalid configuration, invalid CLI options, or an internal error. | 56% |
| | |  | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 11% |
| 37 | Pour laisser Ruff réparer seul les erreurs simples, ajoute l'option ( ). | `ruff-linter` | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 25% |
| | |  | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 12% |
| 38 | Par défaut, Ruff applique uniquement les corrections sûres. | `ruff-linter` | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 33% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 17% |
| 39 | Elles ne changent pas le comportement du programme à l'exécution, comme supprimer un import inutilisé. | `ruff-linter` | f13 | Specifically, an unsafe fix could lead to a change in runtime behavior, the removal of comments, or both, while safe fixes are intended to preserve runtime behavior and will only remove comments when deleting entire sta… | 38% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 25% |
| 40 | Les corrections risquées peuvent modifier le comportement ou effacer un commentaire. | `ruff-linter` | f13 | Specifically, an unsafe fix could lead to a change in runtime behavior, the removal of comments, or both, while safe fixes are intended to preserve runtime behavior and will only remove comments when deleting entire sta… | 29% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 14% |
| 41 | Elles restent signalées, et ne s'appliquent qu'avec . | `ruff-linter` | f13 | Specifically, an unsafe fix could lead to a change in runtime behavior, the removal of comments, or both, while safe fixes are intended to preserve runtime behavior and will only remove comments when deleting entire sta… | 25% |
| | |  | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 0% |
| 42 | Lançons le linter avec , , et (relevé le 18 décembre 2026, Ruff 0.17.6) : Remarque deux détails importants dans cet extrait. | `ruff-linter` | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 17% |
| | |  | f15 | Ruff's linter uses Flake8-style rule codes: an alphabetic prefix followed by digits (e.g., F401). The prefix indicates the source of the rule (e.g., F for Pyflakes, E for pycodestyle, ANN for flake8-annotations). | 17% |
| 43 | Lançons pour les réparer aussitôt (relevé le 18 décembre 2026) : Ruff a supprimé les imports inutilisés sans toucher au reste. | `ruff-linter` | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 8% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 8% |
| 44 | Ruff le lit automatiquement pour appliquer les mêmes règles à toute l'équipe. | `ruff-config` | f22 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 25% |
| | |  | f23 | # Same as Black. line-length = 88 indent-width = 4 # Assume Python 3.11 target-version = "py311" | 12% |
| 45 | Tu y places deux sections principales : et . | `ruff-config` | f22 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 0% |
| | |  | f23 | # Same as Black. line-length = 88 indent-width = 4 # Assume Python 3.11 target-version = "py311" | 0% |
| 46 | La première fixe les réglages généraux ( , ). | `ruff-config` | f23 | # Same as Black. line-length = 88 indent-width = 4 # Assume Python 3.11 target-version = "py311" | 25% |
| | |  | f22 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 0% |
| 47 | La seconde choisit les règles actives ( , ). | `ruff-config` | f22 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 50% |
| | |  | f23 | # Same as Black. line-length = 88 indent-width = 4 # Assume Python 3.11 target-version = "py311" | 0% |
| 48 | Sans configuration, Ruff cible Python 3.11 et limite les lignes à 88 caractères. | `ruff-config` | f23 | # Same as Black. line-length = 88 indent-width = 4 # Assume Python 3.11 target-version = "py311" | 43% |
| | |  | f27 | When passed a path on the command-line, Ruff will automatically discover all Python files in that path, taking into account the exclude and extend-exclude settings in each directory's configuration file. | 43% |
| 49 | Il fixe aussi l'indentation à 4 espaces et exclut des dossiers courants comme . | `ruff-config` | f23 | # Same as Black. line-length = 88 indent-width = 4 # Assume Python 3.11 target-version = "py311" | 62% |
| | |  | f27 | When passed a path on the command-line, Ruff will automatically discover all Python files in that path, taking into account the exclude and extend-exclude settings in each directory's configuration file. | 38% |
| 50 | Ajoute alors le commentaire **noqa** (pour *no quality assurance*, ignore la règle sur cette ligne) suivi du code ( ). | `ruff-linter` | f24 | Ruff supports multiple forms of suppression comments, including inline and file-level noqa and ruff: ignore comments, and range suppressions. | 55% |
| | |  | f14 | 2 if Ruff terminates abnormally due to invalid configuration, invalid CLI options, or an internal error. | 9% |
| 51 | **Cause** : Certaines règles n'ont pas de correction automatique ( ), ou ont une correction jugée risquée ( ). | `ruff-linter` | f13 | Specifically, an unsafe fix could lead to a change in runtime behavior, the removal of comments, or both, while safe fixes are intended to preserve runtime behavior and will only remove comments when deleting entire sta… | 25% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 12% |
| 52 | **Cause** : Certaines règles n'ont pas de correction automatique ( ), ou ont une correction jugée risquée ( ). | `ruff-f841` | f17 | Checks for the presence of unused variables in function scopes. | 0% |
| 53 | **Cause** : Certaines règles n'ont pas de correction automatique ( ), ou ont une correction jugée risquée ( ). | `ruff-e501` | f18 | By default, this rule enforces a limit of 88 characters for compatibility with Black and the Ruff formatter, though that limit is configurable via the line-length setting. | 0% |
| 54 | L'option ne les applique pas par défaut. | `ruff-linter` | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 33% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 0% |
| 55 | Découpe la ligne longue entre parenthèses, ou supprime la variable inutilisée (ou préfixe-la par ). | `ruff-f841` | f17 | Checks for the presence of unused variables in function scopes. | 22% |
| 56 | La section fixe la version cible de Python et la longueur maximale des lignes. | `ruff-config` | f23 | # Same as Black. line-length = 88 indent-width = 4 # Assume Python 3.11 target-version = "py311" | 50% |
| | |  | f27 | When passed a path on the command-line, Ruff will automatically discover all Python files in that path, taking into account the exclude and extend-exclude settings in each directory's configuration file. | 12% |
| 57 | La section active les quatre préfixes demandés dans et exclut dans . | `ruff-linter` | f11 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 0% |
| | |  | f12 | By default, Ruff will fix all violations for which safe fixes are available; to determine whether a rule supports fixing, see Rules. | 0% |
| 58 | La section active les quatre préfixes demandés dans et exclut dans . | `ruff-config` | f23 | # Same as Black. line-length = 88 indent-width = 4 # Assume Python 3.11 target-version = "py311" | 17% |
| | |  | f27 | When passed a path on the command-line, Ruff will automatically discover all Python files in that path, taking into account the exclude and extend-exclude settings in each directory's configuration file. | 17% |

## Termes en gras absents du glossaire

- Constante
- analyse statique
- noqa

## Sorties de commande sans date de relevé

- aucune
