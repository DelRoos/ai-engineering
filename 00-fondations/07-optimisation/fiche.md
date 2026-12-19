---
id: "0.7"
titre: "Optimisation"
parcours: "00-fondations"
promesse: "Comprendre comment un modèle apprend vraiment : coder SGD, momentum, Adam et AdamW toi-même, voir pourquoi l'un réussit là où l'autre échoue, et régler un entraînement qui bloque."
question_saut: "Tu sais déjà coder AdamW en NumPy et expliquer en quoi il diffère d'Adam ?"
qcm: true
prerequis: ["0.4", "0.6"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 0.7 — Optimisation

## Extrait du programme

- **Contenu** : Convexité, minima locaux, points selles, paysages de perte ; descente de gradient (batch, mini-batch, SGD, momentum, Nesterov) ; RMSProp, Adam, AdamW : dérivation, différences, cas d'échec ; learning rate schedules (cosine, warmup, one-cycle) ; régularisation (L1, L2, dropout, weight decay, early stopping) ; lagrangiens, dualité, conditions KKT ; initialisation (Xavier, He) et normalisation (batch, layer, group)
- **Exercice clé** : TP 0.7 : implémenter et comparer les optimiseurs de zéro

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Reconnaître une fonction convexe, un minimum local et un point selle, et décrire un paysage de perte. | ex01 à ex04, qcm |
| O2 | Coder la descente de gradient par lot, mini-batch, avec momentum et Nesterov, en NumPy pur. | ex05 à ex08, ex09 à ex11, exercice clé (ex30), qcm |
| O3 | Dériver et coder RMSProp, Adam et AdamW, et montrer un cas où Adam échoue. | ex12 à ex16, exercice clé (ex30), qcm |
| O4 | Régler un taux d'apprentissage et choisir un schedule (cosinus, warmup, one-cycle). | ex17 à ex19, qcm |
| O5 | Choisir une régularisation et prédire son effet sur les paramètres. | ex20 à ex22, qcm |
| O6 | Résoudre un petit problème sous contrainte avec un lagrangien et vérifier les conditions KKT. | ex23 à ex25, qcm |
| O7 | Choisir une initialisation et une normalisation, et montrer leur effet sur le signal. | ex26 à ex28, qcm |
| O8 | Comparer des optimiseurs avec un protocole équitable et en rendre compte. | ex29, exercice clé (ex30), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Le paysage de la perte | 4 |
| 2 | Descendre, par lots ou par paquets | 4 |
| 3 | Prendre de l'élan | 3 |
| 4 | Adapter le pas à chaque paramètre | 5 |
| 5 | Régler le taux d'apprentissage | 3 |
| 6 | Freiner le modèle : la régularisation | 3 |
| 7 | Optimiser sous contrainte | 3 |
| 8 | Bien démarrer, garder le signal stable | 3 |
| 9 | Comparer des optimiseurs honnêtement | 2 |

## Notions, dans l'ordre

Le module 0.4 a montré la descente de gradient, le momentum et l'idée d'Adam. Ici, l'apprenant **dérive, code et compare** ces méthodes. L'usage dans PyTorch vient en 2.5 : ce module s'arrête à NumPy. Le petit réseau utilisé pour les essais est fourni, car les réseaux sont enseignés en 2.1.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `perte-paysage` | Une perte, c'est un relief | O1 |
| 1 | `lignes-niveau` | Lire une carte de lignes de niveau | O1 |
| 1 | `fonction-convexe` | Convexe : un seul creux, une garantie | O1 |
| 1 | `point-selle` | Minima locaux et points selles | O1 |
| 1 | `condition-optimalite` | Reconnaître un minimum : gradient nul et courbure | O1 |
| 1 | `conditionnement` | Les vallées étroites : le conditionnement | O1 |
| 2 | `boucle-optimiseur` | La structure commune à tous les optimiseurs | O2 |
| 2 | `descente-batch` | Toutes les données à chaque pas : la descente par lot | O2 |
| 2 | `convergence` | Quand la descente converge, et à quelle vitesse | O2 |
| 2 | `descente-stochastique` | Un exemple à la fois : SGD | O2 |
| 2 | `mini-batch` | Le compromis du mini-batch | O2 |
| 2 | `bruit-gradient` | Le bruit du gradient : défaut ou avantage ? | O2 |
| 3 | `oscillations` | Pourquoi la descente zigzague | O2 |
| 3 | `momentum-equation` | Le momentum : garder une mémoire du mouvement | O2 |
| 3 | `momentum-reglage` | Régler le momentum sans déborder | O2 |
| 3 | `nesterov` | Nesterov : regarder devant avant de tourner | O2 |
| 3 | `tracer-trajectoires` | Tracer la trajectoire d'un optimiseur | O2 |
| 4 | `pas-par-parametre` | Un pas différent pour chaque paramètre | O3 |
| 4 | `rmsprop` | RMSProp : oublier le passé lointain | O3 |
| 4 | `adam-moments` | Adam : momentum et pas adaptatif réunis | O3 |
| 4 | `adam-correction` | La correction de biais d'Adam, dérivée pas à pas | O3 |
| 4 | `adam-echec` | Un cas où Adam échoue | O3 |
| 4 | `adamw` | AdamW : découpler le weight decay | O3 |
| 4 | `choisir-optimiseur` | Quel optimiseur choisir ? | O3 |
| 5 | `sensibilite-taux` | Trop petit, trop grand : mesurer la sensibilité | O4 |
| 5 | `chercher-taux` | Trouver une bonne plage en un seul essai | O4 |
| 5 | `decroissance` | Baisser le taux au fil du temps | O4 |
| 5 | `cosinus` | La décroissance en cosinus | O4 |
| 5 | `warmup` | Démarrer doucement : le warmup | O4 |
| 5 | `one-cycle` | Monter puis descendre : one-cycle | O4 |
| 6 | `regularisation-l2` | La pénalité L2 : des paramètres petits | O5 |
| 6 | `regularisation-l1` | La pénalité L1 : des paramètres nuls | O5 |
| 6 | `l2-weight-decay` | L2 et weight decay : pareils avec SGD, pas avec Adam | O5 |
| 6 | `dropout` | Le dropout : éteindre des neurones au hasard | O5 |
| 6 | `arret-precoce` | L'arrêt précoce : s'arrêter au bon moment | O5 |
| 6 | `choisir-regularisation` | Combiner sans trop freiner | O5 |
| 7 | `contrainte` | Un budget à ne pas dépasser : les contraintes | O6 |
| 7 | `gradient-projete` | Revenir dans la zone permise : la descente projetée | O6 |
| 7 | `lagrangien` | Le lagrangien : mettre la contrainte dans la perte | O6 |
| 7 | `multiplicateur` | Ce que dit un multiplicateur : le prix d'une contrainte | O6 |
| 7 | `dualite` | Le problème dual : borner la solution | O6 |
| 7 | `conditions-kkt` | Vérifier une solution : les conditions KKT | O6 |
| 8 | `symetrie` | Pourquoi ne pas tout initialiser à zéro | O7 |
| 8 | `variance-signal` | Suivre la variance du signal de couche en couche | O7 |
| 8 | `initialisation-xavier` | L'initialisation de Xavier | O7 |
| 8 | `initialisation-he` | L'initialisation de He, pour ReLU | O7 |
| 8 | `batch-norm` | Normaliser par lot : batch norm | O7 |
| 8 | `layer-group-norm` | Normaliser par exemple : layer norm et group norm | O7 |
| 9 | `reseau-fourni` | Le petit réseau fourni : ce qu'il faut en savoir | O8 |
| 9 | `protocole-equitable` | Même budget de réglage pour chaque optimiseur | O8 |
| 9 | `repeter-essais` | Plusieurs graines, un intervalle de confiance | O8 |
| 9 | `courbes-comparees` | Lire des courbes de perte côte à côte | O8 |
| 9 | `rapport-optimiseurs` | Écrire ce que la comparaison prouve, et ses limites | O8 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| paysage de perte (loss landscape) | B | `perte-paysage` |
| convexe (convex) | B | `fonction-convexe` |
| point selle (saddle point) | B | `point-selle` |
| conditionnement (conditioning) | B | `conditionnement` |
| optimiseur (optimizer) | B | `boucle-optimiseur` |
| batch, mini-batch | A | `mini-batch` |
| SGD (stochastic gradient descent) | A | `descente-stochastique` |
| momentum | A | `momentum-equation` |
| RMSProp | A | `rmsprop` |
| Adam, AdamW | A | `adam-moments` |
| learning rate | A | `sensibilite-taux` |
| learning rate schedule | A | `decroissance` |
| warmup | A | `warmup` |
| one-cycle | A | `one-cycle` |
| régularisation (regularization) | B | `regularisation-l2` |
| weight decay | A | `l2-weight-decay` |
| dropout | A | `dropout` |
| early stopping | A | `arret-precoce` |
| lagrangien (Lagrangian) | B | `lagrangien` |
| conditions KKT (KKT conditions) | B | `conditions-kkt` |
| initialisation (initialization) | B | `initialisation-xavier` |
| batch norm, layer norm | A | `batch-norm` |
| seed | A | `repeter-essais` |

## Fil rouge et ancrage local

- **Situation** : une coopérative de vanille de Sambava, à Madagascar, veut prédire la perte de poids des gousses pendant le séchage, selon la chaleur et l'humidité. La courbe n'est pas une droite, et le modèle apprend mal. Tu cherches pourquoi, optimiseur par optimiseur.
- **Personnages** : Hery, préparateur de vanille, et Lalao, qui tient le cahier de séchage.
- **Données utilisées** : relevés de séchage fictifs et réalistes créés pour le cours (moins de 100 Ko), et des fonctions mathématiques simples en deux dimensions, pour voir les trajectoires.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 0.7-ex01 à ex04 | Le paysage de la perte | O1 | 1 | non |
| 0.7-ex05 à ex08 | Descendre, par lots ou par paquets | O2 | 1–2 | non |
| 0.7-ex09 à ex11 | Prendre de l'élan | O2 | 2 | non |
| 0.7-ex12 à ex16 | Adapter le pas à chaque paramètre | O3 | 2–3 | non |
| 0.7-ex17 à ex19 | Régler le taux d'apprentissage | O4 | 2 | non |
| 0.7-ex20 à ex22 | Freiner le modèle : la régularisation | O5 | 2 | non |
| 0.7-ex23 à ex25 | Optimiser sous contrainte | O6 | 2–3 | non |
| 0.7-ex26 à ex28 | Bien démarrer, garder le signal stable | O7 | 2–3 | non |
| 0.7-ex29 | Comparer des optimiseurs honnêtement | O8 | 2 | non |
| 0.7-ex30 | Exercice clé : implémenter et comparer les optimiseurs de zéro (TP 0.7) | O2, O3, O8 | 3 | oui → GRILLE.md (notebook comparatif et `README.md`) |

**Exercice clé (TP 0.7).** Les tests comparent chaque pas de SGD, momentum, Adam et AdamW à des valeurs calculées à la main, et vérifient qu'AdamW et Adam avec pénalité L2 donnent bien des résultats différents. La grille évalue la comparaison : protocole équitable, plusieurs graines, cas d'échec d'Adam démontré. Le réseau et son calcul de gradient sont fournis.

## Ressources matérielles

- **RAM maximale** : moins de 500 Mo (objectif, à mesurer à l'étape 2 du circuit).
- **Téléchargements** : aucun nouveau.
- **Temps de calcul le plus long** : la comparaison complète (4 optimiseurs, plusieurs graines) ; objectif de 5 minutes au plus sur 2 cœurs, à mesurer. Chaque test reste sous 30 secondes.
- **Dépendances nouvelles** : aucune (numpy et matplotlib sont installés en 0.4).
- **API payante** : aucune.

## Point de contrôle sécurité et éthique

Sans objet pour les données, qui sont fictives. Le chapitre 9 traite l'honnêteté d'une comparaison : ne pas régler avec soin sa méthode préférée et négliger les autres.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Dive into Deep Learning : optimisation](https://fr.d2l.ai/) | français | livre en ligne | gratuit en ligne | Le chapitre 9 couvre SGD, momentum, RMSProp et Adam avec du code. |
| [Mathematics for Machine Learning](https://mml-book.github.io/) | anglais | livre en PDF | gratuit en ligne | L'optimisation convexe et les multiplicateurs de Lagrange. |
| [Why Momentum Really Works](https://distill.pub/2017/momentum/) | anglais | article interactif | gratuit | Voir l'effet du momentum en bougeant des curseurs. |
| [An overview of gradient descent optimization algorithms](https://www.ruder.io/optimizing-gradient-descent/) | anglais | article | gratuit | Une vue d'ensemble claire des optimiseurs. |
| [Decoupled Weight Decay Regularization](https://arxiv.org/abs/1711.05101) | anglais | article de recherche | gratuit sur arXiv | L'article qui propose AdamW. |
| [Deep Learning](https://www.deeplearningbook.org/) | anglais | livre en ligne | gratuit en ligne | La régularisation et l'optimisation, traitées en profondeur. |

## Circuit

- [ ] 1. Fiche validée par le mainteneur — date :
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM (valide contre le schéma) — date :
- [ ] 6. Grille — date :
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| | | | | |

## Points à vérifier

- TODO(vérifier) : qualité de la traduction française de « Dive into Deep Learning » sur le chapitre d'optimisation.
- TODO(vérifier) : ordres de grandeur réalistes du séchage de la vanille (durée, perte de poids), avec une source.
- TODO(vérifier) : durée réelle de la comparaison complète sur un processeur à 2 cœurs.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
