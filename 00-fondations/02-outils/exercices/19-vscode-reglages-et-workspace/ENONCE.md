---
id: "0.2-ex19"
titre: "Réglages VS Code et espace de travail"
module: "0.2"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Réglages VS Code et espace de travail

**Objectif évalué** : O3 (configurer `.vscode/settings.json` et `.vscode/extensions.json`, et valider des réglages Python/Ruff sans extensions lourdes).

## Contexte

À Lomé, Koffi et Aïcha préparent l'espace de travail VS Code du projet de la coopérative de karité de Kara. Pour éviter que leurs PC de 8 Go de RAM ralentissent et pour imposer les mêmes règles Python à toute l'équipe, ils veulent un outil qui audite `.vscode/extensions.json`, calcule la priorité des réglages entre utilisateur et espace de travail, et génère des fichiers `.vscode/` propres.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `audit_extensions_config(extensions_json)`

Analyse une chaîne JSON représentant `.vscode/extensions.json` (lève `ValueError` si la chaîne est vide, invalide, si la racine n'est pas un objet ou si `"recommendations"` n'est pas une liste de chaînes non vides) et renvoie un dictionnaire :

- `"recommendations"` : liste des identifiants nettoyés avec `.strip()` ;
- `"missing_required"` : liste des extensions indispensables manquantes parmi `["ms-python.python", "charliermarsh.ruff"]` (dans cet ordre) ;
- `"heavy_extensions"` : liste des extensions recommandées contenant `"pack"`, `"copilot"`, `"tabnine"` ou `"kite"` (insensible à la casse), dans l'ordre d'apparition ;
- `"valid"` : `True` si `missing_required` et `heavy_extensions` sont vides.

### 2. `resolve_python_formatting(user_settings_json, workspace_settings_json)`

Analyse les deux chaînes JSON de réglages (lève `ValueError` si l'une est vide, invalide, pas un objet, ou si un bloc `"[python]"` n'est pas un objet) et applique l'ordre de priorité de VS Code pour `"editor.defaultFormatter"` (défaut `None`) et `"editor.formatOnSave"` (défaut `False`) :

1. réglages utilisateur généraux ;
2. réglages d'espace de travail généraux ;
3. bloc `"[python]"` utilisateur ;
4. bloc `"[python]"` de l'espace de travail.

Renvoie un dictionnaire avec :

- `"default_formatter"` : chaîne ou `None` ;
- `"format_on_save"` : booléen ;
- `"ruff_ready"` : `True` si `default_formatter == "charliermarsh.ruff"` et `format_on_save is True` ;
- `"unsafe_workspace_keys"` : liste des clés de premier niveau de l'espace de travail appartenant à `{"git.path", "terminal.external.linuxExec", "terminal.external.windowsExec", "terminal.external.osxExec"}` (dans leur ordre d'apparition).

### 3. `build_workspace_configs(tab_size=4, extra_recommendations=None)`

Génère les deux fichiers de configuration au format JSON indenté (`indent=4`) :

- Lève `ValueError` si `tab_size` n'est pas un entier (hors `bool`) entre `1` et `8` inclus.
- Lève `ValueError` si un élément de `extra_recommendations` n'est pas au format `editeur.nom` (sans espace, avec `.`) ou correspond à une extension lourde (`pack`, `copilot`, `tabnine`, `kite`).
- Renvoie `{"settings_json": ..., "extensions_json": ...}` où :
  - `settings_json` définit `"editor.tabSize"`, `"editor.insertSpaces": True`, `"markdown.validate.enabled": True`, et `"[python]"` avec `"editor.defaultFormatter": "charliermarsh.ruff"` et `"editor.formatOnSave": True` ;
  - `extensions_json` contient `"recommendations"` avec `"ms-python.python"`, `"charliermarsh.ruff"` et les ajouts éventuels sans doublon.

## Exemples

```python
>>> audit_extensions_config('{"recommendations": ["ms-python.python", "charliermarsh.ruff"]}')["valid"]
True
>>> resolve_python_formatting('{"editor.formatOnSave": false}', '{"[python]": {"editor.defaultFormatter": "charliermarsh.ruff", "editor.formatOnSave": true}}')["ruff_ready"]
True
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/19-vscode-reglages-et-workspace
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
