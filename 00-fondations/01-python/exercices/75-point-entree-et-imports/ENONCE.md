---
id: "0.1-ex75"
titre: "Point d'entrée __main__ et chemin d'import"
module: "0.1"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Point d'entrée `__main__` et chemin d'import

**Objectif évalué** : O6 (maîtriser `if __name__ == "__main__"`, l'exécution via `python -m` et la résolution du chemin d'import `sys.path`).

## Contexte

À Abidjan, une coopérative de cacao souhaite un outil utilisable de deux façons : en tant que bibliothèque importable dans d'autres scripts sans effet de bord, et directement en ligne de commande via `python -m cacao_cli`. L'outil doit aussi savoir charger un module d'extension placé dans un dossier externe sans laisser de trace dans `sys.path`.

## Ce que tu dois faire

Complète les fichiers du paquet `starter/cacao_cli/` :

### 1. `core.py`

- `compute_harvest_value(weight_kg: float, price_per_kg: int) -> int` :
  - Lève `ValueError` si `weight_kg <= 0.0` ou `price_per_kg <= 0`.
  - Renvoie `round(weight_kg * price_per_kg)`.
- `build_cli_report(producer: str, weight_kg: float, price_per_kg: int) -> str` :
  - Nettoie `producer` avec `.strip()` et lève `ValueError` s'il est vide.
  - Calcule le montant avec `compute_harvest_value`.
  - Renvoie `f"{cleaned_producer} : {weight_kg:.1f} kg -> {total} FCFA"`.
- `load_plugin_from_dir(directory: Path | str, module_name: str) -> ModuleType` :
  - Résout `directory` avec `Path(directory).resolve()`. Lève `FileNotFoundError` si ce n'est pas un dossier existant.
  - Lève `ValueError` si `module_name.strip()` est vide.
  - Ajoute le dossier résolu à `sys.path` uniquement s'il n'y est pas déjà, importe le module via `importlib.import_module(...)`, puis retire le dossier dans un bloc `finally` s'il a été ajouté par la fonction.
  - Renvoie le module chargé.

### 2. `__main__.py`

- `main(argv: list[str] | None = None) -> int` :
  - Utilise `sys.argv[1:]` quand `argv is None`.
  - Si `len(args) != 3`, affiche un message contenant `"Usage"` sur `sys.stderr` et renvoie `1`.
  - Convertit le poids en `float`, le prix en `int`, appelle `build_cli_report` et affiche le résultat sur `sys.stdout` puis renvoie `0`.
  - En cas de `ValueError`, affiche un message contenant `"Erreur"` sur `sys.stderr` et renvoie `1`.
- Conserve le bloc `if __name__ == "__main__":` en bas du fichier pour que l'import du module reste silencieux.

## Exemples

```bash
python -m cacao_cli Konan 15.0 1500
# Affiche : Konan : 15.0 kg -> 22500 FCFA
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/75-point-entree-et-imports
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
