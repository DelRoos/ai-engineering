---
id: "0.2"
titre: "Outils du développeur"
parcours: "00-fondations"
promesse: "Travailler comme un développeur : te déplacer dans le terminal, versionner ton code avec Git et le publier sur GitHub, avec un premier badge vert."
question_saut: "Tu utilises déjà Git et le terminal ?"
qcm: true
prerequis: ["0.1"]
statut: brouillon
version: 1
mise_a_jour: 2026-11-25
---

# Fiche du module 0.2 — Outils du développeur

## Extrait du programme

- **Contenu** : Terminal Linux, Git et GitHub (branches, pull requests), VS Code, Markdown
- **Exercice clé** : Forker le dépôt de la formation, y pousser ses exercices et obtenir un premier badge vert

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Se déplacer dans les dossiers et gérer des fichiers au terminal. | ex01 à ex05, ex10 à ex14, ex15 à ex18, qcm |
| O2 | Chercher dans des fichiers et enchaîner des commandes. | ex01 à ex05, ex06 à ex09, ex15 à ex18, qcm |
| O3 | Utiliser VS Code et écrire un README en Markdown. | ex19 à ex21, qcm |
| O4 | Enregistrer l'historique d'un projet avec Git et revenir en arrière. | ex22 à ex26, ex32 à ex34, qcm |
| O5 | Travailler sur une branche, fusionner et résoudre un conflit. | ex27 à ex31, qcm |
| O6 | Publier son code sur GitHub, ouvrir une pull request et lire le résultat de GitHub Actions. | ex35 à ex39, ex40 à ex42, exercice clé (ex43), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Le terminal | 5 |
| 2 | Traiter du texte au terminal | 4 |
| 3 | Le système Linux | 5 |
| 4 | Scripts shell | 4 |
| 5 | VS Code et Markdown | 3 |
| 6 | Git sur ton PC | 5 |
| 7 | Les branches | 5 |
| 8 | Enquêter avec Git | 3 |
| 9 | GitHub | 5 |
| 10 | Automatiser avec GitHub | 4 |

