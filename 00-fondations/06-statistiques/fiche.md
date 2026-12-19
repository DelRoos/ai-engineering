---
id: "0.6"
titre: "Théorie de l'apprentissage et statistiques inférentielles"
parcours: "00-fondations"
promesse: "Savoir si un résultat est solide ou dû au hasard : mesurer l'incertitude d'un score, comparer deux modèles honnêtement et calculer combien d'exemples il te faut."
question_saut: "Tu sais déjà comparer deux modèles avec un intervalle de confiance et un calcul de puissance ?"
qcm: true
prerequis: ["0.3", "0.4"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 0.6 — Théorie de l'apprentissage et statistiques inférentielles

## Extrait du programme

- **Contenu** : Entropie, entropie croisée, divergence KL ; biais-variance formalisé, décomposition de l'erreur, généralisation ; intervalles de confiance (bootstrap, Student, Wilson), tests d'hypothèses, puissance statistique, tests multiples (Bonferroni, Benjamini-Hochberg) ; taille d'échantillon ; biais d'échantillonnage, de sélection et de mesure ; introduction à l'inférence causale (corrélation et causalité, do-calculus, contrefactuels)
- **Exercice clé** : TP 0.6 : rapport de validation statistique d'un classifieur

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Calculer et interpréter l'entropie, l'entropie croisée et la divergence KL entre deux distributions. | ex01 à ex03, qcm |
| O2 | Décomposer l'erreur d'un modèle en biais, variance et bruit, et le montrer par simulation. | ex04 à ex07, qcm |
| O3 | Construire un intervalle de confiance adapté (Student, Wilson, bootstrap) et l'interpréter sans erreur. | ex08 à ex12, ex30, exercice clé (ex31), qcm |
| O4 | Choisir et appliquer le bon test pour comparer deux modèles, et corriger des tests multiples. | ex13 à ex16, ex21 à ex23, ex30, exercice clé (ex31), qcm |
| O5 | Calculer la puissance d'un test et la taille d'échantillon nécessaire pour détecter un effet. | ex17 à ex20, ex30, exercice clé (ex31), qcm |
| O6 | Repérer un biais d'échantillonnage, de sélection ou de mesure dans un jeu de données. | ex24 à ex26, qcm |
| O7 | Distinguer corrélation et causalité avec un graphe causal, et expliquer une intervention et un contrefactuel. | ex27 à ex29, qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | L'information et la surprise | 3 |
| 2 | D'où vient l'erreur d'un modèle | 4 |
| 3 | Mesurer l'incertitude | 5 |
| 4 | Comparer deux modèles | 4 |
| 5 | Combien d'exemples faut-il ? | 4 |
| 6 | Tester beaucoup de choses à la fois | 3 |
| 7 | Quand les données trompent | 3 |
| 8 | Cause ou coïncidence | 3 |
| 9 | Le rapport de validation | 2 |

## Notions, dans l'ordre

Le module 0.4 a donné l'intuition de l'entropie, de l'intervalle de confiance et du test d'hypothèse. Ce module les reprend pour **décider** : quelle méthode, sur combien d'exemples, avec quel risque de se tromper. Chaque chapitre commence par un court rappel et un renvoi vers 0.4.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `surprise` | Un événement rare informe plus : mesurer la surprise | O1 |
| 1 | `entropie-message` | L'entropie : la longueur moyenne du meilleur message | O1 |
| 1 | `cout-entropie-croisee` | L'entropie croisée : le prix d'une mauvaise prédiction | O1 |
| 1 | `divergence-kl` | La divergence KL : l'écart entre deux distributions | O1 |
| 1 | `information-mutuelle` | L'information mutuelle : ce qu'une variable dit d'une autre | O1 |
| 2 | `risque-empirique` | L'erreur mesurée et l'erreur réelle | O2 |
| 2 | `erreur-irreductible` | Le bruit : l'erreur que personne ne peut supprimer | O2 |
| 2 | `decomposition-erreur` | Biais, variance et bruit : la décomposition de l'erreur | O2 |
| 2 | `simuler-biais-variance` | Voir le biais et la variance en simulant 200 jeux de données | O2 |
| 2 | `capacite-modele` | La capacité d'un modèle : combien de formes il peut prendre | O2 |
| 2 | `borne-generalisation` | Ce que la théorie promet sur la généralisation | O2 |
| 3 | `estimateur` | Un score est une estimation | O3 |
| 3 | `erreur-standard` | L'erreur standard : de combien un score peut bouger | O3 |
| 3 | `intervalle-student` | L'intervalle de Student pour une moyenne | O3 |
| 3 | `intervalle-wilson` | L'intervalle de Wilson pour une proportion | O3 |
| 3 | `bootstrap` | Le bootstrap : rééchantillonner ses propres données | O3 |
| 3 | `bootstrap-metrique` | Un intervalle autour de n'importe quelle métrique | O3 |
| 3 | `lire-intervalle` | Ce qu'un intervalle à 95 % veut dire, et ce qu'il ne dit pas | O3 |
| 4 | `choisir-test` | Quel test pour quelle question ? | O4 |
| 4 | `test-student` | Comparer deux moyennes : le test de Student | O4 |
| 4 | `donnees-appariees` | Les mêmes exemples pour deux modèles : des données appariées | O4 |
| 4 | `mcnemar` | Comparer deux classifieurs : le test de McNemar | O4 |
| 4 | `bootstrap-apparie` | Le bootstrap apparié | O4 |
| 4 | `significatif-utile` | Significatif ne veut pas dire utile | O4 |
| 5 | `deux-erreurs` | Fausse alerte ou effet raté : les deux erreurs d'un test | O5 |
| 5 | `puissance` | La puissance : la chance de voir un effet qui existe | O5 |
| 5 | `effet-minimal` | Le plus petit effet qui t'intéresse | O5 |
| 5 | `taille-echantillon` | Calculer la taille d'échantillon | O5 |
| 5 | `puissance-simulation` | Estimer la puissance par simulation | O5 |
| 5 | `trente-exemples` | Pourquoi 30 exemples ne suffisent presque jamais | O5 |
| 6 | `risque-global` | Vingt tests, une fausse découverte | O4 |
| 6 | `bonferroni` | La correction de Bonferroni | O4 |
| 6 | `benjamini-hochberg` | Benjamini-Hochberg : contrôler les fausses découvertes | O4 |
| 6 | `regarder-trop-tot` | Regarder les résultats trop tôt | O4 |
| 6 | `plan-analyse` | Écrire son plan d'analyse avant de mesurer | O4 |
| 7 | `biais-echantillonnage` | Interroger les mauvaises personnes : le biais d'échantillonnage | O6 |
| 7 | `biais-selection` | Les absents du fichier : biais de sélection et du survivant | O6 |
| 7 | `biais-mesure` | Un instrument qui se trompe toujours pareil : le biais de mesure | O6 |
| 7 | `donnees-dependantes` | Des exemples qui se ressemblent trop : les données dépendantes | O6 |
| 7 | `paradoxe-simpson` | Le paradoxe de Simpson | O6 |
| 8 | `facteur-confusion` | Le facteur caché derrière une corrélation | O7 |
| 8 | `graphe-causal` | Dessiner ses hypothèses : le graphe causal | O7 |
| 8 | `essai-randomise` | L'expérience aléatoire : la preuve la plus solide | O7 |
| 8 | `intervention-do` | Observer ou intervenir : l'opérateur do | O7 |
| 8 | `ajustement` | Ajuster sur le bon facteur | O7 |
| 8 | `collisionneur` | Le piège du collisionneur : ajuster sur le mauvais facteur | O7 |
| 8 | `contrefactuel` | Que se serait-il passé sinon ? Le contrefactuel | O7 |
| 9 | `modeles-fournis` | Deux classifieurs fournis : s'en servir sans les étudier | O4 |
| 9 | `protocole-comparaison` | Fixer le protocole avant de lancer les calculs | O4 |
| 9 | `script-puissance` | Un script réutilisable pour la taille d'échantillon | O5 |
| 9 | `rapport-statistique` | Écrire un rapport qui montre l'incertitude | O3 |
| 9 | `refuser-conclure` | Savoir dire « on ne peut pas conclure » | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| entropie (entropy) | B | `entropie-message` |
| entropie croisée (cross-entropy) | B | `cout-entropie-croisee` |
| divergence KL (KL divergence) | A | `divergence-kl` |
| information mutuelle (mutual information) | B | `information-mutuelle` |
| biais, variance (bias, variance) | B | `decomposition-erreur` |
| généralisation (generalization) | B | `borne-generalisation` |
| estimateur (estimator) | B | `estimateur` |
| erreur standard (standard error) | B | `erreur-standard` |
| intervalle de confiance (confidence interval) | B | `intervalle-student` |
| bootstrap | A | `bootstrap` |
| données appariées (paired data) | B | `donnees-appariees` |
| test de McNemar | B | `mcnemar` |
| puissance statistique (power) | B | `puissance` |
| taille d'échantillon (sample size) | B | `taille-echantillon` |
| correction de Bonferroni | B | `bonferroni` |
| false discovery rate (FDR) | A | `benjamini-hochberg` |
| biais de sélection (selection bias) | B | `biais-selection` |
| facteur de confusion (confounder) | A | `facteur-confusion` |
| graphe causal (causal graph, DAG) | B | `graphe-causal` |
| do-calculus | A | `intervention-do` |
| contrefactuel (counterfactual) | B | `contrefactuel` |

## Fil rouge et ancrage local

- **Situation** : une laiterie de Ségou, au Mali, teste deux modèles qui repèrent le lait avarié à partir de mesures simples. Le second affiche 3 points de mieux sur 30 bidons. Faut-il payer son installation ? Tu apprends à répondre avec des chiffres, et à dire quand on ne peut pas encore répondre.
- **Personnages** : Fatoumata, responsable qualité de la laiterie, et Moussa, qui défend le nouveau modèle.
- **Données utilisées** : mesures de lait fictives et réalistes créées pour le cours (moins de 100 Ko). Pour l'exercice clé, un jeu de données réel livré avec scikit-learn (cancer du sein du Wisconsin, 569 exemples), donc sans téléchargement supplémentaire.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 0.6-ex01 à ex03 | L'information et la surprise | O1 | 1 | non |
| 0.6-ex04 à ex07 | D'où vient l'erreur d'un modèle | O2 | 1–2 | non |
| 0.6-ex08 à ex12 | Mesurer l'incertitude | O3 | 2 | non |
| 0.6-ex13 à ex16 | Comparer deux modèles | O4 | 2 | non |
| 0.6-ex17 à ex20 | Combien d'exemples faut-il ? | O5 | 2–3 | non |
| 0.6-ex21 à ex23 | Tester beaucoup de choses à la fois | O4 | 2–3 | non |
| 0.6-ex24 à ex26 | Quand les données trompent | O6 | 2 | non |
| 0.6-ex27 à ex29 | Cause ou coïncidence | O7 | 2–3 | non |
| 0.6-ex30 | Le rapport de validation | O3, O4, O5 | 2 | non |
| 0.6-ex31 | Exercice clé : rapport de validation statistique d'un classifieur (TP 0.6) | O3, O4, O5 | 3 | oui → GRILLE.md (`REPORT.md`) |

**Exercice clé (TP 0.6).** Les tests vérifient `power_analysis.py` et les fonctions d'intervalle et de comparaison, sur des cas dont la réponse est connue. La grille évalue `REPORT.md` : intervalle autour de chaque score, taille d'échantillon justifiée, refus de conclure sur 30 exemples. Le code d'entraînement de la régression logistique et de la random forest est fourni : ces modèles sont enseignés en 1.5.

## Ressources matérielles

- **RAM maximale** : moins de 500 Mo (objectif, à mesurer à l'étape 2 du circuit).
- **Téléchargements** : scikit-learn et ses dépendances, une seule fois. TODO(vérifier) : taille.
- **Temps de calcul le plus long** : bootstrap de 10 000 rééchantillonnages, vectorisé avec NumPy ; moins de 30 secondes exigées par test.
- **Dépendances nouvelles** : scikit-learn ; scipy est déjà installé en 0.4.
- **API payante** : aucune.

## Point de contrôle sécurité et éthique

Un score sans incertitude peut faire adopter un modèle dangereux. Le chapitre 7 montre aussi comment un jeu de données oublie des groupes entiers de personnes. Le jeu de données réel est médical, public et sans identité : le cours rappelle que l'exercice ne produit pas un outil de diagnostic.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Think Stats, 3e édition](https://allendowney.github.io/ThinkStats/) | anglais | livre en ligne | Creative Commons, usage non commercial | La statistique par le code Python et la simulation. |
| [OpenIntro Statistics](https://www.openintro.org/book/os/) | anglais | livre en PDF | CC BY-SA | Intervalles, tests et puissance, avec des exercices. |
| [Causal Inference for the Brave and True](https://matheusfacure.github.io/python-causality-handbook/landing-page.html) | anglais | livre en ligne | gratuit, open source | L'inférence causale en Python, sur des cas concrets. |
| [An Introduction to Statistical Learning](https://www.statlearning.com/) | anglais | livre en PDF | gratuit en ligne | Le compromis biais-variance et le rééchantillonnage. |
| [Information Theory, Inference, and Learning Algorithms](https://www.inference.org.uk/mackay/itila/book.html) | anglais | livre en PDF | gratuit en ligne | Pour aller plus loin sur l'entropie et la divergence KL. |
| [scipy.stats.bootstrap](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.bootstrap.html) | anglais | documentation | gratuit | La fonction officielle, pour vérifier ton propre bootstrap. |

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

- TODO(vérifier) : taille installée de scikit-learn et de ses dépendances.
- TODO(vérifier) : licence du jeu de données du cancer du sein livré avec scikit-learn, à citer dans l'énoncé.
- TODO(vérifier) : mesures réalistes de qualité du lait (acidité, température) pour le jeu de données fictif.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
