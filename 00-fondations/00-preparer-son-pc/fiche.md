---
id: "0.0"
titre: "Préparer son PC"
parcours: "00-fondations"
promesse: "Installer tout ce qu'il faut pour suivre la formation sur ton PC, gratuitement, et vérifier que tout marche avant d'écrire ta première ligne de code."
question_saut: "Ton PC est déjà prêt ?"
qcm: false
prerequis: []
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Fiche du module 0.0 — Préparer son PC

## Extrait du programme

- **Contenu** : Installer Python, Git et VS Code (avec WSL sous Windows), cloner le dépôt de la formation, vérifier que tout fonctionne
- **Exercice clé** : lancer le diagnostic local sans programmer, vérifier les outils et interpréter le résultat

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Vérifier que son PC a la mémoire, le disque et le système nécessaires. | exercice clé (ex01) |
| O2 | Ouvrir un terminal et y lancer une commande. | exercice clé (ex01) |
| O3 | Installer Python, Git et VS Code, avec WSL et Ubuntu sous Windows. | exercice clé (ex01) |
| O4 | Cloner le dépôt de la formation et installer ses outils dans un environnement virtuel. | exercice clé (ex01) |
| O5 | Lancer la vérification de son installation et lire son résultat. | exercice clé (ex01) |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Ton PC est-il prêt ? | 0 |
| 2 | Te repérer dans ton PC et ton terminal | 0 |
| 3 | Installer tes outils | 0 |
| 4 | Récupérer la formation | 0 |
| 5 | Sauvegarder et vérifier | 1 |

## Notions, dans l'ordre

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `pc-pret` | Vérifier que ton PC est prêt | O1 |
| 1 | `pc-pas-pret` | Si ton PC n'est pas prêt : sauvegarder, libérer le disque, mettre Windows à jour | O1 |
| 1 | `passer-64-bits` | Préparer le passage de Windows 32 bits à 64 bits sans rien perdre | O1 |
| 1 | `installer-64-bits` | Installer Windows 64 bits et tout remettre en place | O1 |
| 1 | `autres-cas` | Sur Mac, sous Linux, ou avec peu de RAM ou de cœurs : que faire | O1 |
| 2 | `fichiers-dossiers` | Fichiers, dossiers et extensions : s'y retrouver dans ton PC | O1 |
| 2 | `a-quoi-sert` | Python, Git, VS Code : à quoi sert chaque outil | O3 |
| 2 | `terminal` | Ouvrir un terminal et taper ta première commande | O2 |
| 2 | `naviguer` | Te déplacer dans tes dossiers avec `pwd`, `ls` et `cd` | O2 |
| 2 | `terminal-bases` | Copier, coller et retrouver une commande dans le terminal | O2 |
| 3 | `mettre-a-jour-systeme` | Mettre à jour ton système avant d'installer | O3 |
| 3 | `wsl` | Sous Windows : installer WSL et Ubuntu | O3 |
| 3 | `installer-python` | Installer Python | O3 |
| 3 | `installer-git` | Installer Git et te présenter à lui | O3 |
| 3 | `installer-vscode` | Installer VS Code et ses extensions | O3 |
| 4 | `cloner-depot` | Cloner le dépôt de la formation | O4 |
| 4 | `ouvrir-depot` | Ouvrir la formation dans VS Code et t'y repérer : cours, exercices, `solution/` | O4 |
| 4 | `installer-outils` | Installer les outils de la formation dans un environnement virtuel | O4 |
| 4 | `mettre-a-jour` | Mettre à jour la formation avec git pull | O4 |
| 4 | `hors-ligne` | Économiser tes données : tout télécharger une fois, travailler hors ligne | O4 |
| 5 | `sauvegarder` | Sauvegarder ton travail en dehors de ton PC | O4 |
| 5 | `verification` | Lancer la vérification finale | O5 |
| 5 | `lire-erreur` | Lire un message d'erreur : où regarder, quoi chercher | O5 |
| 5 | `depanner` | Quand une installation échoue : trouver de l'aide | O5 |
| 5 | `securite` | Garder ton PC sûr : sources officielles, `sudo`, commandes copiées en ligne | O3 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| terminal | B | `terminal` |
| commande | B | `terminal` |
| `pwd`, `ls`, `cd`, chemin (path) | A | `naviguer` |
| WSL (Windows Subsystem for Linux) | A | `wsl` |
| distribution Linux | B | `wsl` |
| version | B | `installer-python` |
| Git | A | `installer-git` |
| VS Code, extension | A | `installer-vscode` |
| dépôt (repository) | B | `cloner-depot` |
| cloner (clone) | B | `cloner-depot` |
| environnement virtuel (venv) | A | `cloner-depot` |
| forfait de données, hors ligne (offline) | A | `hors-ligne` |
| mise à jour (update), git pull | A | `mettre-a-jour` |
| message d'erreur (error message) | A | `lire-erreur` |
| `sudo`, site officiel | A | `securite` |