## Notions, dans l'ordre

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `se-reperer` | Se repérer : dossiers et chemins | O1 |
| 1 | `gerer-fichiers` | Créer, copier, déplacer et supprimer | O1 |
| 1 | `jokers` | Agir sur plusieurs fichiers : les jokers | O1 |
| 1 | `trouver-fichiers` | Retrouver un fichier : find | O1 |
| 1 | `lire-chercher` | Lire un fichier et chercher dedans avec grep | O2 |
| 1 | `redirections` | Envoyer la sortie dans un fichier : les redirections | O2 |
| 1 | `pipes` | Enchaîner des commandes avec | O2 |
| 2 | `compter-trier` | Compter et trier : wc, sort, uniq | O2 |
| 2 | `couper-colonnes` | Extraire des colonnes : cut | O2 |
| 2 | `sed` | Remplacer du texte : sed | O2 |
| 2 | `awk` | Calculer sur des colonnes : les bases d'awk | O2 |
| 2 | `tr-head-tail` | Transformer et parcourir : tr, head, tail | O2 |
| 2 | `jq` | Lire du JSON au terminal : jq | O2 |
| 3 | `droits` | Les droits sur les fichiers | O1 |
| 3 | `sudo-apt` | Installer des logiciels avec sudo et apt | O1 |
| 3 | `path` | Variables d'environnement et PATH | O1 |
| 3 | `alias-config` | Personnaliser ton terminal : alias et .bashrc | O1 |
| 3 | `processus` | Voir et arrêter un programme : les processus | O1 |
| 3 | `nano` | Modifier un fichier sans quitter le terminal : nano | O1 |
| 3 | `archives` | Télécharger et décompresser : curl, zip et tar | O1 |
| 4 | `script-shell` | Ton premier script shell | O2 |
| 4 | `variables-shell` | Variables et arguments dans un script | O2 |
| 4 | `conditions-shell` | Conditions et boucles en shell | O2 |
| 4 | `ssh-distant` | Travailler sur une machine distante : ssh | O1 |
| 4 | `fonctions-shell` | Des fonctions dans un script | O2 |
| 4 | `planifier-cron` | Lancer un script à heure fixe : cron | O1 |
| 5 | `vscode` | VS Code au quotidien : projet, terminal intégré, raccourcis | O3 |
| 5 | `vscode-extensions` | Les extensions et réglages utiles de VS Code | O3 |
| 5 | `vscode-git` | Git dans VS Code | O3 |
| 5 | `markdown` | Écrire en Markdown | O3 |
| 5 | `markdown-avance` | Markdown : tableaux, liens, images et code | O3 |
| 6 | `pourquoi-git` | Pourquoi versionner son code | O4 |
| 6 | `config-git` | Configurer Git | O4 |
| 6 | `premier-commit` | Ton premier dépôt : init, add, commit | O4 |
| 6 | `historique` | Lire l'historique : status, log, diff | O4 |
| 6 | `annuler` | Revenir en arrière sans rien casser | O4 |
| 6 | `reset` | Comprendre reset : soft, mixed, hard | O4 |
| 6 | `gitignore` | Ignorer des fichiers : .gitignore | O4 |
| 6 | `tags` | Marquer une version : les tags | O4 |
| 7 | `branches` | Travailler sur une branche | O5 |
| 7 | `fusionner` | Fusionner deux branches | O5 |
| 7 | `conflits` | Résoudre un conflit | O5 |
| 7 | `rebase` | Réécrire l'histoire proprement : rebase | O5 |
| 7 | `cherry-pick` | Récupérer un seul commit : cherry-pick | O5 |
| 7 | `stash` | Mettre ton travail de côté : git stash | O5 |
| 7 | `messages-commit` | Écrire de bons messages de commit | O5 |
| 7 | `workflows-branches` | Les façons de travailler avec des branches | O5 |
| 8 | `blame` | Qui a écrit cette ligne ? git blame | O4 |
| 8 | `bisect` | Trouver le commit qui a tout cassé : git bisect | O4 |
| 8 | `reflog` | Récupérer un travail perdu : reflog | O4 |
| 8 | `git-log-avance` | Fouiller l'historique : log, show et les filtres | O4 |
| 8 | `git-grep` | Chercher dans tout un dépôt : git grep | O4 |
| 9 | `compte-github` | Créer et sécuriser ton compte GitHub | O6 |
| 9 | `cle-ssh` | Se connecter à GitHub avec une clé SSH | O6 |
| 9 | `github` | Envoyer et récupérer ton travail : push et pull | O6 |
| 9 | `branches-distantes` | Les branches distantes | O6 |
| 9 | `fork-pr` | Fork et pull request | O6 |
| 9 | `revue-pr` | Relire une pull request sur GitHub | O6 |
| 9 | `upstream` | Garder ton fork à jour avec le dépôt d'origine | O6 |
| 9 | `issues` | Les issues : signaler et suivre un problème | O6 |
| 10 | `github-actions` | GitHub Actions et le badge vert | O6 |
| 10 | `github-pages` | Publier un site gratuit : GitHub Pages | O6 |
| 10 | `proteger-depot` | Protéger ton dépôt : branche protégée et secrets | O6 |
| 10 | `workflow-tests` | Lancer tes tests à chaque push avec GitHub Actions | O6 |
| 10 | `dependabot` | Tenir ses dépendances à jour : Dependabot | O6 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| chemin (path) | A | `se-reperer` |
| dossier courant | B | `se-reperer` |
| grep | A | `lire-chercher` |
| pipe | A | `pipes` |
| sudo, apt | A | `sudo-apt` |
| variable d'environnement, PATH | A | `path` |
| Markdown, README | A | `markdown` |
| commit, staging area | A | `premier-commit` |
| diff, log | A | `historique` |
| branche (branch) | B | `branches` |
| merge conflict (conflit) | A | `conflits` |
| remote, push, pull, clé SSH | A | `github` |
| fork, pull request, GitHub Actions, CI | A | `fork-pr` |
| joker (wildcard) | A | `jokers` |
| redirection, sortie standard (stdout) | A | `redirections` |
| droits (permissions), chmod | A | `droits` |
| processus, PID | A | `processus` |
| nano, éditeur | A | `nano` |
| archive, curl | A | `archives` |
| script shell, bash | A | `script-shell` |
| .gitignore | A | `gitignore` |
| merge, fusion | A | `fusionner` |
| stash | A | `stash` |
| message de commit | B | `messages-commit` |
| authentification à deux facteurs (2FA) | A | `compte-github` |
| clé SSH | A | `cle-ssh` |
| revue de code (code review) | A | `revue-pr` |
| upstream | A | `upstream` |
| issue | A | `issues` |
| workflow, badge | A | `github-actions` |

