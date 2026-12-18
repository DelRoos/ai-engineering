# Indices — Se repérer dans les dossiers et fichiers cachés

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Pour `resolve_cd`, traite d'abord les cas spéciaux (`""`, `"~"`, `"~/"`, `"-"`) avant de normaliser le chemin avec `/` et `..`.
2. Pour `list_visible_entries`, utilise un ensemble (`set`) pour éviter les doublons avant de trier avec `sorted(...)`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour normaliser un chemin POSIX dans `resolve_cd`, découpe-le avec `.split("/")` et parcours les segments dans une pile (`list`) :
- ignore `""` et `"."` ;
- sur `".."`, retire le dernier élément de la pile si elle n'est pas vide ;
- sinon, ajoute le segment à la pile ;
- reconstruis le chemin final avec `"/" + "/".join(pile)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `list_visible_entries` :
- `show_all=True` : fais l'union de `set(entries)` et `{"." , ".."}`, puis renvoie `sorted(...)`.
- `almost_all=True` : garde les éléments différents de `"."` et `".."`.
- Par défaut : garde uniquement les éléments qui ne vérifient pas `.startswith(".")`.

</details>

<details>
<summary>Un problème avec la racine "/" ou OLDPWD ?</summary>

- Si la pile est vide après avoir traité tous les `".."`, `"/" + "/".join([])` donne bien `"/"`.
- Si `target == "-"` et `not old_dir`, n'oublie pas de lever `ValueError("OLDPWD n'est pas défini")`.

</details>
