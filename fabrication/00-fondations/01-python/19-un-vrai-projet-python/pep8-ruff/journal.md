# Journal de production — `0.1/pep8-ruff`

## Plan

### Décisions
- **Périmètre exact** : la leçon porte sur PEP 8 (lisibilité, mise en page, nommage, `is None`) et sa vérification automatique avec `ruff check` (`--fix`, préfixes `E`, `F`, `W`, `I`, configuration dans `pyproject.toml`, distinction linter vs exécution).
- **Frontières avec les autres leçons du chapitre 19** :
  - `structure-projet` (notion suivante) traitera l'organisation `src/`, `tests/`, `docs/`.
  - `ruff-format` (dernière notion) traitera le formateur automatique `ruff format`. On ne détaille donc pas `ruff format` ici.
- **Fil rouge** : Ibrahima et Fatou au marché de Sandaga (Dakar). Ibrahima relit un script de suivi des ventes écrit trois semaines plus tôt.
- **Analogie** : correcteur d'orthographe et de mise en page sur un cahier de comptes (ne vérifie pas la justesse des additions).

### Écarté
- Ne pas détailler `ruff format` (réservé à `0.1/ruff-format`).
- Ne pas lister les 900+ règles de Ruff : se concentrer sur `E`, `F`, `W`, `I` et 6 codes parlants (`F401`, `F841`, `E501`, `E711`, `W291`, `I001`).
- Ne pas recommander d'assistant de code IA (interdit à l'étape 0).

### Doutes
- Aucun doute technique : toutes les sources (`peps.python.org/pep-0008/` et `docs.astral.sh/ruff/`) ont été lues avec `lire_page.py`, et `ruff 0.17.6` est disponible localement pour relever les vraies sorties CLI.

## Rédaction

### Décisions
- Exemples ancrés sur le suivi des ventes de Fatou à Sandaga (`sales_report.py` et `sales_report_clean.py`).
- Sortie réelle de `ruff check --select E,F,W,I sales_report.py` relevée le 18 décembre 2026 avec Ruff 0.17.6 (extrait fidèle).
- Schéma SVG sobre avec 5 boîtes et flèches, couleurs moyennes lisibles en thème clair et sombre.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, le code est lu bien plus souvent qu'il n'est écrit » | f1 |
| « PEP 8 (le guide de style pour le code Python…) » | f1 |
| « PEP 8 vise deux objectifs : la lisibilité et la cohérence… » | f1 |
| « L'indentation : utilise toujours 4 espaces par niveau… » | f2 |
| « La longueur des lignes : PEP 8 recommande 79 caractères… » | f2 |
| « En équipe, un maximum jusqu'à 99 caractères reste toléré… » | f2 |
| « Les lignes vides : place deux lignes vides avant et après… » | f3 |
| « À l'intérieur d'une classe, sépare les méthodes… » | f3 |
| « Les espaces : évite les espaces superflus juste à l'intérieur… » | f5 |
| « Les imports : mets chaque import sur sa propre ligne… » | f4 |
| « Classe-les en trois groupes séparés par une ligne vide… » | f4 |
| « Les comparaisons à None : écris toujours is None… » | f8 |
| « Variable, fonction, méthode : snake_case… » | f6 |
| « Classe, exception : CapWords… » | f6 |
| « Noms à éviter : Lettres isolées l, O ou I… » | f7 |
| « Tant que la syntaxe est valide, Python ignore les lignes… » | f9 |
| « Un linter… pratique une analyse statique… sans jamais les exécuter » | f9 |
| « ruff (un linter et formateur Python très rapide écrit en Rust…) » | f10 |
| « Sans argument, elle analyse récursivement tous les fichiers Python… » | f11 |
| « Tu peux aussi viser un fichier précis avec ruff check mon_script.py » | f11 |
| « Chaque anomalie détectée porte un code composé… » | f15 |
| « Les lettres indiquent l'outil historique dont vient la règle » | f15 |
| « F (Pyflakes) : repère des oublis ou des erreurs probables… » | f15 |
| « F401 signale un import inutilisé » | f16 |
| « F841 une variable locale affectée mais jamais lue » | f17 |
| « E (pycodestyle, erreurs de style) : vérifie la mise en page PEP 8 » | f15 |
| « E501 signale une ligne trop longue (88 caractères par défaut…) » | f18 |
| « E711 une comparaison == None » | f19 |
| « W (pycodestyle, avertissements) : signale… W291, les espaces invisibles… » | f15, f20 |
| « I (isort) : vérifie l'ordre et le regroupement des imports (I001) » | f15, f21 |
| « Il vaut 0 si aucune erreur n'est trouvée…, 1 s'il reste des anomalies, et 2… » | f14 |
| « Pour laisser Ruff réparer tout seul les erreurs simples, ajoute --fix » | f12 |
| « Par défaut, Ruff applique uniquement les corrections sûres… » | f12 |
| « Les corrections risquées… ne s'appliquent qu'avec --unsafe-fixes » | f13 |
| « Ruff le lit automatiquement pour appliquer les mêmes règles… » | f22 |
| « Tu y places deux sections principales : [tool.ruff]… et [tool.ruff.lint]… » | f22 |
| « Par défaut, sans configuration, Ruff cible Python 3.11, fixe la longueur… à 88… » | f23 |
| « ajoute le commentaire # noqa suivi du code de règle sur cette ligne » | f24 |
| « L'interpréteur Python ne vérifie pas le style PEP 8 à l'exécution » | f9 |
| « Certaines règles n'ont pas de correction automatique (E501), ou… risquée (F841)… » | f13, f17, f18 |
| « La section [tool.ruff] fixe la version cible… et [tool.ruff.lint] active… » | f22, f23 |
