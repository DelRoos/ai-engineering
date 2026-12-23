# Indices — README Markdown GFM pour la coopérative de Kara

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `validate_markdown_readme`, maintiens un booléen `in_code_block` qui bascule quand une ligne commence par ```` ``` ```` ou `~~~`. Tant que `in_code_block` est vrai, ignore les `# `, liens, images et tâches afin qu'un commentaire `# ...` dans un bloc Python ne soit pas compté comme un titre H1.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour distinguer une image `![alt](url)` d'un lien `[texte](url)` avec une expression régulière, utilise un *negative lookbehind* sur le lien : `r"(?<!!)\[([^\]]+)\]\(([^)\n]+)\)"`. Pour le tableau, vérifie à la fois que `lines[idx - 1]` contient `|`, que `lines[idx]` correspond au séparateur `---`, et que `lines[idx - 2].strip() == ""` (ou `idx == 1`).

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `build_kara_readme`, sépare chaque bloc (titre, image, paragraphe du lien, titre H2, tableau, titre H2, bloc `bash`, titre H2, liste de tâches) par `"\n\n"` avec `"\n\n".join(sections) + "\n"`. Ainsi, le tableau et le bloc de code sont toujours précédés d'une ligne vide.

</details>

<details>
<summary>Attention aux chemins Windows dans les tests !</summary>

Un chemin comme `C:\Users\Awa\logo.png` ou `/home/koffi/logo.png` marche sur un seul PC mais casse sur GitHub. Utilise `re.match(r"^[A-Za-z]:\\", url)` pour repérer les chemins Windows et `.startswith(("/Users/", "/home/", "file://"))` pour les autres chemins absolus locaux.

</details>
