# Indices — Publier son dépôt : URL SSH et premier push

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Commence par `https_to_ssh` : c'est du texte, sans Git. Prends une URL sur papier, par exemple celle de ton dépôt `kara-github`. Barre le début `https://github.com/`, puis le `/` final, puis le `.git` final. Il reste « compte/dépôt » : tu n'as plus qu'à le recoller derrière `git@github.com:`.

Pour `publish_repo`, refais d'abord à la main l'exemple 1 de la leçon « push et pull ». Prends le dépôt nu `github-essai.git` à la place de GitHub. Ta fonction lance les mêmes commandes, avec `_run_git`. Avant, elle fait ses vérifications.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `https_to_ssh`, dans l'ordre :

1. Le refus si l'URL ne commence pas par `HTTPS_PREFIX`.
2. Une variable qui garde la suite de l'URL, après `HTTPS_PREFIX` : le découpage avec la longueur du préfixe.
3. Deux nettoyages de la fin, avec `.removesuffix()` : d'abord le `/`, ensuite le `.git`. L'ordre compte, car `….git/` finit par un `/`.
4. Le découpage avec `.split("/")`, puis un refus si la liste n'a pas deux éléments.
5. Une boucle sur les deux morceaux : un refus si le morceau est vide, puis une boucle sur ses caractères.

Pour `publish_repo`, dans l'ordre : la vérification de `main`, la liste des remotes, la comparaison des URL (ou l'ajout d'`origin`), le push, le `return`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour `https_to_ssh`, garde dans des variables le texte en cours de nettoyage : chaque étape le raccourcit. Chaque caractère doit être dans `ALLOWED` : la condition de refus utilise donc `not in`. Construis le résultat avec une f-string qui met bout à bout `SSH_PREFIX`, le compte, le `/`, le dépôt et `.git`.

Pour `publish_repo`, la sortie de `git remote` est un texte, un nom par ligne : `.splitlines()` en fait une liste. Teste ensuite si `"origin"` est dans cette liste. Si oui, demande son URL à Git et compare-la, avec `!=`, à celle reçue : c'est là que tombe le refus. Si non, ajoute le remote. Le push vient après ce `if` / `else`, pour les deux cas.

</details>

<details>
<summary>Un test dit que la branche amont manque, ou qu'elle n'est pas origin/main ?</summary>

Ton push a bien envoyé `main`, mais sans l'option `-u` (`--set-upstream`). Sans elle, `main` ne sait pas où aller pour un `git pull` ou un `git push` sans argument. Vérifie aussi le nom du remote : il doit s'appeler exactement `origin`, dans la commande qui l'ajoute comme dans celle qui pousse.

Pour voir l'état de ton dépôt d'essai, tape `git rev-parse --abbrev-ref main@{upstream}` : la réponse doit être `origin/main`.

</details>
