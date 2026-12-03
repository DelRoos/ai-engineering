# Indices — Réparer le script du cahier de ventes

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Regarde attentivement la fin de la ligne `return` dans le brouillon d'Ibrahima, puis compare lettre par lettre les noms des paramètres avec ceux utilisés dans le calcul.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. La `SyntaxError` vient d'un guillemet ouvrant `"` qui n'a pas son guillemet fermant à la fin de la f-string.
2. La `NameError` vient d'une lettre manquante dans le nom de la variable `morning_sales` lors de l'addition.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Corrige l'orthographe de `morning_sales` dans l'addition, puis referme bien la chaîne de caractères avec `"` à la fin de la ligne `return`. Vérifie aussi qu'il y a bien un accent sur « après-midi ».

</details>

<details>
<summary>Tu obtiens encore <code>NameError</code> après avoir corrigé la f-string ?</summary>

Python signale toujours les `SyntaxError` **avant** d'exécuter le code. Une fois le guillemet ajouté, le script se lance enfin et découvre la `NameError` sur `mornin_sales`. Vérifie que chaque variable utilisée existe bien dans les paramètres ou a été définie juste avant.

</details>
