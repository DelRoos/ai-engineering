# Journal de production — `0.1/ruff-format`

## Plan

- **Décisions** :
  - Fil rouge : Ibrahima et son amie Mariama collaborent sur les scripts de vente de Fatou à Dakar ; leurs styles d'écriture différents polluent les diffs Git.
  - Distinction claire entre `ruff check` (linter, déjà vu dans `pep8-ruff`) et `ruff format` (formatter), puis ordre d'exécution (`ruff check --fix` avant `ruff format`).
  - Couverture complète des commandes CLI (`ruff format`, `--check`, `--diff`, codes de sortie 0/1/2), de `[tool.ruff.format]` dans `pyproject.toml`, des pragmas `# fmt: off/on/skip`, des conflits potentiels (E501, Q000) et de l'intégration Git/CI (`ruff-pre-commit`, `ruff-action`, GitLab CI).
- **Écarté** :
  - Les détails avancés de compatibilité historique avec Black (« preview style », « fluent layout for method chains ») et le formatage Quarto (`{python}`) qui dépassent le besoin d'un débutant à l'étape 0.
- **Doutes** :
  - Aucun : tous les faits ont été vérifiés dans les pages officielles lues via `lire_page.py` et les sorties CLI ont été relevées en vrai avec `ruff 0.17.6` le 18 décembre 2026.

## Rédaction

- **Décisions** :
  - Analogie du metteur en page automatique pour les cahiers de comptes du marché de Sandaga, avec limite explicite (ne vérifie pas les calculs ni les lignes inutiles).
  - Exemple 1 exécutable en Python (`sales_before.py` -> `Total : 2400`) accompagné du `diff` réel obtenu avec `ruff format --diff`.
  - Note `ne pas exécuter` non nécessaire sur l'extrait du `MiniExercice 1` car il est dans un bloc `python` sans bloc `text` de sortie attendu, mais vérifions avec `contenu.py --executer` s'il l'exécute sans erreur (oui, `import json; import os; price=250; label='Beignet au mil'` est du Python valide!).
- **Écarté** :
  - Détail exhaustif de la configuration GitHub Actions YAML complète (on mentionne `astral-sh/ruff-action@v3` en prose et on montre `.pre-commit-config.yaml` en exemple 3 pour garder la leçon ciblée).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un **formatter** (en français : formateur de code) résout ce problème… » | f1 |
| « Un linter analyse le code sans l'exécuter pour repérer… » | f18 |
| « Avec `--fix`, il corrige seulement certaines anomalies sûres. » | f18 |
| « Il réécrit uniquement la mise en page du fichier… » | f1, f3 |
| « Le formatter de Ruff, lancé avec `ruff format`, remplace directement… » | f1 |
| « La commande `ruff format` accepte un fichier précis, un dossier entier… » | f2 |
| « Sans argument, elle formate tous les fichiers Python du dossier courant… » | f2 |
| « Par défaut, elle modifie les fichiers directement **en place**… » | f3 |
| « Si la commande réussit sans erreur de syntaxe ni de configuration, elle renvoie le code de sortie `0`… » | f4 |
| « Par défaut, Ruff applique une indentation de quatre espaces, des guillemets doubles et une largeur maximale de 88 caractères… » | f12, f13 |
| « L'option `--check` vérifie tous les fichiers ciblés sans rien écrire… » | f3 |
| « Elle renvoie le code de sortie `0` si tout est déjà formaté, et `1` si au moins un fichier… » | f5 |
| « En cas d'erreur de configuration ou d'option invalide, elle renvoie `2`. » | f5 |
| « L'option `--diff` n'écrit rien non plus sur le disque. » | f14 |
| « Elle affiche un **diff** (en français : différence)… » | f14 |
| « Pourtant, `ruff format` ne trie pas les imports. » | f10 |
| « Pour trier les imports et corriger les règles automatiques du linter, il faut d'abord exécuter `ruff check --fix`… » | f10, f16 |
| « Lorsque `ruff check --fix` modifie du code, il peut créer une ligne trop longue… » | f16 |
| « En passant `ruff format` juste après, tu remets tout au propre… » | f16 |
| « Par exemple, activer une règle qui impose les guillemets simples (`Q000`)… » | f8 |
| « De même, `ruff format` fait de son mieux pour couper les lignes… » | f9 |
| « Si tu suis la configuration par défaut de Ruff, ces conflits n'apparaissent pas. » | f8 |
| « Ruff lit aussi `ruff.toml` ou `.ruff.toml`, mais `pyproject.toml`… » | f11 |
| « La largeur de ligne (`line-length = 88` par défaut) et la largeur d'indentation (`indent-width = 4`)… » | f12 |
| « Les cinq réglages les plus utiles dans `[tool.ruff.format]`… » | f13 |
| « Tu peux alors suspendre le formatter sur un bloc précis avec `# fmt: off`… » | f7 |
| « Avec l'outil **pre-commit**…, tu peux exécuter `ruff-check` puis `ruff-format`… » | f15 |
| « Sur GitHub Actions, `astral-sh/ruff-action@v3` lance Ruff directement. » | f17 |
| « Sur GitLab CI, on exécute par exemple `ruff format --diff`… » | f20 |

## Relecture expert

- **Corrections appliquées** :
  - Exemple 1 : remplacement du bloc `sales_before.py` déjà formaté par le vrai script brut `sales.py`, et relevé exact de `ruff format --diff sales.py` sans BOM ni retouche.
  - Exemple 2 : alignement du texte sur `sales.py` et collage de la sortie complète de `ruff format --check sales.py`.
  - Exemple 3 et section `pre-commit` : précision de `pip install pre-commit` et `pre-commit install`, distinction hooks (`ruff-check`, `ruff-format`) vs commandes, et harmonisation sur `v0.17.6`.
  - `<Erreur>` imports : correction de `ruff check --select I --fix .` en `ruff check --select F,I --fix .`.
  - Schéma SVG et `alt` : liaison de `pyproject.toml` aux deux outils et séparation visuelle du circuit local (`pre-commit`) et du circuit sans écriture (`--check` / `--diff`, codes `0`, `1` ou `2`).
  - `sources.yaml` et renvois : ajout des citations exactes pour toutes les options `[tool.ruff.format]` et les codes de sortie `0`, `1`, `2`, précision sur `Q000` et la configuration par défaut, retrait du gras répété sur `formatter` et glose de `push` / `pull request`.
- **Re-vérification** : `contenu.py --executer` (0 bloquant, 0 alerte) et `sources.py` (0 bloquant, 2 alertes attendues sur la date des relevés CLI locaux).
