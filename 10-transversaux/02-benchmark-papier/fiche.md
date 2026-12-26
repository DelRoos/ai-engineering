---
id: "T.2"
titre: "Écrire un benchmark, un papier"
parcours: "10-transversaux"
promesse: "Créer un benchmark que d'autres peuvent relancer, raconter un travail avec rigueur, le publier au bon endroit et relire celui des autres."
question_saut: "Tu sais déjà publier un benchmark reproductible, un article technique et une relecture ? Ce module se valide par ces trois preuves : elles restent demandées."
qcm: false
prerequis: ["1.9"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module T.2 — Écrire un benchmark, un papier

## Extrait du programme

- **Contenu** : Méthodologie de benchmark ; rédaction scientifique (structure, rigueur, reproductibilité) ; publication (workshop, arXiv, blog technique) ; relire le travail des autres
- **Exercice clé** : Trois preuves publiées : un benchmark reproductible dans `benchmarks/` (étape 4), un article technique sur un projet dans `articles/` et une relecture écrite d'un travail public dans `reviews/`

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Concevoir un benchmark qui mesure ce qu'il annonce, avec des règles fixées d'avance. | ex01 à ex03, plan du benchmark dans `benchmarks/` |
| O2 | Construire et publier un benchmark qu'une autre personne peut relancer. | ex04 à ex07, benchmark publié dans `benchmarks/`, exercice clé (ex20) |
| O3 | Structurer un écrit scientifique autour d'un seul message. | ex08 à ex10, article dans `articles/`, exercice clé (ex20) |
| O4 | Relier chaque affirmation à une preuve, une citation ou une limite. | ex11 à ex13, article dans `articles/`, exercice clé (ex20) |
| O5 | Choisir où publier et préparer une version publique, sans dépense ni promesse. | ex14 à ex16, article publié, exercice clé (ex20) |
| O6 | Écrire une relecture utile, juste et vérifiable. | ex17 à ex19, relecture dans `reviews/`, exercice clé (ex20) |

## Chapitres

Le module se suit en parallèle des étapes. On peut le commencer dès que 1.9 est fini ; voici le rythme conseillé.

- **Étape 3** : chapitre 1, après le module 3.5 si ton benchmark porte sur un LLM.
- **Étape 4** : chapitre 2, publication du benchmark, puis chapitre 3.
- **Consolidation 2** : chapitre 4, premier article relu et corrigé.
- **Étape 5** : chapitre 5, publication de l'article, puis chapitre 6.
- **Étape 6** : la relecture écrite est publiée, si elle ne l'est pas encore.

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Concevoir un benchmark honnête | 3 |
| 2 | Construire et publier le benchmark | 4 |
| 3 | Construire un écrit scientifique | 3 |
| 4 | Écrire avec rigueur | 3 |
| 5 | Publier au bon endroit | 3 |
| 6 | Relire le travail des autres | 4 |

## Notions, dans l'ordre

Le module 1.9 a appris à mesurer un temps d'exécution et à critiquer une mesure. Le module 3.5 a construit un jeu de test pour **ta** tâche. Le module 1.8 a montré le rapport pour un décideur, et 6.3 l'article qui te rend visible. Ici, tu construis un benchmark pour **les autres** : règles publiques, licence, versions, corrections. Puis tu écris pour des lecteurs qui vont chercher la faille. L'article écrit ici sert aussi de preuve en 6.3 et en T.4 ; il n'est pas à refaire. La lecture d'un papier et la note de reproduction sont en T.1 ; fais au moins ses chapitres 1 et 2 avant le chapitre 6 d'ici.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `question-publique` | Une question que d'autres se posent aussi | O1 |
| 1 | `benchmarks-existants` | Regarder ce qui existe, et dire ce qui manque | O1 |
| 1 | `mesurer-bonne-chose` | Mesure-t-on vraiment ce qu'on annonce ? | O1 |
| 1 | `choisir-taches` | Choisir des tâches qui représentent l'usage réel | O1 |
| 1 | `points-de-comparaison` | Des points de comparaison simples et bien réglés | O1 |
| 1 | `taille-benchmark` | Assez d'exemples pour séparer deux systèmes | O1 |
| 1 | `regles-du-jeu` | Écrire les règles : budget, essais, outils permis | O1 |
| 2 | `donnees-publiables` | Des données que tu as le droit de publier | O2 |
| 2 | `reponses-de-reference` | Construire et contrôler les réponses de référence | O2 |
| 2 | `script-notation` | Un script de notation : mêmes entrées, même score | O2 |
| 2 | `partie-cachee` | Éviter la triche et la contamination : garder une partie cachée, que personne ne peut recréer | O2 |
| 2 | `cout-relance` | Combien coûte une relance, en temps et en mémoire | O2 |
| 2 | `relance-propre` | Tout relancer depuis un dossier vide | O2 |
| 2 | `fiche-benchmark` | La fiche du benchmark : usage, limites, licence | O2 |
| 2 | `corriger-benchmark` | Corriger une erreur sans fausser les anciens scores | O2 |
| 3 | `message-unique` | Un article, un message | O3 |
| 3 | `plan-article` | Le plan classique, et le rôle de chaque partie | O3 |
| 3 | `introduction-article` | L'introduction : problème, manque, réponse | O3 |
| 3 | `travaux-voisins` | Se situer parmi les travaux voisins | O3 |
| 3 | `methode-refaisable` | Une méthode que le lecteur peut refaire | O3 |
| 3 | `resultats-article` | Présenter les résultats, même décevants | O3 |
| 3 | `abstract-article` | Écrire l'abstract en dernier | O3 |
| 4 | `affirmation-preuve` | Une affirmation, une preuve | O4 |
| 4 | `chiffres-generes` | Des chiffres et des figures produits par le code | O4 |
| 4 | `discuter-limites` | Discuter les limites sans se cacher | O4 |
| 4 | `citations-verifiees` | Citer une source qu'on a vraiment lue | O4 |
| 4 | `ia-redaction` | Se faire aider par une IA, et le dire | O4 |
| 4 | `integrite` | Plagiat, résultats cachés, auteurs oubliés : les fautes à éviter | O4 |
| 4 | `liste-reproductibilite` | Passer la liste de contrôle de reproductibilité | O4 |
| 5 | `choisir-support` | Blog, preprint, workshop ou revue : choisir selon le but | O5 |
| 5 | `article-technique` | Transformer un projet en article technique | O5 |
| 5 | `mise-en-forme` | Mettre en forme : Markdown, puis LaTeX si on le demande | O5 |
| 5 | `deposer-preprint` | Déposer un preprint : règles, licence, versions | O5 |
| 5 | `soumettre-workshop` | Soumettre à un workshop : appel, format, anonymat | O5 |
| 5 | `revues-predatrices` | Reconnaître une revue ou une conférence prédatrice | O5 |
| 5 | `apres-publication` | Après la publication : questions, erreurs et refus | O5 |
| 6 | `role-relecteur` | À quoi sert un relecteur | O6 |
| 6 | `resumer-avant-juger` | Résumer le travail avant de le juger | O6 |
| 6 | `critiques-verifiables` | Des critiques précises que l'auteur peut vérifier | O6 |
| 6 | `relancer-pour-verifier` | Relancer une partie du travail | O6 |
| 6 | `majeur-ou-mineur` | Séparer ce qui bloque de ce qui améliore | O6 |
| 6 | `ton-relecture` | Être exigeant sans blesser | O6 |
| 6 | `conflits-confidentialite` | Conflit d'intérêts et confidentialité | O6 |
| 6 | `publier-relecture` | Publier sa relecture d'un travail public | O6 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| benchmark | A | `question-publique` |
| baseline | A | `points-de-comparaison` |
| ground truth | A | `reponses-de-reference` |
| data contamination | A | `partie-cachee` |
| leaderboard | A | `regles-du-jeu` |
| abstract | A | `abstract-article` |
| related work | A | `travaux-voisins` |
| preprint | A | `deposer-preprint` |
| workshop | A | `soumettre-workshop` |
| peer review | A | `role-relecteur` |
| reproductibilité (reproducibility) | B | `liste-reproductibilite` |
| LaTeX | A | `mise-en-forme` |
| plagiat (plagiarism) | B | `integrite` |

## Fil rouge et ancrage local

- **Situation** : À Porto-Novo, un service d'état civil numérise ses vieux registres. Trois fournisseurs affirment chacun avoir « le meilleur » outil d'extraction, chacun avec son propre test. Aucun chiffre n'est comparable. Tu construis un benchmark public sur des actes fictifs, tu publies tes résultats, puis tu relis le travail d'une autre équipe.
- **Personnages** : Sènami, archiviste ; Rachid, développeur ; Ony, relectrice.
- **Données utilisées** : actes d'état civil entièrement fictifs, produits par un script à graine fixe, puis dégradés comme de vieux papiers ; la partie cachée utilise une autre graine, gardée hors du dépôt public ; aucun document réel. Pour tes preuves : le sujet et les données de ton choix, avec une licence qui permet la publication.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| T.2-ex01 à ex03 | Concevoir un benchmark honnête | O1 | 2 | oui → GRILLE.md (plan du benchmark, ex03) |
| T.2-ex04 à ex07 | Construire et publier le benchmark | O2 | 3 | oui → GRILLE.md (benchmark publié, ex07) |
| T.2-ex08 à ex10 | Construire un écrit scientifique | O3 | 2 | oui → GRILLE.md (premier jet, ex10) |
| T.2-ex11 à ex13 | Écrire avec rigueur | O4 | 2–3 | oui → GRILLE.md (article corrigé, ex13) |
| T.2-ex14 à ex16 | Publier au bon endroit | O5 | 2 | oui → GRILLE.md (article publié, ex16) |
| T.2-ex17 à ex19 | Relire le travail des autres | O6 | 2–3 | oui → GRILLE.md (relecture, ex19) |
| T.2-ex20 | Exercice clé : le benchmark, l'article et la relecture, publiés | O2 à O6 | 3 | oui → GRILLE.md (`benchmarks/`, `articles/`, `reviews/`) |

Les autres exercices se corrigent par des tests : un script de notation doit donner le bon score sur des réponses connues, repérer un doublon entre données publiques et cachées, ou signaler un chiffre de l'article qui ne vient d'aucun calcul.

L'exercice clé réunit les trois preuves du programme. **Benchmark** : publié à l'étape 4, relancé depuis un dossier vide, avec intervalles de confiance, test de significativité et une fiche de limites. **Article** : il porte sur l'un de tes projets. **Relecture** : elle porte sur un travail déjà public (article, benchmark ou rapport). Relancer une partie du travail est conseillé quand ton PC le permet ; sinon, tu écris ce que tu n'as pas pu vérifier.

**Ce qui est jugé.** « Publié » veut dire accessible à tous dans ton dépôt ou sur un blog gratuit. L'acceptation par arXiv, un workshop ou une revue n'est jamais exigée, ni une réponse des auteurs relus. Le chapitre 5 fait préparer un dossier de soumission complet ; l'envoyer reste ton choix.

## Épreuve de niveau expert

**Épreuve** : deux benchmarks publics classent les mêmes trois modèles dans un ordre différent. Trouve pourquoi, dis lequel croire pour un usage donné, et propose une règle ou une tâche qui réduirait le désaccord.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La source du désaccord : tâches, notation, réglages, taille ou contamination, prouvée par une relance partielle |
| Comparer | Les trois modèles sous des règles communes et au même budget, avec intervalles et stabilité du classement |
| Choisir | Le benchmark à croire pour l'usage donné, et les usages pour lesquels aucun des deux ne suffit |
| Maintenir | Une nouvelle version numérotée du benchmark, avec journal des corrections et anciens scores toujours lisibles |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Benchmark avec règles, versions, intervalles et test de significativité | établie | autonome, en local, sur un petit jeu publiable |
| Partie cachée contre la contamination | établie, protection incomplète | données neuves produites par script ; la graine de la partie cachée n'est pas publiée, seule l'empreinte du fichier l'est ; limites écrites |
| Plan classique d'un article scientifique | établie | article court sur son propre projet |
| Preprint et workshop | établie, accès variable | dossier préparé ; envoi facultatif |
| Relecture par les pairs | établie, jugement variable | relecture d'un travail public, avec grille |
| Aide d'une IA à la rédaction | récente, règles changeantes | permise si elle est déclarée ; faits et citations vérifiés à la main |

## Ressources matérielles

- **RAM maximale** : 6 Go si le benchmark utilise un petit modèle local, sinon moins de 2 Go ; à mesurer et à publier avec le benchmark
- **Téléchargements** : aucun modèle nouveau ; ceux de l'étape 3 suffisent. Les articles lus pèsent quelques Mo
- **Temps de calcul le plus long** : une relance complète du benchmark, une nuit au plus ; une version courte de quelques minutes sert à vérifier l'installation. Durées à mesurer
- **Dépendances nouvelles** : aucune obligatoire. L'article s'écrit en Markdown ; une distribution LaTeX complète est lourde, donc facultative, et seulement si un appel l'exige
- **API payante** : aucune. Les frais de publication ou de voyage ne sont jamais demandés

## Point de contrôle sécurité et éthique

- Le benchmark ne contient aucune donnée personnelle réelle : les actes d'état civil sont fictifs, et la fiche le dit clairement pour que personne ne les prenne pour des vrais.
- La licence des données, du code et des sorties de modèles permet la publication ; une source au droit incertain est écartée.
- Un mauvais résultat n'est pas caché. Les essais abandonnés sont signalés.
- Une critique publique vise le travail, pas la personne. Une erreur grave ou une faille est d'abord signalée en privé aux auteurs.
- Un document reçu en relecture confidentielle n'est ni publié ni envoyé à une IA en ligne. L'exercice porte seulement sur des travaux déjà publics.
- La fiche dit ce que le classement ne prouve pas, en particulier pour les langues et les groupes absents des données.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [The Benchmark Lottery](https://arxiv.org/abs/2107.07002) | anglais | article | accès libre | Pourquoi le choix des tâches change le classement. |
| [Datasheets for Datasets](https://arxiv.org/abs/1803.09010) | anglais | article | accès libre | Les questions auxquelles une fiche de données doit répondre. |
| [Passeport pour la science ouverte](https://www.ouvrirlascience.fr/passeport-pour-la-science-ouverte-guide-pratique-a-lusage-des-doctorants/) | français | guide | CC BY-SA | Publier, partager ses données et choisir une licence. |
| [NeurIPS Paper Checklist](https://neurips.cc/public/guides/PaperChecklist) | anglais | liste de contrôle | accès libre | Vérifier un article avant de le montrer. |
| [Soumettre à arXiv](https://info.arxiv.org/help/submit/index.html) | anglais | documentation | accès libre | Les règles de dépôt, à relire avant tout envoi. |
| [Think. Check. Submit.](https://thinkchecksubmit.org/journals/french/) | français | liste de contrôle | CC BY 4.0 | Repérer une revue peu sérieuse. |
| [ARR Reviewer Guidelines](https://aclrollingreview.org/reviewerguidelines) | anglais | guide | accès libre | Ce qu'on attend d'une bonne relecture. |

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

- TODO(vérifier) : les conditions de dépôt sur arXiv (compte, parrainage, catégories), à relire et à dater au moment d'écrire le chapitre 5.
- TODO(vérifier) : une liste de workshops ouverts aux débutants ou aux langues africaines, avec participation à distance et frais éventuels, datée.
- TODO(vérifier) : une plateforme gratuite pour archiver une version avec un identifiant durable, et ses conditions.
- TODO(vérifier) : les règles des conférences sur l'usage d'une IA pour écrire ou relire, au moment d'écrire les chapitres 4 et 6.
- TODO(vérifier) : une liste de travaux publics à relire, dont une partie se relance sur un PC de 8 Go.
- TODO(vérifier) : la RAM et la durée du benchmark d'exemple sur la machine minimale.
- TODO(vérifier) : le programme ne fixe d'étape que pour le benchmark (étape 4) ; le placement de l'article et de la relecture est proposé ici, à confirmer par le mainteneur.
- TODO(vérifier) : dans le programme, `reviews/` désigne à la fois les relectures écrites par l'apprenant (T.2) et les revues humaines reçues (H.2). Deux dossiers ou deux sous-dossiers seraient plus clairs : à trancher par le mainteneur.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
