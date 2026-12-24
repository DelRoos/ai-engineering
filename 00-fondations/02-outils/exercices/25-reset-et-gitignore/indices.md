# Indices — Maîtriser git reset et protéger son dépôt avec .gitignore

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Après `git reset --<mode> <target>`, Git enregistre l'ancienne position de `HEAD` dans `ORIG_HEAD`. Tu peux lire les deux avec `git rev-parse HEAD` et `git rev-parse ORIG_HEAD`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `write_python_gitignore`, utilise un ensemble `seen` pour conserver l'ordre d'insertion tout en éliminant les doublons entre les motifs par défaut et `extra_patterns`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `untrack_secret_file`, `git rm --cached -- <secret_path>` retire le fichier de l'index sans le supprimer du disque. Ensuite `git check-ignore -q <secret_path>` renvoie le code de retour `0` si le fichier est bien ignoré par `.gitignore`.

</details>

<details>
<summary>Attention à l'ordre dans untrack_secret_file !</summary>

Ajoute `secret_path` dans `.gitignore` puis fais `git add .gitignore` avant ou avec le commit qui suit `git rm --cached`, sinon `.env` réapparaîtra en `?? .env` dans `git status` !

</details>
