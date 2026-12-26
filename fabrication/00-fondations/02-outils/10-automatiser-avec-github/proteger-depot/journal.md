# Journal de fabrication — `0.2/proteger-depot`

## Recherche — 2026-12-26

### Décisions
- Recherches (WebSearch) en anglais : push protection en ligne de commande ; approbation de sa propre pull request et contrôles exigés. En français : protéger `main` et secrets d'Actions. La recherche en français ne donne que la version traduite de docs.github.com, interdite comme source (règle 18).
- 16 pages de `docs.github.com/en/…` citées, toutes lues le 2026-12-26 (texte dans `fabrication/pages/`). Licence CC BY 4.0, vérifiée dans le fichier `LICENSE` de `github/docs` (page en cache du 2026-12-25).
- « On ne peut pas approuver sa propre pull request » est sourcé (f26) : aucun `TODO(vérifier)` nécessaire.

### Écarté
- « Pull request reviews », « Push protection from the command line » (concepts) et « Managing push protection for users » : lues, redondantes.
- « Approving a pull request with required reviews » : la phrase utile est déjà dans la page citée par la leçon 9.6.
- La discussion de la communauté GitHub sur l'approbation : forum, non retenu.

### Doutes
- Aucune page lue ne donne le message exact d'un push direct refusé parce qu'il manque une pull request. La leçon montre l'exemple de la doc pour un contrôle en échec (f23, f24), le présente ainsi, et dit que la seconde ligne change.

## Plan — 2026-12-26

### Décisions
- Deux sujets proches dans une seule leçon, comme demandé : le lien est « des garde-fous qui ne dépendent pas de ta mémoire ». La longueur ne déborde pas.
- Fil rouge : fusion d'une PR rouge (règles communes du chapitre) et clé d'un service de SMS.
- L'exemple 2 se teste en local sans compte : le script lit `SMS_API_KEY` dans l'environnement, comme sur GitHub.

### Écarté
- Tests Python (10.4), bases du YAML et des workflows (10.1), `permissions:` (10.4), secrets d'environnement et d'organisation, code owners, commits signés, merge queue.
- `git rebase -i` pour retirer un secret d'un ancien commit (méthode de la doc) : non enseigné. Remplacé par `git reset --soft HEAD~n`, déjà vu au chapitre 6 et relevé. `git reset --soft origin/main` a été écarté : si `origin/main` a avancé, le nouveau commit annulerait le travail des autres.

### Doutes
- Le nom du job de la leçon 10.1 n'était pas connu pendant la rédaction (leçon écrite en même temps). La leçon dit « le nom du job » sans le citer.

## Rédaction — 2026-12-26

### Décisions
- Relevés du 26 décembre 2026, Git 2.54.0 sous macOS, pseudo-terminal (`script -q /dev/null`), `LANG=C`, `TZ=Africa/Lome`, dossier temporaire hors du dépôt. Script : `audits/releves/scripts/releve.sh` ; transcription : `audits/releves/releve.txt`. Le dossier personnel du relevé est remplacé par `/home/awa`, le dossier temporaire par `<dossier-temporaire>`.
- Rien n'est poussé sur GitHub. Le « GitHub » est un dépôt nu local. Un hook `pre-receive` y joue le refus : ses lignes (`refus local simulé`, `pre-receive hook declined`) ne sont pas celles de GitHub, donc la leçon ne les montre pas. Elle montre les deux lignes de la doc.
- La réparation (`git switch -c`, `git push -u`, fusion avec un merge commit, `git switch main`, `git pull` en fast-forward) est relevée de bout en bout.
- `git commit --amend --all` et `git reset --soft HEAD~2` relevés avec une fausse valeur ; `git log -S` ne la retrouve plus dans les commits à pousser. `--no-edit` est ajouté dans le relevé seulement ; chez Awa, nano s'ouvre comme au chapitre 7.
- YAML : chaque bloc de la leçon est chargé par PyYAML 6.0.2 et sa structure vérifiée (`scripts/verifie_yaml.py`, résultat `yaml.txt`). `on:` y est lu `True` (règle 32), sans effet pour GitHub.
- Valeur d'exemple : `valeur-secrete-exemple`, qui n'imite aucune vraie clé.
- « garde-fou » est un mot courant, écrit sans gras.
- Outil ouvert : quelques lignes de `outils/contenu.py`, pour refaire le compte des mots. Conclusion : la leçon tient dans la limite ; rien n'a été changé pour le détecteur.

### Écarté
- Une capture ou un journal d'exécution de GitHub Actions (règle 31).
- Dire qu'une valeur de secret n'est plus relisible après sa création : aucune page lue ne le dit.