## Fil rouge et ancrage local

- **Situation** : Koffi et Aïcha, deux développeurs à Lomé, construisent ensemble le petit site d'une coopérative de karité de Kara. Le jour où Aïcha écrase par erreur le travail de Koffi, ils passent à Git.
- **Personnages** : Koffi et Aïcha (Lomé), la présidente de la coopérative, qui lit leur README.
- **Données utilisées** : un dossier de projet fourni (pages Markdown, petit script Python), moins de 100 Ko.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 0.2-ex01 à ex05 | Le terminal | O1, O2 | 1 | non |
| 0.2-ex06 à ex09 | Traiter du texte au terminal | O2 | 1 | non |
| 0.2-ex10 à ex14 | Le système Linux | O1 | 1 | non |
| 0.2-ex15 à ex18 | Scripts shell | O1, O2 | 2 | non |
| 0.2-ex19 à ex21 | VS Code et Markdown | O3 | 2 | non |
| 0.2-ex22 à ex26 | Git sur ton PC | O4 | 2 | non |
| 0.2-ex27 à ex31 | Les branches | O5 | 2–3 | non |
| 0.2-ex32 à ex34 | Enquêter avec Git | O4 | 2–3 | non |
| 0.2-ex35 à ex39 | GitHub | O6 | 2–3 | non |
| 0.2-ex40 à ex42 | Automatiser avec GitHub | O6 | 2–3 | non |
| 0.2-ex43 | Exercice clé : forker le dépôt, y pousser ses exercices et obtenir un premier badge vert | O6 | 3 | non |

## Ressources matérielles

- **RAM maximale** : moins de 200 Mo en plus de VS Code.
- **Téléchargements** : aucun en dehors de la formation.
- **Temps de calcul le plus long** : le passage de GitHub Actions, quelques minutes, sur les serveurs de GitHub.
- **Dépendances nouvelles** : aucune.
- **API payante** : aucune. Un compte GitHub gratuit est nécessaire pour le chapitre 2.

## Point de contrôle sécurité et éthique

