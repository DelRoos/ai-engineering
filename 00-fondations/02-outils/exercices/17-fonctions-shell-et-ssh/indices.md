# Indices — Fonctions shell et accès distant SSH

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `parse_ssh_config`, parcours les lignes nettoyées avec `.strip()`, ignore les lignes vides et `#`. Utilise `line.split(None, 1)` et `.lower()` sur le mot-clé (`host`, `hostname`, `user`, `port`) pour gérer les majuscules/minuscules.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `build_transfer_command`, rappelle-toi que `scp` prend `-P` en **majuscule** pour le port, tandis que `rsync -avz` reçoit le port via `-e "ssh -p <port>"` — et uniquement quand `use_alias` est `False` et `port != 22`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `audit_shell_functions`, suis un booléen `in_function` et un compteur `brace_depth`. À l'intérieur d'une fonction, vérifie si une ligne d'affectation (`VAR=...`) ne commence pas par `local `, et si une ligne `return ...` a un argument entier entre `0` et `255` (ou `$?`).

</details>

<details>
<summary>Attention à la casse des directives SSH !</summary>

Dans `~/.ssh/config`, `Hostname`, `HostName` ou `hostname` sont tous valides en OpenSSH. Compare la clé en minuscules (`key.lower()`), mais conserve la valeur telle quelle.

</details>
