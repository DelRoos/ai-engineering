---
id: "T.1"
titre: "Lire, reproduire, contribuer"
parcours: "10-transversaux"
promesse: "Lire un article de recherche sans te perdre, refaire un de ses résultats sur ton PC, et rendre quelque chose d'utile à un projet open source."
question_saut: "Tu sais déjà reproduire un résultat publié et contribuer à un projet open source ? Ce module se valide par ses preuves, au fil des étapes : elles restent demandées."
qcm: false
prerequis: ["0.2", "0.6"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module T.1 — Lire, reproduire, contribuer

## Extrait du programme

- **Contenu** : Lire un papier (contribution, méthode, limites, hypothèses cachées) ; reproduire un résultat sur une machine modeste ; contribuer (pull request, issue utile, benchmark) ; écrire un résumé, un benchmark, une documentation
- **Exercice clé** : Les preuves du module, réunies dans `papers/` et `contributions/` : une reproduction par étape dès l'étape 2 et une contribution open source par étape dès l'étape 3. Un papier étudié par mois, dans une liste fournie par étape, est le rythme conseillé

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Lire un article et en écrire une fiche : contribution, méthode, résultats, limites. | ex01 à ex03, fiches de lecture dans `papers/` |
| O2 | Repérer une hypothèse cachée ou une comparaison injuste, et le démontrer. | ex04 à ex06, fiches de lecture dans `papers/` |
| O3 | Préparer une reproduction que son PC peut supporter, avec un critère fixé d'avance. | ex07 à ex09, protocole dans `papers/` |
| O4 | Conduire une reproduction, expliquer l'écart et publier une note. | ex10 à ex12, note de reproduction dans `papers/`, exercice clé (ex22) |
| O5 | Écrire un résumé, un résultat de benchmark et une documentation que d'autres peuvent utiliser. | ex13 à ex15, exercice clé (ex22) |
| O6 | Préparer une contribution utile, testée et facile à relire. | ex16 à ex18, contribution dans `contributions/`, exercice clé (ex22) |
| O7 | Mener une contribution majeure et tenir ses preuves à jour. | ex19 à ex21, exercice clé (ex22) |

## Chapitres

Le module se suit en parallèle des étapes, un chapitre à la fois. Rien ne demande de le finir d'un coup.

- **Étape 1** : chapitre 1, puis début du chapitre 2.
- **Étape 2 et consolidation 1** : fin du chapitre 2, chapitres 3 et 4, première reproduction.
- **Étape 3** : chapitres 5 et 6, première contribution.
- **Consolidation 2** : chapitre 7, contribution majeure.
- **Étapes 4 à 6** : pas de nouveau chapitre ; une reproduction et une contribution par étape, puis le bilan.

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Lire un papier sans se perdre | 3 |
| 2 | Lire avec un œil critique | 3 |
| 3 | Préparer une reproduction | 3 |
| 4 | Refaire l'expérience et expliquer l'écart | 3 |
| 5 | Écrire pour faire gagner du temps aux autres | 3 |
| 6 | Contribuer à un projet open source | 3 |
| 7 | Une contribution majeure, puis le rythme | 4 |

## Notions, dans l'ordre

Le module 0.2 a montré le fork et la pull request, le module 0.6 les intervalles et les tests. Le module 1.9 donne la méthode pour mesurer un temps d'exécution : fais-le avant le chapitre 3. Le chapitre 6 du module 4.1 explique comment choisir un projet et lire ses règles. Il ne demande que 0.2 : lis-le en avance, avant le chapitre 6 d'ici, car la première contribution arrive dès l'étape 3. Le module 3.11 apprend à lire un article théorique. Ici, tu apprends à passer de la lecture à la preuve : refaire, expliquer un écart, puis rendre un travail utile. L'écriture d'un benchmark ou d'un article complet est l'objet de T.2, et le choix des sources celui de T.3. La lecture en trois passages s'apprend ici ; T.3 la réutilise pour trier. Les issues et les pull requests s'écrivent en anglais ; T.4 (chapitre 2) apprend à les rédiger.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `anatomie-papier` | À quoi sert chaque partie d'un papier | O1 |
| 1 | `trois-lectures` | Lire en trois passages, et savoir s'arrêter au premier | O1 |
| 1 | `trouver-contribution` | Trouver la contribution : ce qui est nouveau, en une phrase | O1 |
| 1 | `suivre-methode` | Suivre la méthode : entrées, étapes, sorties | O1 |
| 1 | `lire-resultats` | Lire les tableaux et les figures avant le texte | O1 |
| 1 | `lire-formule` | Lire une formule : nommer chaque symbole, essayer avec des petits nombres | O1 |
| 1 | `limites-annoncees` | Les limites que les auteurs annoncent | O1 |
| 1 | `fiche-lecture` | Écrire une fiche de lecture d'une page | O1 |
| 2 | `hypotheses-cachees` | Les hypothèses cachées : ce que le papier suppose sans le dire | O2 |
| 2 | `comparaison-juste` | Le modèle de référence a-t-il eu les mêmes chances ? | O2 |
| 2 | `gain-ou-bruit` | Un gain réel ou du bruit : chercher les répétitions et l'incertitude | O2 |
| 2 | `donnees-papier` | D'où viennent les données, et qui n'y est pas | O2 |
| 2 | `papier-et-code` | Quand le code ne fait pas ce que dit le papier | O2 |
| 2 | `portee-resultat` | Jusqu'où le résultat est valable | O2 |
| 2 | `avis-argumente` | Écrire un avis juste : une critique, une preuve | O2 |
| 3 | `refaire-ou-reproduire` | Relancer, reproduire, répliquer : trois exigences différentes | O3 |
| 3 | `choisir-resultat` | Choisir un seul résultat, dans un seul tableau | O3 |
| 3 | `budget-reproduction` | Calculer la mémoire, la durée et le téléchargement avant de commencer | O3 |
| 3 | `reduire-echelle` | Réduire l'échelle sans changer la question | O3 |
| 3 | `details-manquants` | Retrouver les détails qui manquent | O3 |
| 3 | `droits-reproduction` | Vérifier la licence du code, du modèle et des données | O3 |
| 3 | `critere-avance` | Écrire d'avance ce qui comptera comme une réussite | O3 |
| 4 | `point-de-depart` | Partir de ce qui marche : le code officiel ou une version très simple | O4 |
| 4 | `petit-essai` | Tester toute la chaîne sur dix exemples | O4 |
| 4 | `journal-experience` | Tenir un journal d'expérience | O4 |
| 4 | `plusieurs-graines` | Relancer avec plusieurs graines | O4 |
| 4 | `chercher-ecart` | Chercher la cause d'un écart, une différence à la fois | O4 |
| 4 | `note-reproduction` | Écrire la note de reproduction : méthode, résultats, écarts, limites | O4 |
| 4 | `ecrire-aux-auteurs` | Poser une question précise aux auteurs, sans dépendre de la réponse | O4 |
| 5 | `resume-specialiste` | Résumer un papier pour un collègue | O5 |
| 5 | `resume-grand-public` | Résumer le même papier pour un non-spécialiste | O5 |
| 5 | `partager-mesure` | Partager une mesure que quelqu'un peut relancer | O5 |
| 5 | `types-documentation` | Tutoriel, mode d'emploi, référence, explication : choisir le bon texte | O5 |
| 5 | `exemple-executable` | Un exemple qui s'exécute vraiment | O5 |
| 5 | `citer-correctement` | Citer, reformuler et respecter les licences | O5 |
| 6 | `trouver-manque` | Partir d'un manque que tu as rencontré toi-même | O6 |
| 6 | `lire-grand-depot` | Se repérer dans un grand dépôt | O6 |
| 6 | `issue-qui-aide` | Écrire une issue qui fait gagner du temps | O6 |
| 6 | `correction-testee` | Corriger avec un test qui échouait avant | O6 |
| 6 | `contribuer-benchmark` | Contribuer par un benchmark ou un jeu de test | O6 |
| 6 | `aide-ia-contribution` | Contribuer avec un assistant IA sans envoyer du travail non vérifié | O6 |
| 6 | `echanges-mainteneurs` | Répondre à une relecture, et accepter le silence ou le refus | O6 |
| 7 | `probleme-substantiel` | Reconnaître un problème qui mérite plusieurs jours | O7 |
| 7 | `proposer-avant` | Proposer avant de coder | O7 |
| 7 | `decouper-contribution` | Découper une grande contribution en morceaux relisibles | O7 |
| 7 | `dossier-contribution` | Documenter la contribution, acceptée ou non | O7 |
| 7 | `rythme-lecture` | Tenir un rythme : une lecture par mois, sans se punir | O7 |
| 7 | `bilan-preuves` | Faire le bilan des preuves, étape par étape | O7 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| papier (paper) | B | `anatomie-papier` |
| abstract | A | `trois-lectures` |
| contribution | B | `trouver-contribution` |
| baseline | A | `comparaison-juste` |
| ablation | B | `portee-resultat` |
| reproductibilité (reproducibility) | B | `refaire-ou-reproduire` |
| réplication (replication) | B | `refaire-ou-reproduire` |
| seed | A | `plusieurs-graines` |
| preprint | A | `anatomie-papier` |
| issue | A | `issue-qui-aide` |
| pull request | A | `correction-testee` |
| fork | A | `correction-testee` |
| upstream | A | `lire-grand-depot` |
| mainteneur (maintainer) | B | `echanges-mainteneurs` |

## Fil rouge et ancrage local

- **Situation** : À Zinder, au Niger, une tannerie veut repérer les défauts des peaux sur des photos. Un article annonce un petit modèle « aussi précis que les grands, sans GPU ». La gérante veut savoir si c'est vrai pour elle. Tu lis l'article, tu refais son résultat principal en petit, tu trouves un oubli dans la documentation du code, puis tu le corriges pour tout le monde.
- **Personnages** : Hadiza, gérante de la tannerie ; Souleymane, développeur ; Vola, mainteneuse du projet.
- **Données utilisées** : un article court et son dépôt, écrits pour la formation, avec des défauts connus ; images produites par script ; une liste de vrais articles par étape, choisis pour tenir sur un PC de 8 Go.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| T.1-ex01 à ex03 | Lire un papier sans se perdre | O1 | 1–2 | oui → GRILLE.md (fiche de lecture, ex03) |
| T.1-ex04 à ex06 | Lire avec un œil critique | O2 | 2 | oui → GRILLE.md (avis argumenté, ex06) |
| T.1-ex07 à ex09 | Préparer une reproduction | O3 | 2 | oui → GRILLE.md (protocole, ex09) |
| T.1-ex10 à ex12 | Refaire l'expérience et expliquer l'écart | O4 | 3 | oui → GRILLE.md (note de reproduction, ex12) |
| T.1-ex13 à ex15 | Écrire pour faire gagner du temps aux autres | O5 | 2 | oui → GRILLE.md (résumés, ex13 et ex14) |
| T.1-ex16 à ex18 | Contribuer à un projet open source | O6 | 2–3 | oui → GRILLE.md (première contribution, ex18) |
| T.1-ex19 à ex21 | Une contribution majeure, puis le rythme | O7 | 3 | oui → GRILLE.md (contribution majeure, ex21) |
| T.1-ex22 | Exercice clé : le dossier de preuves complet, dans `papers/` et `contributions/` | O4 à O7 | 3 | oui → GRILLE.md (reproductions et contributions) |

Les autres exercices se corrigent par des tests, sur l'article et le dépôt d'entraînement fournis : retrouver un chiffre, repérer une différence entre le texte et le code, calculer un budget de mémoire, écrire un test qui révèle un défaut.

L'exercice clé se remplit au fil des étapes. Il contient une reproduction pour chacune des étapes 2 à 6 et une contribution pour chacune des étapes 3 à 6. La reproduction de l'étape 2 est celle de la consolidation 1 : un résultat publié en 2025 ou 2026. La contribution majeure est celle de la consolidation 2 : une pull request ou une issue substantielle, publique et documentée, à un framework open source comme vLLM, Hugging Face, LangGraph ou Ragas.

**Deux propositions, à confirmer par le mainteneur.** La contribution majeure compterait comme celle de l'étape 4. À l'étape 5, le correctif proposé au projet d'origine dans le projet 5 pourrait servir de contribution. Le programme ne tranche pas.

**Ce qui est jugé.** Un écart expliqué vaut une reproduction réussie. Une contribution compte quand elle est publique, utile et documentée. Son acceptation dépend des mainteneurs : elle n'est jamais exigée ici, seulement pour la mention expert, facultative. Une issue précise a la même valeur qu'une pull request ; pour la contribution majeure, l'une comme l'autre doit être substantielle. Une étape se valide sans attendre de réponse.

## Épreuve de niveau expert

**Épreuve** : un article annonce un gain de 4 points. Ta reproduction réduite n'en trouve qu'un, et le code publié diffère du texte sur deux réglages. Dis d'où vient l'écart, ce que tu peux affirmer, et quelle contribution serait utile au projet.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La cause de l'écart, isolée en changeant un seul réglage à la fois |
| Comparer | Le résultat publié, le code tel quel et la version corrigée, à budget égal, sur plusieurs graines, avec leurs intervalles |
| Choisir | La contribution la plus utile (issue, documentation, test ou correction), justifiée par la preuve obtenue |
| Maintenir | Une note que l'on peut relancer six mois plus tard, avec versions figées et correction datée si une erreur est trouvée |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Lecture en trois passages | établie | autonome, sur un article par mois |
| Reproduction à échelle réduite | établie, portée limitée | petit modèle ou échantillon, limites écrites |
| Reproduction à l'échelle de l'article | établie, coûteuse | calcul du budget et lecture critique ; GPU gratuit en option |
| Issue et pull request | établie | sur un vrai projet, à partir de l'étape 3 |
| Assistant IA pour lire ou coder | récente, à vérifier | chaque affirmation contrôlée dans l'article, chaque ligne comprise et testée |

## Ressources matérielles

- **RAM maximale** : 6 Go pour les reproductions ; chaque article de la liste est choisi avec une variante qui tient dans cette limite
- **Téléchargements** : quelques Mo par article ; la taille des modèles et des données est indiquée dans la liste, avant de choisir
- **Temps de calcul le plus long** : une reproduction, à calculer avant de la lancer ; une nuit au plus est l'objectif, à vérifier pour chaque article
- **Dépendances nouvelles** : aucune pour le module ; celles de chaque reproduction vont dans un environnement virtuel séparé
- **API payante** : aucune
- **Connexion** : lecture, reproduction et rédaction se font hors ligne après téléchargement ; publier demande une courte connexion. Un clone partiel ou peu profond évite de télécharger tout l'historique d'un gros dépôt

## Point de contrôle sécurité et éthique

- Le code d'un dépôt inconnu est lu, puis lancé dans un environnement séparé, sans secret ni donnée personnelle.
- Une faille trouvée pendant une lecture ou une contribution est signalée en privé, selon la politique du projet, jamais dans une issue publique.
- Une note critique parle du résultat, pas des personnes. Les échanges privés avec les auteurs ne sont publiés qu'avec leur accord.
- L'aide d'une IA est signalée quand le projet le demande. L'apprenant relit et comprend tout ce qu'il envoie : une contribution inutile coûte du temps à des bénévoles.
- Les licences sont respectées : citer un article ne donne pas le droit de recopier ses figures, ses données ou son code.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [How to Read a Paper (S. Keshav)](https://web.stanford.edu/class/ee384m/Handouts/HowtoReadPaper.pdf) | anglais | article court (PDF) | accès libre | La lecture en trois passages, en trois pages. |
| [Comment contribuer à l'Open Source](https://opensource.guide/fr/how-to-contribute/) | français | guide | accès libre | Choisir un projet, écrire une issue, envoyer une pull request. |
| [Contribution à open source (GitHub)](https://docs.github.com/fr/get-started/exploring-projects-on-github/contributing-to-open-source) | français | documentation | accès libre | Les gestes sur GitHub, pas à pas. |
| [The Turing Way](https://book.the-turing-way.org/) | anglais | livre en ligne | CC BY 4.0 | La recherche reproductible, expliquée par une communauté. |
| [Machine Learning Reproducibility Challenge](https://reproml.org/) | anglais | site d'événement | accès libre | Des exemples de travaux de reproduction et leurs attentes. |
| [A Step Toward Quantifying Independently Reproducible ML Research](https://arxiv.org/abs/1909.06674) | anglais | article | accès libre | Une étude sur ce qui rend un article reproductible. |
| [Diátaxis](https://diataxis.fr/) | anglais | guide | accès libre | Quatre types de documentation, pour quatre besoins. |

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

- TODO(vérifier) : la liste d'articles par étape (titre, année, licence du code et des données, taille, RAM, durée sur la machine minimale). C'est la condition pour que les reproductions soient possibles ; au moins un article de 2025 ou 2026 pour la consolidation 1.
- TODO(vérifier) : le décompte des preuves (5 reproductions, étapes 2 à 6 ; 4 contributions, étapes 3 à 6). Le programme écrit « une par étape » sans dire si l'étape 6 est comprise.
- TODO(vérifier) : la contribution majeure de la consolidation 2 compte-t-elle pour l'étape 4, ou s'ajoute-t-elle aux quatre autres ? Proposition : elle compte. À confirmer par le mainteneur.
- TODO(vérifier) : le correctif du projet 5, proposé par issue ou pull request, compte-t-il comme contribution de l'étape 5 ? Proposition : oui. À confirmer par le mainteneur.
- TODO(vérifier) : le chapitre 6 du module 4.1 arrive après la première contribution demandée à l'étape 3 ; cette fiche propose de le lire en avance. À confirmer par le mainteneur.
- TODO(vérifier) : les définitions de « reproduire » et « répliquer » changent selon les organismes ; choisir une définition sourcée et la garder.
- TODO(vérifier) : les règles des projets cités sur les contributions aidées par IA, au moment d'écrire le chapitre 6.
- TODO(vérifier) : l'article et le dépôt d'entraînement sont à écrire, avec leurs défauts connus.
- TODO(vérifier) : les renvois à T.2 et T.3, dont les cours ne sont pas écrits.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
