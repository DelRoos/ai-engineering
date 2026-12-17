---
id: "0.1-ex57"
titre: "Explorateur de rapports avec pathlib"
module: "0.1"
objectifs: [O5]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Explorateur de rapports avec pathlib

**Objectif évalué** : O5 (manipuler des chemins, parcourir des dossiers et lire/écrire des fichiers avec `pathlib.Path`).

## Contexte

À Yaoundé, Chantal centralise des rapports texte envoyés depuis plusieurs régions du Cameroun. Les fichiers `.txt` sont répartis dans des sous-dossiers. Elle veut automatiser leur inventaire et leur fusion avec `pathlib` sans manipuler de chaînes de chemins à la main.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `list_txt_stems(root_dir)`

- Utilise `Path(root_dir).rglob("*.txt")` pour trouver récursivement tous les éléments se terminant par `.txt`.
- Garde uniquement les vrais fichiers (`.is_file()`).
- Renvoie la liste triée (`sorted(...)`) de leurs noms sans extension (`.stem`).

### 2. `merge_txt_files(root_dir, output_file)`

- Parcours les fichiers `.txt` (`.is_file()`) trouvés avec `rglob("*.txt")`, triés par chemin (`sorted(...)`).
- Lis chaque fichier avec `.read_text(encoding="utf-8")` et nettoie-le avec `.strip()`.
- Ignore les fichiers vides (après `.strip()`).
- Crée les dossiers parents de `output_file` si besoin (`mkdir(parents=True, exist_ok=True)`).
- Écris les contenus non vides séparés par `"\n"` (avec un `"\n"` final s'il y a au moins un contenu, sinon `""`) dans `output_file` en UTF-8.
- Renvoie le nombre de fichiers fusionnés.

## Exemples

```python
>>> list_txt_stems("rapports")
['bilan_bafoussam', 'etat_douala']
>>> merge_txt_files("rapports", "archives/resume.txt")
2
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/57-explorateur-pathlib
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
