---
id: "6.1"
titre: "Projet capstone"
parcours: "06-capstone"
promesse: "Livrer seul une solution d'IA complète à un utilisateur réel, la faire vivre pendant deux semaines, l'améliorer, puis la défendre en anglais."
question_saut: "Tu sais déjà livrer une solution d'IA complète ? Ce module ne se saute pas : le capstone est ta preuve de niveau, et chacun le réalise."
qcm: false
prerequis: ["1.3", "1.9", "4.6", "4.7", "4.11", "5.1", "5.3", "5.5", "5.6"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module 6.1 — Projet capstone

## Extrait du programme

- **Contenu** : Un sujet choisi dans une liste de cas réalistes fournis (données, contraintes, critères de succès), ou proposé par l'apprenant ; dans les deux cas, un utilisateur réel (PME, ONG, association, entourage), car une simulation ne suffit pas. Six temps : cadrage (fiche de cadrage selon le modèle fourni : problème, utilisateurs, métriques de succès, budget, risques ; vérifiée par l'agent IA) ; prototype (trois scénarios utilisateurs rejoués en autonomie, puis essayés par l'utilisateur réel) ; industrialisation (déploiement, évaluations, monitoring, sécurité, documentation) ; usage réel (au moins deux semaines, avec journal, entretiens et métriques d'usage, recueillis avec l'accord de l'utilisateur et anonymisés) ; itération (au moins une amélioration livrée à partir des retours) ; livraison (vidéo de démo de 10 minutes en anglais, dépôt public complet, journal d'usage, itération documentée, retour d'expérience écrit). Le dossier réunit les preuves des étapes précédentes : capacity planning, benchmark statistique, tests de sécurité, sandbox si la solution contient un agent, bilan Green AI
- **Exercice clé** : Le capstone lui-même : une solution complète utilisée par un utilisateur réel, présentée en anglais en vidéo, avec tous les tests et contrôles automatiques au vert, les métriques de succès mesurées, un service qui tourne sur un PC d'entrée de gamme ou une offre d'hébergement gratuite, et l'examen oral final avec l'IA réussi

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Cadrer un projet avec un utilisateur réel : problème, mesure de départ, métriques de succès, budget et risques. | ex01 et ex02 (tests), fiche de cadrage (ex03 → GRILLE.md) |
| O2 | Construire un prototype et le faire essayer sur trois scénarios. | ex04 et ex05 (tests), rapport d'essai (ex06 → GRILLE.md) |
| O3 | Transformer le prototype en service exploitable, évalué, surveillé et protégé. | ex07 à ex09 (tests), dossier d'industrialisation (ex10 → GRILLE.md) |
| O4 | Conduire deux semaines d'usage réel, avec accord, et produire un journal anonymisé. | ex11 et ex12 (tests), journal d'usage (ex13 → GRILLE.md) |
| O5 | Choisir une amélioration à partir des retours, la livrer et mesurer son effet. | ex14 (tests), itération documentée (ex15 → GRILLE.md) |
| O6 | Livrer un dossier public complet et défendre ses choix en anglais. | ex16 et ex17 (tests), exercice clé (ex18 → GRILLE.md, examen oral avec l'IA) |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Cadrer avec ton utilisateur | 3 |
| 2 | Prototyper et faire essayer | 3 |
| 3 | Rendre la solution solide | 4 |
| 4 | Deux semaines d'usage réel | 3 |
| 5 | Améliorer à partir des retours | 2 |
| 6 | Livrer et défendre | 3 |

## Notions, dans l'ordre

Les six chapitres suivent les six temps du programme. Ce module n'enseigne presque aucune technique nouvelle : il montre comment réunir celles des étapes 0 à 5 dans un seul projet. Le consentement et l'anonymisation viennent du module 1.3, le monitoring de 4.7, la fiche de conformité de 5.3. Le module 6.2 approfondit le choix du problème, les entretiens et le prix ; tu peux le suivre en même temps. Le module 6.3 t'apprend à présenter le résultat à un recruteur. Ici, tu apprends à tenir un projet entier, avec quelqu'un qui s'en sert pour de vrai.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `choisir-sujet` | Choisir un sujet que tu peux finir seul | O1 |
| 1 | `trouver-utilisateur` | Trouver un utilisateur réel, près de chez toi ou en ligne | O1 |
| 1 | `accord-utilisateur` | Se mettre d'accord par écrit : données, durée, droit d'arrêter | O1 |
| 1 | `mesure-depart` | Mesurer la situation avant ton outil | O1 |
| 1 | `metriques-succes` | Écrire les métriques de succès et leur seuil | O1 |
| 1 | `budget-risques` | Fixer le budget, le périmètre et les risques | O1 |
| 1 | `fiche-cadrage` | Remplir la fiche de cadrage, puis la faire vérifier par l'agent IA | O1 |
| 2 | `trois-scenarios` | Trois scénarios : le cas courant, le cas difficile, le cas à refuser | O2 |
| 2 | `donnees-capstone` | Réunir des données que tu as le droit d'utiliser | O2 |
| 2 | `tranche-complete` | Construire une seule fonction, de l'écran au résultat | O2 |
| 2 | `solution-simple` | Comparer à une solution simple, avec ou sans IA | O2 |
| 2 | `rejouer-scenarios` | Rejouer les scénarios seul, jusqu'à ce qu'ils passent | O2 |
| 2 | `essai-accompagne` | Regarder l'utilisateur essayer, sans l'aider | O2 |
| 2 | `continuer-ou-changer` | Continuer, réduire ou changer de sujet | O2 |
| 3 | `choisir-hebergement` | Chez l'utilisateur ou sur une offre gratuite : où faire tourner le service | O3 |
| 3 | `evaluation-capstone` | Évaluer avec des intervalles de confiance et un test de significativité avant chaque mise en service | O3 |
| 3 | `surveillance-minimale` | La surveillance minimale d'un service tenu par une seule personne | O3 |
| 3 | `securite-capstone` | Rassembler les tests de sécurité, et la sandbox s'il y a un agent | O3 |
| 3 | `capacite-capstone` | Calculer la capacité, puis la vérifier en petit | O3 |
| 3 | `bilan-energie` | Faire le bilan Green AI de la solution | O3 |
| 3 | `conformite-capstone` | Remplir la fiche de conformité avec les informations réelles du projet, sans donnée personnelle | O3 |
| 3 | `guide-exploitation` | Écrire le guide pour installer, sauvegarder et réparer | O3 |
| 4 | `feu-vert` | Donner le feu vert : la liste à vérifier avant d'ouvrir | O4 |
| 4 | `premier-jour` | Installer, former et rester joignable le premier jour | O4 |
| 4 | `metriques-usage` | Mesurer l'usage sans espionner | O4 |
| 4 | `journal-usage` | Tenir le journal d'usage, jour après jour | O4 |
| 4 | `entretiens-usage` | Mener deux entretiens courts : au milieu et à la fin | O4 |
| 4 | `panne-reelle` | Quand ça tombe en panne chez l'utilisateur | O4 |
| 4 | `peu-usage` | Quand l'outil est peu utilisé : chercher pourquoi | O4 |
| 4 | `anonymiser-journal` | Anonymiser le journal, puis vérifier qu'on ne reconnaît personne | O4 |
| 5 | `trier-retours` | Trier les retours : panne, gêne ou envie | O5 |
| 5 | `remonter-cause` | Remonter de la plainte à la cause | O5 |
| 5 | `choisir-amelioration` | Choisir une amélioration, et dire non aux autres | O5 |
| 5 | `livrer-amelioration` | Livrer sans casser ce qui marche | O5 |
| 5 | `avant-apres` | Comparer avant et après, avec peu de données | O5 |
| 6 | `depot-public` | Rendre le dépôt public sans rien révéler | O6 |
| 6 | `dossier-preuves` | Assembler les preuves : une affirmation, un lien, une commande | O6 |
| 6 | `video-demo` | Préparer et filmer la démo de 10 minutes en anglais | O6 |
| 6 | `retour-experience` | Écrire le retour d'expérience, échecs compris | O6 |
| 6 | `fin-service` | Passer la main, arrêter ou continuer : la fin du projet | O6 |
| 6 | `oral-final` | Préparer l'examen oral final avec l'IA | O6 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| capstone | A | `choisir-sujet` |
| cadrage (project brief) | B | `fiche-cadrage` |
| métrique de succès (success metric) | B | `metriques-succes` |
| baseline | A | `solution-simple` |
| prototype | B | `tranche-complete` |
| déploiement (deployment) | B | `choisir-hebergement` |
| monitoring | A | `surveillance-minimale` |
| capacity planning | A | `capacite-capstone` |
| sandbox | A | `securite-capstone` |
| runbook | A | `guide-exploitation` |
| rollback | A | `livrer-amelioration` |
| feedback | A | `trier-retours` |
| démo (demo) | A | `video-demo` |

## Fil rouge et ancrage local

- **Situation** : À Natitingou, au Bénin, Nadège tient un magasin de pièces de moto. Ses vendeurs cherchent chaque référence dans des catalogues PDF en anglais, et se trompent parfois de pièce. Le cours suit le capstone de Tarek, qui lui construit un assistant de recherche. À chaque temps, tu fais la même chose avec **ton** utilisateur.
- **Personnages** : Nadège, commerçante et utilisatrice ; Tarek, apprenant ; Merveille et Joël, vendeurs.
- **Données utilisées** : un dossier d'exemple fictif écrit pour la formation (catalogue, fiche de cadrage, journal d'usage, retours), sous CC BY-SA 4.0. Pour ton capstone : les données de ton utilisateur, avec son accord, ou celles du cas choisi dans la liste fournie.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 6.1-ex01 à ex02 | Cadrer : corriger la fiche de Tarek, calculer la mesure de départ | O1 | 1–2 | non |
| 6.1-ex03 | Ton cadrage : fiche complète et accord de ton utilisateur | O1 | 2 | oui → GRILLE.md (fiche de cadrage) |
| 6.1-ex04 à ex05 | Prototyper : trois scénarios rejouables, comparaison à la solution simple | O2 | 2 | non |
| 6.1-ex06 | Ton prototype essayé par ton utilisateur | O2 | 2 | oui → GRILLE.md (rapport d'essai) |
| 6.1-ex07 à ex09 | Rendre solide : seuils d'évaluation, alerte utile, sauvegarde et restauration | O3 | 2–3 | non |
| 6.1-ex10 | Ton service industrialisé, avec ses preuves | O3 | 3 | oui → GRILLE.md (dossier d'industrialisation) |
| 6.1-ex11 à ex12 | Usage réel : calculer les métriques d'usage, anonymiser un journal | O4 | 2 | non |
| 6.1-ex13 | Tes deux semaines d'usage réel | O4 | 3 | oui → GRILLE.md (journal d'usage et entretiens) |
| 6.1-ex14 | Améliorer : comparer avant et après sur un petit échantillon | O5 | 2 | non |
| 6.1-ex15 | Ton amélioration livrée à partir des retours | O5 | 3 | oui → GRILLE.md (itération documentée) |
| 6.1-ex16 à ex17 | Livrer : nettoyer un dépôt, vérifier que chaque chiffre renvoie à sa preuve | O6 | 2 | non |
| 6.1-ex18 | Exercice clé : livrer et défendre le capstone complet | O1 à O6 | 3 | oui → GRILLE.md (dossier public, vidéo et oral) |

Dans chaque chapitre, les premiers exercices portent sur le dossier fictif de Tarek : ils se corrigent par des tests. Le dernier porte sur ton propre projet et produit la preuve du temps correspondant. L'exercice clé réunit ces preuves ; il ne demande pas de les refaire.

**Règles du projet.** L'utilisateur est une personne ou une organisation réelle, qui n'est pas toi. Il essaie et raconte ; il ne note pas ton travail, et son avis peut être négatif. S'il arrête avant la fin, tu gardes ce que tu as appris et tu reprends l'usage réel avec une autre personne : deux semaines complètes restent demandées. Si un sujet dépasse la machine, tu calcules la cible, tu testes à échelle réduite et tu écris les limites de l'extrapolation.

La validation suit les quatre étapes du programme : tests, contrôles de qualité, badge GitHub Actions, puis correction (au moins 14/20) et examen oral par l'agent IA (5 à 10 questions, au moins 70 % de réponses correctes). L'oral et la vidéo sont entièrement en anglais. La revue et l'oral humains restent facultatifs (mention expert).

## Épreuve de niveau expert

**Épreuve** : après une semaine, l'utilisateur n'ouvre presque plus ton outil. Les tests sont pourtant au vert et la qualité mesurée est bonne. Trouve pourquoi, propose au moins deux réponses, dont une sans IA, et défends ta décision.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La cause la plus probable, appuyée par le journal, un entretien et la mesure de départ, avec les explications écartées |
| Comparer | Deux réponses jugées sur les mêmes scénarios : temps gagné, erreurs, coût complet et effort de maintenance |
| Choisir | Une décision argumentée (corriger, réduire ou arrêter) et le signal qui la ferait changer |
| Maintenir | Un service relancé depuis zéro en suivant le seul guide, puis une sauvegarde restaurée |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Scénarios utilisateurs et essai observé | établie | avec l'utilisateur réel, sur ses tâches habituelles |
| Évaluation avec intervalles de confiance et test de significativité | établie | autonome, en local, avec la méthode des modules 0.6 et 1.9 |
| Comparaison avant et après avec un seul utilisateur | établie, preuve faible | résultats décrits sans généraliser à d'autres utilisateurs |
| Agent correcteur IA pour la fiche et l'oral | récente, à étalonner | grille fournie, verdicts contradictoires rejoués |
| Calcul de capacité extrapolé | établie, coûteuse à pleine échelle | calcul complet, vérification en petit et limites écrites |

## Ressources matérielles

- **RAM maximale** : 6 Go visés pour la solution complète, modèle local compris ; pic à mesurer et à publier dans le dossier
- **Téléchargements** : aucun obligatoire pour le cours ; les modèles déjà téléchargés à l'étape 3 suffisent. Un autre modèle est annoncé avec sa taille dans la fiche de cadrage
- **Temps de calcul le plus long** : l'évaluation complète de ta solution, durée à mesurer ; elle peut tourner la nuit
- **Durée d'usage** : au moins deux semaines avec l'utilisateur, demandées par le programme ; ce n'est pas du temps de calcul
- **Dépendances nouvelles** : aucune
- **API payante** : aucune obligatoire. En option, avec un budget maximum écrit et daté dans la fiche de cadrage, et une variante locale gratuite qui passe les mêmes tests
- **Vidéo** : un téléphone ou un logiciel de capture gratuit suffit ; le fichier est compressé avant l'envoi

## Point de contrôle sécurité et éthique

- L'accord de l'utilisateur est demandé **avant** toute collecte, avec des mots simples : ce qui est noté, pourquoi, combien de temps, qui le lira, comment arrêter et faire effacer. Il couvre à part ce qui sera publié.
- Si d'autres personnes utilisent l'outil (vendeurs, clients), elles sont informées et peuvent refuser, elles aussi. Le refus d'un employé ne lui cause aucun tort.
- Le journal, les comptes rendus d'entretien et les métriques publiés sont anonymisés : ni nom, ni numéro, ni détail qui permet de reconnaître la personne. Avec un seul utilisateur, enlever le nom ne suffit pas : on relit chaque document en cherchant qui pourrait le reconnaître, et on ne publie qu'un résumé en cas de doute.
- La vidéo et les captures utilisent des données fictives. Le visage, la voix ou le nom de l'utilisateur n'y figurent qu'avec son accord écrit.
- L'accord signé, les notes brutes et les données de l'utilisateur ne vont jamais dans le dépôt public ; une date d'effacement est fixée.
- L'agent IA, une API ou un hébergeur en ligne ne reçoivent jamais les notes brutes ni l'accord signé. L'agent correcteur lit une version anonymisée. Si le service traite de vraies données hors du PC de l'utilisateur, l'accord dit où elles sont stockées, et la fiche de conformité vérifie que la loi du pays le permet (module 5.3).
- La fiche de conformité complète du module 5.3 est publiée avec le capstone. Les sujets de santé, de crédit ou touchant des enfants demandent une personne qui décide à la place de l'outil, ou un autre sujet.
- Si la solution contient un agent, il tourne dans une sandbox, avec des permissions minimales et un arrêt testé (module 5.5).

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Service Manual : User research](https://www.gov.uk/service-manual/user-research) | anglais | guide | Open Government Licence v3.0 | Préparer un essai et un entretien avec de vraies personnes. |
| [Recueillir le consentement (CNIL)](https://www.cnil.fr/fr/les-bases-legales/consentement) | français | guide | accès libre | Ce qui rend un accord valable, dans le cadre du RGPD. |
| [L'anonymisation de données personnelles (CNIL)](https://www.cnil.fr/fr/technologies/lanonymisation-de-donnees-personnelles) | français | guide | accès libre | Vérifier qu'on ne peut plus reconnaître une personne. |
| [Rules of Machine Learning (Google)](https://developers.google.com/machine-learning/guides/rules-of-ml) | anglais | guide | CC BY 4.0 | Commencer simple, puis améliorer sans se perdre. |
| [SRE : liste de contrôle avant lancement](https://sre.google/sre-book/launch-checklist/) | anglais | chapitre de livre | CC BY-NC-ND 4.0 | Préparer son feu vert ; à lire, pas à recopier dans le cours. |
| [People + AI Guidebook (Google PAIR)](https://pair.withgoogle.com/guidebook/) | anglais | guide | accès libre | Concevoir un produit d'IA que l'on comprend et que l'on peut corriger. |

## Circuit

- [ ] 1. Fiche validée par le mainteneur — date :
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM — sans objet (module sans QCM : validé par des preuves)
- [ ] 6. Grille — date :
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| | | | | |

## Points à vérifier

- TODO(vérifier) : la liste de cas réalistes et le modèle de fiche de cadrage, prévus par le programme, sont à écrire et à valider avant l'étape 2 du circuit.
- TODO(vérifier) : l'emplacement du projet. Le README de l'étape 6 annonce `06-capstone/projet/`, alors que cette fiche est dans `06-capstone/01-projet-capstone/` : un seul endroit à choisir.
- TODO(vérifier) : la règle proposée quand l'utilisateur abandonne (recommencer deux semaines avec une autre personne) est à valider par le mainteneur.
- TODO(vérifier) : les offres d'hébergement gratuites au moment d'écrire le cours, avec la date du relevé.
- TODO(vérifier) : le pic de RAM et la durée d'évaluation de la solution d'exemple sur la machine minimale.
- TODO(vérifier) : la taille visée de la vidéo de 10 minutes et un hébergement gratuit.
- TODO(vérifier) : les règles de consentement et de protection des données dans le pays de l'utilisateur ; les guides de la CNIL ne décrivent que le cadre européen et français.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md (capstone, cadrage, métrique de succès, prototype, capacity planning, sandbox, runbook, rollback, feedback, démo) sont à y ajouter avant d'écrire le cours.
