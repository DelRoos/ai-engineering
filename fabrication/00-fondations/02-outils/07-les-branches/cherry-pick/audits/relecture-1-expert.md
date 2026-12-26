# Relecture expert (étape 8) — 0.2/cherry-pick — 25 décembre 2026

Relecteur : sous-agent `relecteur-expert`, sans le contexte de la rédaction. Rapport recopié tel quel.

Relecture expert (étape 8) de `cherry-pick`, 25 décembre 2026. 0 bloquant, 5 majeurs, des mineurs.

Contrôles : contenu.py --lecon : 0 bloquant, 0 alerte ; sources.py : 11 alertes fait-sans-renvoi (sorties datées, prix : rien à corriger) ; 1 870 mots (environ 130 de marge) ; SVG lisible à 600 px clair et 360 px sombre. Essais du relecteur (Git 2.54.0) : <dossier-temporaire>/releves/cherry-pick/expert/. Fidélité : les 26 lignes du tableau des faits disent ce que disent leurs citations ; « Do not use » → « déconseille » acceptable.

Majeurs
- [majeur] lecon.mdx:20 et 58 — Pourquoi le hash change : incomplet et contradictoire (l. 20 : la « date d'application » change, selon Pro Git ; l. 58 : « La ligne Date: montre la date du commit d'origine »). Preuve : avec dates d'auteur et de commit forcées à l'original, le hash diffère quand même (4f0dd77, parent b5087d4, contre ade9a07, parent 4d06259) : la raison principale est le parent. git-glossary (ligne 580) : « An object which contains the information about a particular revision, such as parents, committer, author, date ». Correction : le hash dépend aussi du commit parent, qui n'est plus le même, avec [^git-glossary] ; distinguer la date d'auteur (gardée, affichée par Date:) de la date de commit (nouvelle).
- [majeur] lecon.mdx:277 — La ligne Author: contredit le mini-exercice 1 : Aïcha tape les commandes sur son propre commit, or Git n'affiche Author: que si l'auteur diffère de la personne qui fait le cherry-pick (relevé fait avec l'identité de Koffi ; exemples 1 et 3 sans cette ligne). Correction : supprimer la phrase, ou faire faire le cherry-pick par Koffi et expliquer la condition d'affichage.
- [majeur] lecon.mdx:17 et 22 — Après un cherry-pick, `main..catalogue` liste encore le commit repris (relevé : main..dev listait encore c64cff1 après sa reprise). Le reprendre une seconde fois : « The previous cherry-pick is now empty, possibly due to conflict resolution. … use 'git cherry-pick --skip' ». Correction : la notation compare des commits, pas des changements ; une phrase ou un court Erreur sur le cherry-pick vide et --skip.
- [majeur] lecon.mdx:44-55, 81-95, 118-119, 213-219, 262-266 — Awa verra (HEAD -> main) dans git log, absent des sorties (relevés hors terminal ; avec script : `4d58fd3 (HEAD -> main) m`, `commit 4d58fd3… (HEAD -> main)`). La leçon branches montre ces décorations. Correction : refaire les relevés dans un terminal (règle commune 1). Même cause : ls (l. 54-55) sur une ligne dans un terminal.
- [majeur] lecon.mdx:28, 134 et 237 — « Dossier propre » (l. 28) et « --abort garde aussi les modifications locales de ton dossier de travail » (l. 134) se contredisent. Git 2.54 (relevé) : une modification non indexée dans un fichier que le commit ne touche pas → le cherry-pick passe ; une modification indexée, même sans rapport → refus (`error: your local changes would be overwritten by cherry-pick.` / `hint: commit your changes or stash them to proceed.` / `fatal: cherry-pick failed`). Correction : garder la règle prudente ; supprimer la phrase de la l. 134 ou expliquer que Git ne refuse que s'il risque d'écraser quelque chose ; citer la variante du message dans l'Erreur l. 225.

Mineurs
- [mineur] lecon.mdx:128 — -x après un conflit : écart confirmé (MERGE_MSG contient déjà « (cherry picked from commit …) », gardé après --continue ; la doc dit toujours « This is done only for cherry picks without conflicts »). Formulation : « au --continue, l'éditeur te montre le message : vérifie que la ligne y est et garde-la ».
- [mineur] lecon.mdx:106-112 — Pourquoi -x est inutile depuis une branche privée (le hash cité désigne un commit que les autres ne voient pas) ; relier à l'exemple 1 (pas de -x, catalogue est la branche de Koffi) ; dire pourquoi Koffi reprend d4b8699 (sur main, visible) et non b52c2a8. Une ou deux phrases.
- [mineur] lecon.mdx:160 et 182 — Lignes hint : avec Git 2.43 (Ubuntu 24.04), « Disable this message with "git config set …" » n'existe probablement pas (git config set date de 2.46) ; écrire « certaines lignes peuvent manquer ».
- [mineur] lecon.mdx:239 — git restore prix.md : ajouter « définitivement ».
- [mineur] lecon.mdx:209 — « Il ne doit pas remplacer une fusion ou un rebase » : avis d'Atlassian présenté comme règle ; attribuer.
- [mineur] lecon.mdx:293 — « retour à l'état d'avant la série » sans renvoi : ajouter [^git-cherry-pick-doc] (fait vérifié).
- [mineur] lecon.mdx:132 — « restent sur le dernier commit réussi » ambigu pour un seul commit : préciser que main n'a pas bougé.
- [mineur] lecon.mdx:28 — Verdict si git status ne montre que des fichiers non suivis (??).
- [mineur] lecon.mdx:17 — « que l'on atteint depuis » : ajouter « en remontant de commit en commit ».
- [mineur] lecon.mdx:195 — Les lignes « # Conflicts: » du message sont des commentaires ignorés.
- [mineur] lecon.mdx:211-219 — Doublon relevé dans un autre dépôt (hashes différents du fil rouge) : le dire ou refaire le relevé.
- [mineur] lecon.mdx:288 — « avant de taper les commandes de la question 1 ».
- [mineur] lecon.mdx:195, 301, 302 — Phrases de 21 à 23 mots : couper.
- [mineur] lecon.mdx:50, 87, 120 — Fuseau +0100 alors que Koffi est à Lomé (UTC+0) : une phrase sur la date et le fuseau qui varient selon la machine.
- [mineur] assets/cherry-pick-schema.svg — Étiquette main au-dessus du premier commit, catalogue loin de ses commits : les placer près du dernier commit de chaque branche.
- [mineur] lecon.mdx:313 et journal — Une seule définition (« Reprise du changement… » contre « Commande Git qui… »). Catégorie A et prononciation correctes.
- [mineur] sources.yaml (atlassian-cherry-pick) — Licence : la page n'affiche que « Copyright © 2026 Atlassian » (l. 1748) ; noter « Copyright Atlassian, licence non indiquée ; faits paraphrasés seulement ».

Tranché : -x et conflit (garder les deux versions, reformulées) ; Atlassian acceptable ; -x entre main et version-1 cohérent avec la doc ; ordre des commits repris juste (git cherry-pick B A crée deux puis un).
Non vérifié : -x après conflit et ligne Author: avec Git 2.43 ; hint avec 2.43 ; Ubuntu par défaut dans WSL ; licence des tutoriels Atlassian ; affichage de « hint: Waiting for your editor… » avec nano.