- Ne jamais pousser un secret (mot de passe, clé) sur GitHub : fichier `.gitignore` et vérification de `check.py`, vus dans la notion `github`.
- La clé SSH privée ne quitte jamais le PC.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Pro Git, le livre](https://git-scm.com/book/fr/v2) | français | livre en ligne | CC BY-NC-SA 3.0 | Toute la théorie et la pratique de Git. |
| [Learn Git Branching](https://learngitbranching.js.org/?locale=fr_FR) | français | exercices interactifs | MIT | Comprendre les branches en jouant. |
| [The Linux Command Line](https://linuxcommand.org/tlcl.php) | anglais | livre en PDF | CC BY-NC-ND | Le livre de référence sur le terminal Linux. |
| [The Missing Semester](https://missing.csail.mit.edu/) | anglais | cours en vidéo | CC BY-NC-SA 4.0 | Le terminal, les scripts, Git et les outils du quotidien, par le MIT. |
| [GitHub Skills](https://skills.github.com/) | anglais | cours interactifs | gratuit | Des exercices guidés directement sur GitHub. |
| [Écrire sur GitHub (Markdown)](https://docs.github.com/fr/get-started/writing-on-github) | français | documentation | CC BY 4.0 | La syntaxe Markdown de GitHub. |

## Circuit

- [x] 1. Fiche validée par le mainteneur — date : 2026-12-25
- [x] 2. Solution et tests (passent sur solution, échouent sur starter) — date : 2026-12-26
- [x] 3. Cours — date : 2026-12-26
- [x] 4. Exercices (énoncés, indices, starters) — date : 2026-12-26
- [x] 5. QCM (valide contre le schéma) — date : 2026-12-26
- [x] 6. Grille — sans objet
- [x] 7. Relecture élève — date : 2026-12-26
- [x] 8. Relecture expert — date : 2026-12-27

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| 2026-12-25 | 8 (relecture expert, chapitre 7) | `fiche.md`, vocabulaire | « branche » classé A alors que `docs/glossaire.md` le classe B ; « merge » listé deux fois | « branche (branch) » passe en B ; « merge » ne reste que sur la ligne `fusionner` ; « conflit (merge conflict) » devient « merge conflict (conflit) », terme anglais d'abord comme les autres termes A (validé par le mainteneur) |
| 2026-12-25 | 8 (relecture expert, chapitre 7) | 8 leçons de `cours/07-les-branches.mdx` (`fabrication/…/07-les-branches/*/audits/relecture-1-expert.md`) | Erreurs factuelles (sens de `HEAD` pendant un rebase, décorations `(HEAD -> main)` absentes, sources GitHub traduites par IA, date de `main` par défaut) | Corrigées par les rédacteurs, contrôles relancés à 0 bloquant, 0 alerte |
| 2026-12-25 | 7 (relecture élève, chapitre 7) | `cours/07-les-branches.mdx` (`relecture-eleve-chapitre-7.md`) | 0 bloquant, 3 gênants, 12 mineurs ; 14/14 mini-exercices réussis | 14 points appliqués ; le point 15 (moins d'encadrés `Erreur`) refusé en partie : `consignes/chapitre.md` en demande 3 à 6 |
| 2026-12-26 | 2 et 4 (exercices, chapitre 7) | `exercices/27` à `31` | ex29 à 87,6 s (limite 30 s) ; mutants survivants dans ex27 (sous-dossier sans `.git`), ex28 (échec de `git commit`), ex31 ; fuite de solution dans un indice de ex29 | Scènes de ex29 construites une fois puis copiées (25 s) ; 3 tests ajoutés ; indice réécrit ; mutants restants équivalents (journaux `journal-ex27.md` à `journal-ex31.md`) |
| 2026-12-26 | 5 et 8 (QCM, chapitre 7) | `qcm/07-les-branches.yaml` (`audits/relecture-qcm-expert.md`) | 3 importants (q090, q091, q101), 7 mineurs, dont 8 scénarios trop proches des mini-exercices | Tout appliqué, 4 scénarios changés ; `qcm.py --valider` 0 bloquant, 0 alerte |
| 2026-12-26 | 8 (test visuel, chapitre 6) | `cours/06-git-sur-ton-pc.mdx`, leçon 6.1 | Défilement horizontal sur téléphone : empreinte de 40 caractères en code dans une phrase | La phrase renvoie à la ligne `commit` de la sortie ; `visuel.py` 0 bloquant |
| 2026-12-26 | 8 (relecture expert, chapitre 9) | 8 leçons de `cours/09-github.mdx` (`fabrication/…/09-github/*/audits/relecture-1-expert.md`) | 0 bloquant, 33 majeurs ; règle 23 écrite avec ed25519 de mémoire alors que la doc de GitHub donne `ecdsa -b 384` ; libellés de l'interface en gras (défaut 17) | Règles 21 et 23 corrigées ; tout appliqué dans les 8 leçons, contrôles à 0 bloquant |
| 2026-12-26 | 7 (relecture élève, chapitre 9) | `cours/09-github.mdx` (`relecture-eleve-chapitre-9.md`) | 0 bloquant, 10 gênants, 10 mineurs (voie KeePassXC sans étapes, exemple qui réglait l'adresse de Koffi, fusion et suppression de branche peu guidées) | Tout appliqué dans 7 leçons et le cadre ; ajout de « dépôt nu » au glossaire |
| 2026-12-26 | 5 et 8 (QCM, chapitre 9) | `qcm/09-github.yaml` (`audits/relecture-qcm-expert.md`) | 1 bloquant (q128 : le code 255 seul ne prouve pas un refus), 4 majeurs (sortie retouchée à la main en q134, q129 et q134 trop proches des leçons, q131 b), 8 mineurs | Tout appliqué, relevés neufs ; `qcm.py --valider` 0 bloquant, 0 alerte |
| 2026-12-26 | 8 (relecture expert du QCM, chapitre 9) | `cours/09-github.mdx`, leçon 9.3 | Avec un README coché, `git pull --no-rebase` échoue (`refusing to merge unrelated histories`) | `<Erreur>` relevé avec `--allow-unrelated-histories` (doc `git-pull` 2.53.0) ; Résumé du cadre nuancé |
| 2026-12-26 | 2 et 4 (exercices, chapitre 9) | `exercices/35` à `39` | `check.py --production` : 8,9 / 13,6 / 16,0 / 14,6 / 0,6 s ; mutants détectés 97 %, 71 % (alerte sur ex36), 88 %, 89 %, 92 % ; ex37 ne faisait jamais échouer Git (13/17 au premier passage) | Test ajouté dans ex37 ; autres survivants équivalents, notés dans `journal-ex35.md` à `journal-ex39.md` ; faux mutants `return None` de `outils/check.py` supprimés (ex39 : 100 %) |
| 2026-12-26 | 8 (relecture expert, chapitre 8) | 5 leçons de `cours/08-enqueter-avec-git.mdx` (`fabrication/…/08-enqueter-avec-git/*/audits/relecture-1-expert.md`) | 1 bloquant (blame : hash de 8 caractères tiré de la doc de Git 2.98), 17 importants : faits pris dans la doc générale de git-scm.com au lieu de la version de l'apprenante | Règle 17 : citer les pages versionnées (`/docs/<cmd>/2.53.0` ou la plus proche) ; corrigé dans les 5 leçons, contrôles à 0 bloquant |
| 2026-12-26 | 7 (relecture élève, chapitre 8) | `cours/08-enqueter-avec-git.mdx` (`relecture-eleve-chapitre-8.md`) | 0 bloquant, 1 gênant (hash du cours dans des blocs à taper), 11 mineurs ; 10/10 mini-exercices réussis | Tout appliqué ; encadrés `Erreur` du cadre ramenés de 6 à 4 ; définitions de « code de sortie » et « motif » revues dans le glossaire |
| 2026-12-26 | 5 et 8 (QCM, chapitre 8) | `qcm/08-enqueter-avec-git.yaml` (`audits/relecture-qcm-expert.md`) | 4 importants (q106, q112, q115, 5 scénarios trop proches des leçons), 5 mineurs | Tout appliqué ; `qcm.py --valider` 0 bloquant, 0 alerte |
| 2026-12-26 | 8 (relecture expert du QCM, chapitre 8) | `cours/06-git-sur-ton-pc.mdx`, leçon 6.1 | Le hash d'un commit présenté comme dépendant seulement des fichiers et du dépôt | Phrase ajoutée : il dépend aussi de l'auteur, de la date et du message (Pro Git, « Les objets de Git ») |
| 2026-12-26 | 2 et 4 (exercices, chapitre 8) | `exercices/32` à `34` | `check.py --production` : 5,3 / 12,7 / 8,3 s ; mutants détectés 97 %, 76 % (alerte sur ex33), 93 % | Survivants tous équivalents (`text=True` avec `encoding=`, `raise` doublés par un refus de Git), notés dans `journal-ex32.md` à `journal-ex34.md` |
| 2026-12-26 | 8 (relecture expert, chapitre 10) | 5 leçons de `cours/10-automatiser-avec-github.mdx` (`fabrication/…/10-automatiser-avec-github/*/audits/relecture-1-expert.md`) | 1 bloquant (10.5 : `requests` 2.32.4 présentée comme corrigée), 22 majeurs, 47 mineurs ; leçons 10.3 et 10.4 en désaccord sur les workflows et la règle de protection | Tout appliqué, sauf un refus partiel en 10.4 (nom du step « Vérifier le style » gardé) ; contrôles à 0 bloquant |
| 2026-12-26 | 7 (relecture élève, chapitre 10) | `cours/10-automatiser-avec-github.mdx` (`relecture-eleve-chapitre-10.md`) | 0 bloquant, 4 gênants, 9 mineurs ; 6 mini-exercices réussis sur 6 notés, 4 non notés (solution vue par erreur) | Tout appliqué ; « CI » ajouté au glossaire |
| 2026-12-26 | 8 (test visuel, chapitre 10) | `cours/10-automatiser-avec-github.mdx` | 2 défilements horizontaux sur téléphone (tableau du cadre, longues adresses de 10.2) | Tableau changé en liste, adresses en blocs `text` ; `visuel.py` 0 bloquant, 0 alerte |
| 2026-12-26 | 5 et 8 (QCM, chapitre 10) | `qcm/10-automatiser-avec-github.yaml` (`audits/relecture-qcm-expert.md`) | 0 bloquant, 4 majeurs (q148 d, q156, q159, q163), 6 mineurs | Tout appliqué, preuves revues après les corrections d'Awa ; `qcm.py --valider` 0 bloquant, 0 alerte |
| 2026-12-26 | 2 et 4 (exercices, chapitre 10) | `exercices/40` à `43` | `check.py --production` : 1,1 / 1,3 / 1,0 / 11,2 s ; mutants détectés 100 %, 100 %, 97 %, 95 % | 3 survivants équivalents, notés dans `journal-ex42.md` et `journal-ex43.md` ; rien n'a été essayé sur GitHub |
| 2026-12-26 | outil | `outils/contenu.py` | Une image montrée dans du code (badge) comptée comme une image du cours | Le code est ignoré (accord du mainteneur) ; test `outils/tests/test_contenu.py` |
| 2026-12-26 | 2 et 4 (exercice 33) | `exercices/33-trouver-le-commit-fautif` | Rouge sur GitHub : depuis Git 2.55, `git bisect run` écrit « is the first 'bad' commit » | Solution, énoncé et indices acceptent les deux formes ; 11 tests au vert avec chacune |
| 2026-12-27 | 8 (QCM, chapitres 1 et 2) | `qcm/01` et `qcm/02` (`audits/relecture-qcm-expert.md` de chaque chapitre) | 0 bloquant ; presque toutes les questions reprises des leçons ; au chapitre 2, bonne réponse toujours la plus courte ; message de `find` faux dans la leçon 1 | 26 questions remplacées ; leçon corrigée d'après le code source de findutils 4.10.0 |
| 2026-12-27 | 8 (QCM, chapitres 3 et 4) | `qcm/03` et `qcm/04` (`audits/relecture-qcm-expert.md` de chaque chapitre) | 2 bloquants (q030 a, q054 b), 11 majeurs ; phrases fausses sur `cron` et `scp` dans la leçon 4 | Tout appliqué, sauf deux textes de q054 remplacés car défendables ou hors sujet ; leçon corrigée |
| 2026-12-27 | 8 (QCM, chapitres 5 et 6) | `qcm/05` et `qcm/06` (`audits/relecture-qcm-expert.md` de chaque chapitre) | 2 bloquants (q067, q082 : réponses marquées fausses), 9 majeurs ; la leçon 5 et l'exercice 21 disaient qu'un tableau sans ligne vide ne s'affiche pas | Tout appliqué ; leçon, cadre et énoncé 21 corrigés d'après la spécification GFM |
| 2026-12-27 | 2 et 4 (exercices 24, 26, 33) | `tests/`, `ENONCE.md` de 24 et 26 | Versions fausses non repérées : valeurs vides ou `None`, fichier supprimé du disque, revert avec un autre fichier modifié, script absent | Tests ajoutés, énoncés précisés ; versions fausses détectées : 95 % (24), 95 % (26), 88 % (33) ; les restantes ne changent rien au comportement testable |
| 2026-12-27 | 8 (test visuel, module entier) | leçons 2.2, 2.6, 3.3, 3.7 et 4.6 ; leçon 5.4 | Défilement horizontal sur téléphone (longs textes de code dans une phrase) ; en 5.4, le sommaire de la plateforme prend un titre écrit dans un bloc de code pour un vrai titre (`plateforme/src/lib/content.ts`) | Textes longs mis en blocs de code ; le défaut de la plateforme attend l'accord du mainteneur |

## Points à vérifier

- Réglé (26/12/2026) : les exercices de terminal et de Git se testent sur des dossiers temporaires et des dépôts nus locaux, sans réseau.
- Réglé en partie (26/12/2026) : `0.2-ex43` vérifie hors ligne le workflow, l'adresse du badge et l'état du clone. La couleur du badge se contrôle par l'apprenant, avec une liste à cocher.
- À faire : essayer `0.2-ex43` en entier sur un vrai compte GitHub (fork, activation d'Actions, badge).
- Réglé (27/12/2026) : licences lues à la source, CC BY-NC-SA 3.0 pour Pro Git et CC BY-NC-SA 4.0 pour The Missing Semester.
- TODO(vérifier) : compléter le vocabulaire des notions ajoutées par la seconde passe d'audit (25/11/2026), en vérifiant chaque terme dans docs/glossaire.md.
