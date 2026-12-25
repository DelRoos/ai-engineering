# Journal de production — `0.2/config-git`

## Plan

- **Décisions** : centrer la leçon sur la configuration initiale de Git (`user.name`, `user.email`, `init.defaultBranch main`, `core.editor`), l'emplacement `~/.gitconfig`, la hiérarchie des trois niveaux (`--system`, `--global`, `--local`) et la vérification (`git config --list`, `git config <clé>`, `--show-origin`), sur le fil rouge de Koffi et Aïcha à Lomé / coopérative de Kara.
- **Écarté** : les options avancées de `git config` (`--worktree`, `includeIf`, `alias.*`, `credential.helper`, `core.autocrlf`) qui surchargeraient une leçon d'introduction.
- **Doutes** : aucun ; toutes les sorties de commandes Git seront relevées dans un environnement isolé (`HOME` temporaire) via Git Bash le 23 décembre 2026.

## Rédaction

- **Structure** : Problème (fil rouge Koffi & Aïcha à Lomé/Kara) -> `user.name` et `user.email` -> `init.defaultBranch main` et `core.editor` -> `~/.gitconfig` et les trois niveaux (`--system`, `--global`, `--local`) -> vérifier et diagnostiquer (`--list`, `git config <clé>`, `--show-origin`) -> analogie de l'atelier de Kara et sa limite -> schéma SVG (`assets/config-git-schema.svg`) -> 3 exemples progressifs -> 2 erreurs fréquentes -> 2 mini-exercices -> À retenir -> sources.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : aucun terme nouveau obligatoire (réutilisation de `commit`, `dépôt`, `branche`, `Vim`, `nano`, `dotfile`, `dossier personnel`).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Chaque commit (enregistrement de modifications dans l'historique) grave le nom et l'adresse e-mail de son auteur » | f6, f17 |
| « Cette signature est permanente dans l'historique du projet » | f6 |
| « Pour la définir une seule fois pour tous tes projets, tu utilises l'outil `git config` avec l'option `--global` » | f1, f3, f6 |
| « L'option `--global` applique ces valeurs à tout ton compte utilisateur sur cet ordinateur » | f3 |
| « Les variables `user.name` et `user.email` alimentent ensuite automatiquement les champs d'auteur de chaque commit » | f17 |
| « Historiquement, cette branche s'appelait `master` » | f10 |
| « Depuis la version 2.28, Git te laisse choisir le nom initial avec le paramètre `init.defaultBranch` » | f10, f16 |
| « Aujourd'hui, la convention courante est `main` » | f10 |
| « Ensuite, certaines commandes comme `git commit` ouvrent parfois un éditeur de texte pour rédiger un message » | f15 |
| « Si tu ne choisis rien, Git lance l'éditeur configuré sur le système, souvent `Vim` ou `Vi` » | f8 |
| « Or `Vim` déroute les débutants : on ne peut pas taper de texte directement et quitter demande une commande spéciale » | f9 |
| « Pour éviter ce blocage, définis `core.editor` avec un éditeur que tu connais déjà, comme `nano` » | f15 |
| « Git ne les garde pas en mémoire vive : il les enregistre dans des fichiers texte simples » | f3 |
| « Le plus utilisé est le dotfile nommé `.gitconfig`, placé dans ton dossier personnel (`~`) » | f3 |
| « `--system` : lit et écrit le fichier `[chemin]/etc/gitconfig`, valable pour tous les comptes de la machine » | f2 |
| « `--global` : lit et écrit `~/.gitconfig` (ou `$XDG_CONFIG_HOME/git/config`), valable pour ton utilisateur sur tous ses dépôts » | f3, f18 |
| « `--local` : lit et écrit le fichier `.git/config` à l'intérieur du dépôt courant » | f4, f18 |
| « La règle de priorité est simple : chaque niveau surcharge le précédent » | f5 |
| « Ainsi, `.git/config` (`--local`) écrase `~/.gitconfig` (`--global`), qui écrase lui-même `/etc/gitconfig` (`--system`) » | f5 |
| « Tu peux donc garder ton adresse personnelle en `--global` et fixer une adresse professionnelle en `--local` sur un projet précis » | f7 |
| « Pour voir tous les paramètres que Git trouve pour ton dépôt actuel, lance `git config --list` » | f11 |
| « Git retient toujours la dernière valeur affichée pour cette clé » | f12 |
| « Pour connaître directement la valeur active d'un seul paramètre, tape `git config <paramètre>` » | f13 |
| « Ajoute alors l'option `--show-origin` à `git config --list` ou à `git config <paramètre>` » | f14 |

## Corrections après relecture expert (`audits/relecture-1-expert.md`)

- **Bloquant** : sorties Git régénérées dans `/c/Users/Public/koffi-demo` (sans nom d'utilisateur personnel ni nom de machine) ; ligne finale `fatal: unable to auto-detect email address ...` coupée en extrait (`…`).
- **Majeurs** : ajout des faits `f19` (`init.defaultBranch main` dans `pro-git-setup`), `f20` (`%USERPROFILE%` / `C:\Users\$USER` dans `pro-git-setup`) et `f21` (sections `[section]` dans `git-config-doc`) ; suppression de `code --wait` non sourcé ; alignement du texte de l'Exemple 3 avec `git config --list --show-origin`.
- **Mineurs** : retrait du gras sur `dossier personnel`, retrait de `$XDG_CONFIG_HOME/git/config`, harmonisation sur `/etc/gitconfig`, raccourcissement des trois phrases de 21-22 mots, et correction de `site-kara/` en `site-karite/` dans le mini-exercice 2.
