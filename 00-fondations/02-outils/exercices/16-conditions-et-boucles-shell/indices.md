# Indices — Conditions et boucles en shell

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `evaluate_shell_condition`, commence par vérifier les délimiteurs : `[[` et `]]` (ou `[` et `]`) doivent être suivis et précédés d'une espace. Utilise ensuite `shlex.shlex(inner, posix=False)` avec `whitespace_split = True` pour découper en jetons tout en gardant les guillemets autour des opérandes.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour gérer `||` et `&&` dans `[[ ... ]]`, découpe la liste de jetons sur `"||"`, puis chaque sous-liste sur `"&&"`. Le résultat est `True` dès qu'un groupe `||` a tous ses sous-groupes `&&` vrais.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `audit_conditions_and_loops`, maintiens deux compteurs `if_balance` (`+1` sur `if`, `-1` sur `fi`) et `loop_balance` (`+1` sur `for` ou `while`, `-1` sur `done`). Si l'un est non nul à la fin du fichier, ajoute un diagnostic à la ligne `0`.

</details>

<details>
<summary>Attention aux guillemets avec `= *.md` !</summary>

Dans `[[ "$fichier" = *.md ]]`, `*.md` n'a pas de guillemets : tu peux utiliser `fnmatch.fnmatchcase(left, right)`. En revanche, si la partie droite est entre guillemets (`"*.md"`), elle doit être comparée littéralement avec `==`.

</details>