## Fil rouge et ancrage local

- **Situation** : Moussa, étudiant à Bamako, installe la formation sur un PC portable d'occasion de 8 Go, avec un forfait de données mobiles limité. Chaque téléchargement compte : tu sais à l'avance combien pèse chaque outil.
- **Personnages** : Moussa (Bamako), et Awa, la persona apprenante (AGENTS.md § 3), qui découvre le terminal.
- **Données utilisées** : aucune. Les tailles de téléchargement de chaque outil sont indiquées dans le cours.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 0.0-ex01 | Exercice clé : la vérification guidée sans programmation (matériel, Python, Git, VS Code, dépôt, outils) | O1 à O5 | 1 | non |

## Ressources matérielles

- **RAM maximale** : 8 Go pour la formation ; 4 Go suffisent pour les étapes 0 et 1 (sous Windows aussi, en fermant les autres programmes). Sous Windows, 8 Go conseillés dès maintenant : WSL et VS Code tournent ensemble.
- **Téléchargements** : environ 1,6 Go sous Windows (WSL 368 Mo, Ubuntu 418 Mo, apt update/upgrade 172 Mo, `python3-venv` 2,6 Mo, VS Code 289 Mo, serveur VS Code 245 Mo, extensions ~75 Mo ; relevé les 1er et 2 décembre 2026), environ 700 Mo sur Mac (Python 3.14.10 76 Mo, VS Code 585 Mo, plus Xcode Command Line Tools non mesurés) ou environ 300 Mo sous Ubuntu natif (VS Code 294 Mo, plus mises à jour).
- **Temps de calcul le plus long** : l'installation de WSL et d'Ubuntu, 10 à 30 minutes selon la connexion.
- **Dépendances nouvelles** : Python, Git, VS Code, puis `requirements.txt` de la formation (pytest, ruff, PyYAML).
- **API payante** : aucune.

## Point de contrôle sécurité et éthique

