# Tableau des faits — ruff-format

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il applique un style unique à tout le projet. | `ruff-formatter` | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 0% |
| | |  | f2 | ruff format is the primary entrypoint to the formatter. It accepts a list of files or directories, and formats all discovered Python files: | 0% |
| 2 | Il repère les règles enfreintes et corrige certaines erreurs réparables avec . | `ruff-linter` | f24 | ruff check is the primary entrypoint to the Ruff linter. It accepts a list of files or directories, and lints all discovered Python files, optionally fixing any fixable errors. | 29% |
| 3 | Cela inclut les espaces, l'indentation, les guillemets et les retours à la ligne. | `ruff-formatter` | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 0% |
| | |  | f2 | ruff format is the primary entrypoint to the formatter. It accepts a list of files or directories, and formats all discovered Python files: | 0% |
| 4 | Il reste aussi très rapide. | `ruff-formatter` | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 50% |
| | |  | f2 | ruff format is the primary entrypoint to the formatter. It accepts a list of files or directories, and formats all discovered Python files: | 0% |
| 5 | ### Formater ses fichiers avec La commande accepte un fichier précis, un dossier entier ou rien du tout. | `ruff-formatter` | f2 | ruff format is the primary entrypoint to the formatter. It accepts a list of files or directories, and formats all discovered Python files: | 50% |
| | |  | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 30% |
| 6 | Elle formate alors tous les fichiers Python trouvés dans ce dossier et ses sous-dossiers. | `ruff-formatter` | f2 | ruff format is the primary entrypoint to the formatter. It accepts a list of files or directories, and formats all discovered Python files: | 67% |
| | |  | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 22% |
| 7 | Par défaut, elle modifie les fichiers directement **en place** sur le disque. | `ruff-formatter` | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 100% |
| | |  | f2 | ruff format is the primary entrypoint to the formatter. It accepts a list of files or directories, and formats all discovered Python files: | 33% |
| 8 | Si la commande réussit, elle renvoie le code de sortie . | `ruff-formatter` | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 60% |
| | |  | f4 | 0 if Ruff terminates successfully, regardless of whether any files were formatted. | 60% |
| 9 | C'est vrai qu'elle ait modifié des fichiers ou non. | `ruff-formatter` | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 29% |
| | |  | f4 | 0 if Ruff terminates successfully, regardless of whether any files were formatted. | 29% |
| 10 | Par défaut, Ruff indente avec quatre espaces. | `ruff-config` | f14 | indent-width = 4 | 40% |
| | |  | f15 | quote-style = "double" | 40% |
| 11 | Il utilise des guillemets doubles et vise 88 caractères par ligne au maximum. | `ruff-config` | f18 | line-ending = "auto" | 14% |
| | |  | f13 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 0% |
| 12 | L'option vérifie tous les fichiers ciblés sans rien écrire sur le disque. | `ruff-formatter` | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 38% |
| | |  | f2 | ruff format is the primary entrypoint to the formatter. It accepts a list of files or directories, and formats all discovered Python files: | 25% |
| 13 | Elle renvoie le code de sortie si tout est déjà formaté. | `ruff-formatter` | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 67% |
| | |  | f4 | 0 if Ruff terminates successfully, regardless of whether any files were formatted. | 50% |
| 14 | Elle renvoie si au moins un fichier doit être repris. | `ruff-formatter` | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 83% |
| | |  | f6 | 1 if Ruff terminates successfully, and one or more files would be formatted if --check were not specified. | 50% |
| 15 | En cas d'erreur de configuration ou d'option invalide, elle renvoie . | `ruff-formatter` | f7 | 2 if Ruff terminates abnormally due to invalid configuration, invalid CLI options, or an internal error. | 100% |
| | |  | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 17% |
| 16 | En intégration continue, permet aussi de vérifier le dépôt et d'afficher les écarts. | `ruff-integrations` | f23 | Ruff can also be used as a GitHub Action via ruff-action. | 62% |
| | |  | f20 | - ruff format --diff | 12% |
| 17 | Pourtant, ne trie pas les imports. | `ruff-formatter` | f12 | Currently, the Ruff formatter does not sort imports. To sort imports and format, call the Ruff linter and then the formatter: | 67% |
| | |  | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 0% |
| 18 | Lance ensuite juste après. | `ruff-formatter` | f12 | Currently, the Ruff formatter does not sort imports. To sort imports and format, call the Ruff linter and then the formatter: | 25% |
| | |  | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 0% |
| 19 | Lance ensuite juste après. | `ruff-integrations` | f20 | - ruff format --diff | 0% |
| | |  | f21 | Ruff can be used as a pre-commit hook via ruff-pre-commit: | 0% |
| 20 | Quand modifie du code, il crée parfois une ligne trop longue ou mal espacée. | `ruff-integrations` | f22 | When running with --fix, Ruff's lint hook should be placed before Ruff's formatter hook, and before Black, isort, and other formatting tools, as Ruff's fix behavior can output code changes that require reformatting. | 20% |
| | |  | f20 | - ruff format --diff | 0% |
| 21 | En passant juste après, tu remets tout au propre d'un coup. | `ruff-integrations` | f20 | - ruff format --diff | 0% |
| | |  | f21 | Ruff can be used as a pre-commit hook via ruff-pre-commit: | 0% |
| 22 | Par exemple, la règle vérifie la cohérence des guillemets en ligne. | `ruff-formatter` | f9 | bad-quotes-inline-string (Q000) | 17% |
| | |  | f11 | While the line-too-long (E501) rule can be used alongside the formatter, the formatter only makes a best-effort attempt to wrap lines at the configured line-length. As such, formatted code may exceed the line length, le… | 17% |
| 23 | Si elle impose l'opposé de , les deux outils entrent en conflit. | `ruff-formatter` | f9 | bad-quotes-inline-string (Q000) | 17% |
| | |  | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 0% |
| 24 | Pourtant, une très longue chaîne de texte peut encore dépasser et déclencher . | `ruff-formatter` | f11 | While the line-too-long (E501) rule can be used alongside the formatter, the formatter only makes a best-effort attempt to wrap lines at the configured line-length. As such, formatted code may exceed the line length, le… | 33% |
| | |  | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 11% |
| 25 | Avec la configuration par défaut de Ruff, aucune de ces règles conflictuelles n'est activée. | `ruff-formatter` | f10 | None of the above are included in Ruff's default configuration. | 88% |
| | |  | f2 | ruff format is the primary entrypoint to the formatter. It accepts a list of files or directories, and formats all discovered Python files: | 25% |
| 26 | Ils placent donc la configuration dans le fichier à la racine du dépôt. | `ruff-config` | f13 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 0% |
| | |  | f14 | indent-width = 4 | 0% |
| 27 | Toutefois, centralise déjà tout le projet. | `ruff-config` | f13 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 0% |
| | |  | f14 | indent-width = 4 | 0% |
| 28 | Les réglages et vivent sous . | `ruff-config` | f14 | indent-width = 4 | 33% |
| | |  | f13 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 0% |
| 29 | Ils servent en effet au linter comme au formatter. | `ruff-config` | f13 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 40% |
| | |  | f15 | quote-style = "double" | 20% |
| 30 | Les options propres au formatage se rangent sous . | `ruff-config` | f15 | quote-style = "double" | 40% |
| | |  | f14 | indent-width = 4 | 20% |
| 31 | Voici les cinq réglages les plus utiles dans : - : vaut par défaut, ou pour préférer les guillemets simples. | `ruff-config` | f16 | indent-style = "space" | 22% |
| | |  | f17 | skip-magic-trailing-comma = false | 22% |
| 32 | - : vaut par défaut (espaces), ou pour des tabulations. | `ruff-config` | f16 | indent-style = "space" | 100% |
| | |  | f17 | skip-magic-trailing-comma = false | 50% |
| 33 | - : vaut par défaut, ou pour uniformiser les fins de ligne entre Windows et Linux. | `ruff-config` | f18 | line-ending = "auto" | 50% |
| | |  | f16 | indent-style = "space" | 25% |
| 34 | Une virgule finale garde alors une liste sur plusieurs lignes. | `ruff-config` | f13 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 0% |
| | |  | f14 | indent-width = 4 | 0% |
| 35 | Passé à , il formate aussi le code Python dans les docstrings. | `ruff-config` | f19 | docstring-code-format = false | 50% |
| | |  | f13 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 0% |
| 36 | Pour une seule instruction, ajoute en fin de ligne. | `ruff-formatter` | f8 | Like Black, Ruff supports # fmt: on, # fmt: off, and # fmt: skip pragma comments, which can be used to temporarily disable formatting for a given code block. | 20% |
| | |  | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 0% |
| 37 | Grâce au dépôt , il exécute les hooks puis tout seul. | `ruff-integrations` | f21 | Ruff can be used as a pre-commit hook via ruff-pre-commit: | 29% |
| | |  | f23 | Ruff can also be used as a GitHub Action via ruff-action. | 14% |
| 38 | Sur GitHub Actions, lance Ruff directement. | `ruff-integrations` | f23 | Ruff can also be used as a GitHub Action via ruff-action. | 60% |
| | |  | f20 | - ruff format --diff | 20% |
| 39 | Sur GitLab CI, on exécute par exemple pour repérer tout fichier non formaté. | `ruff-integrations` | f20 | - ruff format --diff | 12% |
| | |  | f21 | Ruff can be used as a pre-commit hook via ruff-pre-commit: | 0% |
| 40 | Ils évitent ainsi les écarts entre Windows et Ubuntu (WSL). | `ruff-config` | f13 | Ruff can be configured through a pyproject.toml, ruff.toml, or .ruff.toml file. | 0% |
| | |  | f14 | indent-width = 4 | 0% |
| 41 | Au premier appel, repère le fichier non conforme et renvoie . | `ruff-formatter` | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 43% |
| | |  | f5 | 0 if Ruff terminates successfully, and no files would be formatted if --check were not specified. | 29% |
| 42 | Après , le second confirme que tout est propre et renvoie . | `ruff-formatter` | f3 | Similar to Black, running ruff format /path/to/file.py will format the given file or directory in-place, while ruff format --check /path/to/file.py will avoid writing any formatted files back, and instead exit with a no… | 17% |
| | |  | f4 | 0 if Ruff terminates successfully, regardless of whether any files were formatted. | 17% |
| 43 | Pour ne plus jamais oublier, l'équipe ajoute un fichier à la racine du dépôt. | `ruff-integrations` | f23 | Ruff can also be used as a GitHub Action via ruff-action. | 14% |
| | |  | f20 | - ruff format --diff | 0% |
| 44 | Il trie les imports et corrige les règles automatiques. | `ruff-integrations` | f20 | - ruff format --diff | 0% |
| | |  | f21 | Ruff can be used as a pre-commit hook via ruff-pre-commit: | 0% |
| 45 | Le hook passe juste après pour mettre en page le résultat. | `ruff-integrations` | f21 | Ruff can be used as a pre-commit hook via ruff-pre-commit: | 14% |
| | |  | f22 | When running with --fix, Ruff's lint hook should be placed before Ruff's formatter hook, and before Black, isort, and other formatting tools, as Ruff's fix behavior can output code changes that require reformatting. | 14% |
| 46 | Il ne trie pas les imports et ne supprime aucune instruction. | `ruff-formatter` | f12 | Currently, the Ruff formatter does not sort imports. To sort imports and format, call the Ruff linter and then the formatter: | 40% |
| | |  | f8 | Like Black, Ruff supports # fmt: on, # fmt: off, and # fmt: skip pragma comments, which can be used to temporarily disable formatting for a given code block. | 20% |
| 47 | **Correction** : Lance le linter avec et pour nettoyer et trier, puis le formatter juste après : **Symptôme** : Ruff affiche un avertissement de règle incompatible. | `ruff-formatter` | f12 | Currently, the Ruff formatter does not sort imports. To sort imports and format, call the Ruff linter and then the formatter: | 40% |
| | |  | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 13% |
| 48 | **Correction** : Lance le linter avec et pour nettoyer et trier, puis le formatter juste après : **Symptôme** : Ruff affiche un avertissement de règle incompatible. | `ruff-integrations` | f22 | When running with --fix, Ruff's lint hook should be placed before Ruff's formatter hook, and before Black, isort, and other formatting tools, as Ruff's fix behavior can output code changes that require reformatting. | 20% |
| | |  | f20 | - ruff format --diff | 7% |
| 49 | Ou bien tu as lancé après . | `ruff-formatter` | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 0% |
| | |  | f2 | ruff format is the primary entrypoint to the formatter. It accepts a list of files or directories, and formats all discovered Python files: | 0% |
| 50 | Ou bien tu as lancé après . | `ruff-integrations` | f20 | - ruff format --diff | 0% |
| | |  | f21 | Ruff can be used as a pre-commit hook via ruff-pre-commit: | 0% |
| 51 | Exécute toujours avant . | `ruff-formatter` | f12 | Currently, the Ruff formatter does not sort imports. To sort imports and format, call the Ruff linter and then the formatter: | 33% |
| | |  | f1 | The Ruff formatter is an extremely fast Python code formatter designed as a drop-in replacement for Black, available as part of the ruff CLI via ruff format. | 0% |
| 52 | Exécute toujours avant . | `ruff-integrations` | f21 | Ruff can be used as a pre-commit hook via ruff-pre-commit: | 33% |
| | |  | f22 | When running with --fix, Ruff's lint hook should be placed before Ruff's formatter hook, and before Black, isort, and other formatting tools, as Ruff's fix behavior can output code changes that require reformatting. | 33% |

## Termes en gras absents du glossaire

- formatter
- diff
- pre-commit

## Sorties de commande sans date de relevé

- lecon.mdx:17
