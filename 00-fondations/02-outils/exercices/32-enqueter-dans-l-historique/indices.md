# Indices — Enquêter dans l'historique : qui, quand, et ce qu'il y avait avant

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Commence dans ton terminal, pas dans Python. Dans ton dépôt d'essai `kara-blame`, lance les commandes du tableau de l'énoncé, une par une. Regarde bien ce que chacune affiche.

Chaque fonction lance **une seule** commande Git avec `_run_git`, puis travaille sur le texte reçu. La seule vraie difficulté est dans `who_wrote_line` : trouver les bonnes lignes dans la sortie `--porcelain`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour chaque fonction, construis d'abord la liste des arguments, morceau par morceau.

- `who_wrote_line` : commence par `blame`, `--porcelain`, `-L` et le texte « ligne,ligne » fait avec `line_number`. Ajoute `-w` seulement si `ignore_whitespace` est vrai. Termine par `--` et le chemin.
- `commits_touching_text` : commence par `log`, `-S`, le texte et `--format=%H`. Ajoute `--` et le chemin seulement si `path` n'est pas `None`.
- `file_at_commit` : vérifie d'abord les deux chaînes vides. Puis un seul argument après `show` : le commit, deux-points et le chemin, collés dans une f-string.

Ensuite, lance `_run_git` et transforme sa sortie : un dictionnaire, une liste de hash, ou le texte tel quel.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour lire la sortie de `git blame --porcelain`, découpe-la en lignes avec `.splitlines()`.

- Le hash est le premier mot de la première ligne. Découpe cette ligne avec `.split()`, puis prends l'élément d'indice 0. Compare-le à une chaîne de 40 zéros : multiplie la chaîne d'un seul zéro par 40.
- Parcours ensuite les autres lignes avec une boucle `for`. Si une ligne commence par `"author "`, avec l'espace, garde ce qui suit ce mot. Une tranche qui commence après le mot et son espace suffit. Fais de même pour `"summary "`.

L'espace après `author` compte. Sans elle, `author-mail` et `author-time` correspondent aussi.

Pour `commits_touching_text`, `.splitlines()` sur la sortie donne directement la liste. Sur une sortie vide, elle donne `[]`.

</details>

<details>
<summary>Un test dit que l'auteur est faux, ou que le hash n'a pas 40 caractères ?</summary>

- Si tu obtiens `Koffi Mensah` au lieu de `Aïcha Diallo`, tu as sans doute lu la ligne `committer`. Dans les tests, Koffi enregistre tous les commits, mais Aïcha en écrit certains. C'est la ligne `author` qu'il te faut.
- Si ton hash fait 7 ou 8 caractères, tu as lu la sortie normale de `git blame`, ou utilisé `%h`. Ajoute `--porcelain` à `git blame`, et prends `%H` dans `git log`.
- Si un test sur les espaces échoue, vérifie que `-w` n'est ajouté **que** si `ignore_whitespace` vaut `True`.

</details>
