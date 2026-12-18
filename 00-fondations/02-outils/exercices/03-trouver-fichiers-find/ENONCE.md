---
id: "0.2-ex03"
titre: "Retrouver des fichiers avec find"
module: "0.2"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Retrouver des fichiers avec find

**Objectif évalué** : O1 (parcourir une arborescence avec `find`, filtrer par type, nom, profondeur et taille, et formuler `-exec`).

## Contexte

Le projet `cooperative-kara` contient maintenant des fiches Markdown, des archives et des images. Aïcha veut repérer les images qui dépassent 50 KiB (pour économiser son forfait mobile) et lister les fiches sans se tromper de casse.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `find_files(root, maxdepth=None, entry_type=None, name_pattern=None, ignore_case=False, min_size_kib=None)`

Parcourt récursivement `root` (avec `root.rglob("*")`) et renvoie la liste triée des chemins relatifs au format POSIX (`rel.as_posix()`) vérifiant tous les critères donnés (ET logique) :

- `maxdepth` : nombre maximal de niveaux (`len(rel.parts) <= maxdepth`).
- `entry_type` : `"f"` pour les fichiers uniquement, `"d"` pour les dossiers uniquement, `None` pour tous.
- `name_pattern` : motif glob appliqué uniquement au nom final (`path.name`), sensible à la casse par défaut (`fnmatch.fnmatchcase`), ou insensible si `ignore_case=True` (comme `-iname`).
- `min_size_kib` : si précisé, ne garde que les fichiers dont la taille dépasse strictement `min_size_kib * 1024` octets (comme `-size +Nk`).

### 2. `format_find_command(start_dir, maxdepth=None, entry_type=None, pattern=None, ignore_case=False, exec_cmd=None, batch=True)`

Construit une commande `find` valide sous forme de chaîne :

- Commence par `find <start_dir>`.
- Place `-maxdepth <N>` juste après `<start_dir>` si `maxdepth` est fourni.
- Ajoute `-type <entry_type>` si `entry_type` est fourni (`"f"`, `"d"` ou `"l"` ; lève `ValueError` sinon).
- Ajoute `-name '<pattern>'` (ou `-iname '<pattern>'` si `ignore_case=True`) si `pattern` est fourni.
- Ajoute `-exec <exec_cmd> {} +` si `batch=True`, ou `-exec <exec_cmd> {} \;` si `batch=False`.

## Exemples

```python
>>> format_find_command("pages", maxdepth=2, entry_type="f", pattern="*.md")
"find pages -maxdepth 2 -type f -name '*.md'"
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/03-trouver-fichiers-find
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
