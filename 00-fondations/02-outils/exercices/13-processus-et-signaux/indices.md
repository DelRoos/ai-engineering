# Indices — Processus, signaux et éditeur nano

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `parse_ps_aux`, `line.split(None, 10)` découpe sur les espaces uniquement 10 fois : l'indice `10` contient ainsi toute la commande complète, même si elle contient des espaces et des options.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `find_heavy_processes`, passe `key=lambda p: (-float(p["cpu"]), int(p["pid"]))` à `sorted(...)` pour trier par CPU décroissant puis par PID croissant.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `resolve_editor_command`, range les 6 couples `(action, séquence)` dans un dictionnaire `_EDITOR_SHORTCUTS`. Si `action not in _EDITOR_SHORTCUTS`, lève `ValueError`, sinon renvoie `_EDITOR_SHORTCUTS[action]`.

</details>

<details>
<summary>Attention aux indices des colonnes de ps aux !</summary>

Dans `ps aux` : `0` = `USER`, `1` = `PID`, `2` = `%CPU`, `3` = `%MEM`, `4` = `VSZ`, `5` = `RSS`, `6` = `TTY`, `7` = `STAT`, `8` = `START`, `9` = `TIME`, `10` = `COMMAND`.

</details>
