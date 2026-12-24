# Indices — Marquer et gérer les versions avec git tag

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Utilise `git rev-list -n 1 <tag_name>` pour obtenir le hash du commit pointé par un tag, qu'il soit léger ou annoté (`git rev-parse <tag_name>` renverrait l'objet tag pour un tag annoté).

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour créer un tag sur un ancien commit, ajoute `target_commit` en dernier argument de `git tag` : `["tag", "-a", tag_name, "-m", message, target_commit]`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `list_and_filter_tags`, passe `["tag", "-l", pattern.strip()]` quand `pattern` n'est pas `None`, puis découpe `splitlines()` en filtrant les lignes vides.

</details>

<details>
<summary>Attention à git rev-parse sur un tag annoté !</summary>

Un tag annoté est un objet Git distinct du commit. `git rev-parse v1.0.0` renvoie le hash de l'objet tag, pas celui du commit ! Utilise `git rev-list -n 1 v1.0.0` (ou `git rev-parse v1.0.0^{commit}`) pour obtenir le hash exact du commit cible.

</details>
