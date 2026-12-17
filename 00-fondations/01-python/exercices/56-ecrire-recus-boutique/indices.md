# Indices — Écrire des reçus de boutique

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Dans `write_receipt`, le mode `"w"` remplace le fichier s'il existe déjà.
2. Dans `append_sale_log`, le mode `"a"` ajoute à la fin du fichier sans effacer les lignes précédentes.
3. Dans `count_logged_sales`, teste d'abord `if not Path(log_path).exists(): return 0`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Tu peux préparer une liste de lignes avec `\n` à la fin de chaque chaîne, puis appeler `file.writelines(lines)`. Par exemple, commence par la ligne `"Client : ...\n"`, ajoute chaque article `"- nom : prix FCFA\n"`, puis termine par `"Total : ... FCFA\n"`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour `append_sale_log`, ouvre `log_path` en mode `"a"` avec `encoding="utf-8"` et écris la ligne `f"{date_str};{customer};{total}\n"`. N'oublie pas `encoding="utf-8"` dans les trois fonctions pour les prénoms et articles avec accents.

</details>

<details>
<summary>Un retour à la ligne manque ou les ventes s'écrasent ?</summary>

`file.write(...)` et `file.writelines(...)` n'ajoutent pas `\n` automatiquement. Vérifie aussi que `append_sale_log` utilise bien `"a"` et non `"w"`.

</details>
