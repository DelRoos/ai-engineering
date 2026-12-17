---
id: "0.1-ex80"
titre: "Export coopératif : parler au système avec os et sys"
module: "0.1"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Export coopératif : parler au système avec `os` et `sys`

**Objectif évalué** : O6 (lire l'environnement avec `os`, inspecter l'exécution et gérer `sys.argv`, `sys.stderr` et `sys.exit`).

## Contexte

À Ouagadougou, Moussa automatise l'export des factures d'une coopérative sur Windows et sur Linux. Son script doit lire une variable d'environnement avec sécurité, valider les arguments reçus en ligne de commande, inspecter la plateforme d'exécution et signaler les erreurs sur `sys.stderr` avant de quitter avec un code non nul.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions :

1. `read_env_setting(name: str, default: str = "test") -> str` :
   - Lève `ValueError` si `name.strip()` est vide.
   - Lit la variable `name` avec `os.getenv(cleaned_name, "").strip()`.
   - Renvoie cette valeur si elle est non vide, sinon `default`.
2. `parse_cli_args(argv: list[str]) -> tuple[str, int]` :
   - Lève `ValueError` si `len(argv) < 3`.
   - Nettoie `argv[1]` avec `.strip()` et lève `ValueError` s'il est vide.
   - Convertit `argv[2]` en `int` (lève `ValueError` si la conversion échoue ou si l'entier est `<= 0`).
   - Renvoie `(filename, limit)`.
3. `inspect_runtime() -> dict[str, object]` :
   - Renvoie `{"cwd": os.getcwd(), "os_name": os.name, "platform": sys.platform, "python_ok": sys.version_info >= (3, 11)}`.
4. `require_valid_args(argv: list[str]) -> tuple[str, int]` :
   - Appelle `parse_cli_args(argv)`.
   - En cas de `ValueError`, affiche un message commençant par `"Erreur : ..."` sur `sys.stderr` (`file=sys.stderr`) et quitte avec `sys.exit(1)`.

## Exemples

```python
>>> parse_cli_args(["export.py", "mangues.csv", "100"])
('mangues.csv', 100)
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/80-cli-os-sys
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