- Télécharger chaque outil depuis son site officiel uniquement, jamais depuis un site miroir ou un lien reçu par message.
- Ne jamais copier une commande trouvée en ligne sans la comprendre, surtout avec `sudo`.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Installer WSL (Microsoft Learn)](https://learn.microsoft.com/fr-fr/windows/wsl/install) | français | documentation | accès libre | La procédure officielle pour installer Linux sous Windows. |
| [Utiliser Python sous Windows](https://docs.python.org/fr/3/using/windows.html) | français | documentation | PSF | Les options d'installation de Python, expliquées par ses auteurs. |
| [Installer Git (Pro Git)](https://git-scm.com/book/fr/v2/D%C3%A9marrage-rapide-Installation-de-Git) | français | livre en ligne | CC BY-NC-SA 3.0 | L'installation de Git sur chaque système. |
| [Python dans VS Code](https://code.visualstudio.com/docs/python/python-tutorial) | anglais | documentation | accès libre | Configurer VS Code pour Python pas à pas. |
| [VS Code et WSL](https://code.visualstudio.com/docs/remote/wsl-tutorial) | anglais | documentation | accès libre | Ouvrir un projet Linux depuis VS Code sous Windows. |

## Circuit

- [x] 1. Fiche validée par le mainteneur — date : 2026-11-30
- [x] 2. Solution et tests (passent sur solution, échouent sur starter) — date : 2026-12-03
- [x] 3. Cours — date : 2026-12-03
- [x] 4. Exercices (énoncés, indices, starters) — date : 2026-12-03
- [x] 5. QCM — sans objet (module sans QCM : la vérification suffit)
- [x] 6. Grille — sans objet
- [x] 7. Relecture élève — date : 2026-12-03
- [x] 8. Relecture expert — date : 2026-12-03

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| 2026-11-26 | 7-8 (leçon `pc-pas-pret`) | notions, ligne `pc-pas-pret` | 1 038 mots pour 800 ; le passage en 64 bits demande une vraie procédure | Notion coupée en deux (`pc-pas-pret`, `passer-64-bits`), décision du mainteneur |
| 2026-11-26 | 7-8 (leçon `pc-pas-pret`, v4) | notions, ligne `pc-pas-pret` | 800 mots tenus au prix d'un style télégraphique (Windows, ESU, Windows 11, Mac, Linux, RAM, cœurs) | Mac, Linux, RAM et cœurs sortent dans la notion `autres-cas` ; `pc-pas-pret` ne traite plus que Windows, décision du mainteneur |
| 2026-11-26 | 7-8 (leçon `passer-64-bits`) | notions, ligne `passer-64-bits` | une réinstallation complète ne tient pas en 800 mots au niveau B1 (texte télégraphique) | Notion coupée en deux (`passer-64-bits` : préparer ; `installer-64-bits` : installer et restaurer), décision du mainteneur |
| 2026-11-26 | 7-8 (leçon `installer-64-bits`, relecture 2) | notions, ligne `installer-64-bits` | 2 bloquants et style télégraphique à 753 mots : l'installation et la remise en état ne tiennent pas ensemble | Notion coupée en deux (`installer-64-bits` : jusqu'au premier bureau ; `remettre-en-etat` : pilote, activation, mises à jour, vérification 64 bits, fichiers), décision du mainteneur |
| 2026-11-28 | 7-8 (leçon `installer-64-bits`) | notions, ligne `remettre-en-etat` | la longueur d'une leçon passe à 1 200 à 2 000 mots : la coupe faite pour tenir 800 mots n'a plus lieu d'être, et le chapitre 1 dépassait 8 notions | `remettre-en-etat` refusionnée dans `installer-64-bits`, décision du mainteneur (refusion des coupes du 26 novembre) |
| 2026-11-28 | 1 (fiche) | chapitres, notions | la plateforme refuse plus de 8 notions par chapitre (le chapitre 1 en avait 9) ; le guide demande 3 à 6 notions par chapitre et des leçons de 1 200 à 2 000 mots | 5 chapitres au lieu de 3 ; `autres-cas` refusionnée dans `pc-pas-pret` ; identifiants et objectifs inchangés, décision du mainteneur |
| 2026-11-30 | 1 (fiche) | notions, ligne `autres-cas` | la limite par chapitre passe à 8 notions : la fusion de `autres-cas` dans `pc-pas-pret` n'est plus nécessaire | `autres-cas` reste une notion à part (chapitre 1 : 5 notions), décision du mainteneur |
| 2026-11-30 | 1 (fiche) | notions, chapitres 2, 4 et 5 | `contenu.py` exige 5 à 8 notions par chapitre ; les chapitres 2, 4 et 5 en avaient 4, 4 et 3 | 4 notions ajoutées : `naviguer` (ch. 2), `ouvrir-depot` (ch. 4), `lire-erreur` et `securite` (ch. 5) ; objectifs et exercice clé inchangés, décision du mainteneur |
| 2026-11-30 | 7-8 (chapitre 1) | `cours/01-ton-pc-est-il-pret.mdx` | 5 leçons réécrites au format fourni (1 500 à 2 000 mots, schéma) ; relectures expert (8 à 11 majeurs par leçon) et Awa (5 bloquants) | Corrections appliquées ; 7 `TODO(vérifier)` et 10 points ouverts listés pour le mainteneur (`ai-engineer-fabrication/…/relecture-eleve-chapitre-1.md`) |
| 2026-11-30 | 7-8 (chapitre 2) | `cours/02-te-reperer-dans-ton-pc-et-ton-terminal.mdx` | 5 leçons rédigées par Claude (1 600 à 2 000 mots, schéma), pratique sous Windows dans PowerShell 5.1 (décision du mainteneur) ; relectures expert (3 bloquants et 26 majeurs en tout) et Awa (1 bloquant conditionnel, 9 gênants) | Corrections appliquées ; 4 `TODO(vérifier)` et points ouverts listés pour le mainteneur (`ai-engineer-fabrication/…/relecture-eleve-chapitre-2.md`) |
| 2026-12-02 | 7-8 (chapitre 3) | `cours/03-installer-tes-outils.mdx` | 5 leçons rédigées (1 600 à 2 000 mots, schéma), relevés réels des 1er et 2 décembre 2026 (extensions VS Code : 2,6 Mo WSL, 72 Mo / 265 Mo Python) ; relectures expert (`installer-vscode` : 0 bloquant, 4 majeurs, 3 mineurs) et Awa (0 bloquant, 5 gênants, 12 confort) | Corrections appliquées, chapitre assemblé ; reste à trancher les écarts (pas de `python3-pip`, Python 3.14 sur Mac) et valider sur la plateforme |
| 2026-12-03 | 7-8 (chapitre 4) | `cours/04-recuperer-la-formation.mdx` | 5 leçons rédigées (1 200 à 1 600 mots, schéma), relevés réels du 3 décembre 2026 (`git clone` 4,2 Mo, `.venv` 55 Mo, cache pip 21 Mo, `pip wheel` + `--no-index`) ; relectures expert (1 bloquant sur `--ff-only`) et Awa (1 bloquant sur `pip download` + `PyYAML` `.tar.gz`, 4 gênants, 5 confort) | Passage à `pip wheel` testé hors ligne dans WSL, corrections appliquées, `cloner` et `git pull` ajoutés au glossaire, chapitre assemblé (`contenu.py` et `visuel.py` à 0 bloquant) |
| 2026-12-03 | 7-8 (chapitre 5) | `cours/05-sauvegarder-et-verifier.mdx` | 5 leçons rédigées (1 200 à 1 500 mots, schéma) ; relectures expert (`verification` 2 bloquants sur `ruff` et `--details` dans `check.py`, `lire-erreur` 1 bloquant sur `SyntaxError`, `depanner` 1 bloquant sur `is:answered`, `securite` 1 bloquant sur timeout `sudo`) et Awa (2 bloquants sur cadre vs leçon 1 et `code --version` dans WSL, 5 gênants) | Corrections appliquées, 7 termes ajoutés au glossaire (`pytest`, `ruff`, `traceback`, `exception`, `GitHub Discussions`, `double authentification`, `gestionnaire de mots de passe`), chapitre assemblé (`contenu.py` à 0 bloquant) |

## Points à vérifier

- TODO(vérifier) : version de Python à installer (la plus récente prise en charge par toutes les dépendances de la formation) et version fournie par la distribution Ubuntu de WSL.
- TODO(vérifier) : tailles de téléchargement de WSL, Ubuntu, Python, Git et VS Code.
- TODO(vérifier) : la vérification finale (`python outils/check.py 00-fondations/00-preparer-son-pc`) doit fonctionner sur Linux, WSL et macOS.
- TODO(vérifier) : compléter le vocabulaire des notions ajoutées par la seconde passe d'audit (25/11/2026), en vérifiant chaque terme dans docs/glossaire.md.
