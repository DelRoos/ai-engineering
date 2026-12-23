---
id: "0.2-ex15"
titre: "Premier script shell et variables"
module: "0.2"
objectifs: [O2]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Premier script shell et variables

**Objectif évalué** : O2 (structurer un script shell avec shebang portable et `set -euo pipefail`, et diagnostiquer les pièges de variables et de guillemets).

## Contexte

À Lomé, Koffi et Aïcha automatisent l'export quotidien des lots de la coopérative de karité de Kara. Avant de lancer leurs scripts `.sh` en production, ils veulent un outil de contrôle automatique qui vérifie l'en-tête du script, repère les erreurs classiques de variables bash (`NOM = "Kara"`, `$VILLE` sans guillemets, `'$VILLE'` entre guillemets simples) et génère un modèle de script propre.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `validate_script_header(script_text)`

Analyse le texte d'un script shell (lève `ValueError` si `script_text` est vide ou ne contient que des espaces) et renvoie un dictionnaire avec :

- `"has_shebang"` : `True` si la **toute première ligne** commence par `#!` ;
- `"shebang_portable"` : `True` si la première ligne (nettoyée avec `.strip()`) vaut exactement `"#!/usr/bin/env bash"` ;
- `"shebang"` : la première ligne nettoyée si `has_shebang` est vrai, sinon `None` ;
- `"has_strict_mode"` : `True` si une ligne hors commentaire vaut exactement `"set -euo pipefail"` ;
- `"comment_lines"` : nombre de lignes commençant par `#` (hors shebang en ligne 1) ;
- `"issues"` : liste pouvant contenir `"missing_shebang"`, `"non_portable_shebang"` (si shebang présent mais non portable) et `"missing_strict_mode"` ;
- `"valid"` : `True` si `issues` est vide.

### 2. `diagnose_variable_issues(script_text)`

Parcourt les lignes non vides et hors commentaires (après `.strip()`) d'un script (lève `ValueError` si vide) et renvoie la liste des problèmes trouvés sous forme de dictionnaires `{"line": numero_ligne, "code": code, "content": ligne_nettoyee}` :

- `"assignment_spaces"` : espace avant ou juste après `=` dans une affectation (`NOM = "Kara"`, `NOM= "Kara"`) ;
- `"unquoted_variable"` : variable (`$NOM`, `${NOM}`, `$1`, `$@`) utilisée hors guillemets doubles et hors guillemets simples (ex. `mkdir $VILLE`) ;
- `"single_quoted_variable"` : variable placée à l'intérieur de guillemets simples `'...'` (ex. `echo '$VILLE'`), ce qui empêche son expansion.

### 3. `build_export_script(script_name, default_product, target_dir)`

Génère un script bash complet (lève `ValueError` si un des trois paramètres est vide) qui :

- commence par `#!/usr/bin/env bash`, suivi de `set -euo pipefail` et d'au moins un commentaire `#` citant `script_name` ;
- définit le produit par défaut (`default_product`), le dossier cible (`target_dir`) et capture la date avec `DATE_JOUR=$(date +%Y-%m-%d)` ;
- protège toutes ses variables par des guillemets doubles (aucune erreur détectée par `diagnose_variable_issues`) et se termine par `exit 0`.

## Exemples

```python
>>> validate_script_header("#!/usr/bin/env bash\nset -euo pipefail\n# Export\necho ok\n")["valid"]
True
>>> diagnose_variable_issues('VILLE = "Kara"\nmkdir $VILLE\n')
[{'line': 1, 'code': 'assignment_spaces', 'content': 'VILLE = "Kara"'}, {'line': 2, 'code': 'unquoted_variable', 'content': 'mkdir $VILLE'}]
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/15-premier-script-et-variables
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
