# Indices — Droits sur les fichiers et chmod

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Dans `ls -l`, le premier mot (`ls_line.strip().split()[0]`) contient les 10 caractères : l'indice `0` donne le type (`-`, `d`, `l`), puis `1:4`, `4:7` et `7:10` donnent `u`, `g` et `o`.
2. Pour convertir un bloc de 3 lettres en chiffre octal, additionne `4` si `'r'`, `2` si `'w'` et `1` si `'x'`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `apply_chmod`, stocke les 3 chiffres octaux dans une liste d'entiers `[int(c) for c in current_octal]`. Pour chaque clause symbolique :
- trouve la position du premier opérateur parmi `+`, `-`, `=` ;
- calcule le masque binaire des droits demandés (`r=4`, `w=2`, `x=1`) ;
- applique `|=` pour `+`, `&= ~mask & 7` pour `-`, et `=` pour fixer exactement.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `diagnose_permission_denied`, retiens que sur un `"dossier"`, `"cd"` et `"execute"` demandent le bit `"x"` (valeur `1`), alors que `"ls"` et `"read"` demandent `"r"` (valeur `4`). Teste ensuite `bool(int(octal_mode[idx]) & valeur_bit)`.

</details>

<details>
<summary>Attention à l'opérateur = en mode symbolique !</summary>

Une clause comme `o=` (rien après `=`) est valide : elle retire tous les droits aux autres (`0`). En revanche, `u+` ou `g-` sans lettre après l'opérateur doit lever `ValueError`.

</details>