### Doutes
- « Require approvals » : la doc la dit facultative, sans dire si la page la coche d'avance. Le tableau dit seulement « décoché ».
- « Pour contrôler une PR venue d'un fork, il faut `pull_request` » : déduction de « Events that trigger workflows » (GitHub envoie l'événement `pull_request` au dépôt de base, et les workflows ne tournent pas par défaut dans un fork). Écrit sans renvoi. À confirmer avec la leçon 10.4.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Sans réglage de plus, une collaboratrice peut fusionner à tout moment » | f1 |
| « GitHub y refuse certaines actions tant que tes conditions… » | f2 |
| « Même une personne autorisée à pousser doit alors passer par une pull request » | f4 |
| « GitHub appelle status check un contrôle attaché à un commit… » | f19 |
| « Chaque job… qui porte le nom du job » | f20 |
| « Le compte gratuit permet de protéger une branche d'un dépôt public » | f3 |
| « GitHub ne propose un contrôle que s'il a réussi… sept derniers jours » | f21 |
| « Dans la partie « Code, planning, and automation »… » | f10, f11 |
| Tableau de l'exemple 1 | f7, f12, f13, f14, f15, f16 |
| « Par défaut, la règle ne s'applique pas aux personnes qui ont les droits d'administration » | f5, f6 |
| « Koffi, propriétaire, a tous les droits sur son dépôt » | f25 |
| « Voici le message que donne sa documentation… » | f22, f23, f24 |
| « La seconde donne la raison ; elle change… » | déduction, sans renvoi |
| « Rien n'est perdu… fast-forward » | relevé du 26 décembre 2026 |
| « Elle exige que ta branche contienne le dernier `main` » | f8 |
| « Pour contrôler une pull request venue d'un fork… » | déduction, sans renvoi (voir Doutes) |
| « l'auteur d'une pull request ne peut pas approuver la sienne » | f26 |
| « « Edit » la modifie et « Delete » la supprime » | f17, f18 |
| « GitHub propose aussi les rulesets… » | f27 |
| « La valeur est chiffrée… » ; « Un workflow ne la lit que si… » | f28, f29 |
| « Dans la partie « Security and quality »… » | f32, f33, f34 |
| « Le nom accepte des lettres sans accent… » | f37, f38, f39 |
| « `env:`… crée des variables d'environnement pour cette étape » | f40 |
| « `checkout@v7` : version relevée le 26 décembre 2026 » | règle commune 27 |
| « Si le secret n'existe pas… un texte vide » | f35 |
| « GitHub masque aussi les secrets… pas garantie » | f30, f31 |
| « Une collaboratrice qui a le droit d'écriture a accès à tous les secrets » | f41 |
| « quand un workflow est déclenché depuis un fork… » | f36 |
| « Sinon, un inconnu pourrait ouvrir une pull request qui les affiche » | déduction, sans renvoi |
| « La push protection examine ton push et le bloque… » ; « active par défaut… dépôts publics » | f42, f43 (f44 confirme) |
| « Un mot de passe que tu as inventé peut passer » | déduction de f45 et f46, sans renvoi |
| « Retire le secret de tous les commits » ; `git commit --amend --all` | f47, f48 |
| « `git reset --soft HEAD~2` défait deux commits et garde tes fichiers » | leçon `reset` (chapitre 6) et relevé |
| « Une clé arrivée sur un dépôt public est compromise… quelques minutes… révoque » | f49, f50, f51, f52 |
| « Deux jobs du même nom peuvent bloquer tes pull requests » | f9 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| branche protégée (la) | B | *protected branch* | Branche sur laquelle GitHub refuse un push ou une fusion tant que les conditions choisies (pull request, contrôle vert…) ne sont pas remplies | « pro-tèk-tid brannch » | 0.2 |
| push protection (la) | A | — | Protection de GitHub qui bloque un push quand elle y reconnaît un secret ; active par défaut pour les dépôts publics | « pouch pro-tèk-cheune » | 0.2 |
| status check (le) | A | contrôle, *check* | Résultat d'un contrôle automatique (job de GitHub Actions, par exemple) attaché à un commit ; on peut l'exiger avant une fusion | « sta-teuss tchèk » | 0.2 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant : `brouillons/v1.mdx`. Toutes les corrections sont appliquées ; aucune n'est refusée.

