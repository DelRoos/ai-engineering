# Indices — Premier script shell et variables

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `validate_script_header`, découpe le texte avec `script_text.splitlines()`. Inspecte `lines[0].strip()` uniquement pour le shebang : s'il y a une ligne vide avant `#!`, `has_shebang` doit être `False`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `diagnose_variable_issues`, ignore les lignes vides et celles dont `.strip()` commence par `#`. Pour repérer `assignment_spaces`, une expression régulière comme `r"^\s*[A-Za-z_][A-Za-z0-9_]*(?:\s+=|=\s+)"` détecte les espaces autour de `=`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour distinguer `unquoted_variable` et `single_quoted_variable`, parcours la ligne caractère par caractère en maintenant deux booléens `in_single` et `in_double`. Quand tu rencontres `$` suivi d'un nom de variable, d'un chiffre, de `{` ou de `@` : si `in_single` est vrai, c'est `single_quoted_variable` ; si ni `in_single` ni `in_double` ne sont vrais, c'est `unquoted_variable`.

</details>

<details>
<summary>Attention à $(date +%Y-%m-%d) !</summary>

Lors du parcours caractère par caractère, `$(...)` commence par `$` suivi de `(`. Ce n'est pas une variable `$VAR`, mais une substitution de commande : ne la signale pas comme `unquoted_variable`.

</details>