- **M1** : nouvelle `<Erreur>` « Ma pull request attend un contrôle qui n'arrive jamais » (job renommé ou supprimé, puis « Edit » et « Save changes »). Annoncée comme une déduction : la doc ne décrit que le cas d'un contrôle jamais lancé (f58). Cas des forks déplacé ici, avec renvoi à 10.4. La fin dit que les tests « s'ajoutent », et que le job `tests` pourra être exigé aussi. Le job `verifier` est nommé.
- **M2** : la règle se crée dans `kara-github-actions` (leçon 10.1). Le bloc de départ est supprimé ; l'exemple 2 se fait en local dans `~/kara-proteger-depot`. Dérogation à la règle commune 3, décidée par l'intégrateur. La leçon dit ce qui se fait sans compte. Relevé refait avec ces noms.
- **M3** : réduit au dernier commit. Cas du `.env` avec `git rm --cached`, vérification par `git show` avant le push, essayé aussi sur un dépôt d'un seul commit. `git reset --soft HEAD~2` retiré : si la clé est aussi plus ancienne (ligne `-` dans `git show`, relevé), on repart de `origin/main` sur une branche propre. Ce chemin marche aussi avec une fusion dans l'intervalle. Le push de cette branche nomme `-u origin envoi-propre`, car `git switch -c … origin/main` lui donne `origin/main` comme branche amont (relevé). La révocation passe avant la recette.
- **M4** : « Vérifie qu'elle est décochée ; sinon, décoche-la », dans le tableau et dans le texte. L'état de départ de la case reste non sourcé.
- **M5** : `branches: [main]` dans `avertir.yml`, expliqué (f59) ; relevé YAML refait. Le mini-exercice 2 garde `on: push` : il envoie une liste de prix, pas un message à une personne, et les deux défauts demandés sont ailleurs.
- **m1** « Save changes » (f55). **m2** raison probable chez Koffi. **m3** f53 et second renvoi. **m4** « Pour être exigé, un contrôle doit avoir réussi ». **m5** dépôt privé (f54). **m6** squash et rebase à éviter ici. **m7** case cochée par défaut (f56), se placer sur sa branche. **m8** fausse valeur seulement. **m9** historique laissé tel quel, pas de `--force` (f57). **m10** titre « workflow rouge ».
- `env:` : explication gardée, la leçon 10.1 ne la donne pas.
- Coupes : l'image du magasin, la version de `checkout` (déjà datée en 10.1) et des redites.
- Lignes de la table des affirmations remplacées : « GitHub ne propose un contrôle… » devient « Pour être exigé, un contrôle doit avoir réussi… » (f21) ; « `git reset --soft HEAD~2`… » et « `checkout@v7`… » n'existent plus.

## Accord avec les leçons 10.1 et 10.4 — 2026-12-26

Version d'avant : `brouillons/v2.mdx`. Demandes de l'intégrateur, toutes appliquées.

- Ouverture : le rouge vient de `index.md` renommé, ce que contrôle `verifier-site.yml` (10.1). Le total faux est laissé à 10.4.
- PR venue d'un fork : la phrase annonce que 10.4 fait ajouter `pull_request:` aussi dans `verifier-site.yml`, le workflow du contrôle exigé ici.
- « step » remplace « étape » pour un élément d'un job (trois endroits, et le plan). Dans la table des affirmations, « `env:`… pour cette étape » se lit « pour ce step » (f40).

## Corrections (relecture élève, Awa) — 2026-12-26

Version d'avant : `brouillons/v3.mdx`. Rapport : `../relecture-eleve-chapitre-10.md`. Rien n'est refusé.

- **Gênant 2** : `cd ~/kara-github-actions` et `git switch main` en tête du bloc de l'exemple 1. Relevé refait ; les sorties montrées ne changent pas.
- **Gênant 4** : `run: |` expliqué à la fin de l'exemple 2 (f60), avant le mini-exercice 2.
- **Mineur 2** : `[main]` (liste sur une ligne ; PyYAML lit bien `['main']`, voir `yaml.txt`) et `${{ }}` expliqués à leur première apparition. Les clés vides `push:` et `pull_request:` relèvent de 10.4 : ici, `push:` n'est jamais vide.
- **Mineur 4** : « Require branches to be up to date before merging » entre dans le tableau, cochée. Le paragraphe qui suit dit pourquoi (f8, et la ligne « Loose » de la même page) et que faire si la branche est en retard.
- **Mineur 5** : seul Koffi modifie `verifier-site.yml` ; Awa n'a rien à changer, et la raison est donnée (déduction : ses branches ne viennent pas d'un fork).
- **Mineur 6** : `avertir.yml` se lit sans être créé. L'emplacement de `avertir.sh` dans un vrai projet est donné.
- **Mineurs 7 et 8** : ils visent 10.4 et 10.5. **Mineur 9** : il vise l'ouverture du chapitre et la leçon 10.1. Rien à faire ici.
- Coupes de redites pour rester sous 2 000 mots.
