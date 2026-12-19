---
id: "7.15"
titre: "Qualité, contrats et tests de données à l'échelle"
parcours: "07-collecte-automatisation"
promesse: "Repérer une donnée fausse avant le client, et arrêter le pipeline au bon moment."
question_saut: "Tu sais déjà mettre une donnée sous contrat et arrêter un pipeline quand elle devient fausse ?"
qcm: true
prerequis: ["7.2", "7.11"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.15 — Qualité, contrats et tests de données à l'échelle

## Extrait du programme

- **Contenu** : Contrats de données (Pandera, Great Expectations, Soda), tests de données, profilage, anomalies et dérive, évolution de schéma, datasheets, métriques de qualité, alertes, quarantaine et remédiation
- **Exercice clé** : TP 7.15 : un pipeline qui s'arrête quand la donnée devient fausse

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Traduire le besoin d'un client en mesures de qualité. | ex01 à ex03, qcm |
| O2 | Écrire un contrat de données et gérer ses versions. | ex04 à ex07, exercice clé (ex19), qcm |
| O3 | Tester chaque étage d'un pipeline sur de gros volumes. | ex08 à ex11, exercice clé (ex19), qcm |
| O4 | Détecter une dérive ou une anomalie sans crouler sous les alertes. | ex12 à ex14, qcm |
| O5 | Mettre en quarantaine, corriger et publier l'état de la donnée. | ex15 à ex18, exercice clé (ex19), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Définir la qualité | 3 |
| 2 | Le contrat de données | 4 |
| 3 | Tester à l'échelle | 4 |
| 4 | Profiler et repérer l'anormal | 3 |
| 5 | Réagir et documenter | 5 |

## Notions, dans l'ordre

Le module 7.2 a validé un site avec Pandera, et le module 7.11 a donné une origine à chaque ligne. Ici, on passe à l'échelle : un contrat partagé, des tests à chaque étage, des anomalies repérées par la statistique, puis des décisions automatiques.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `dimensions-qualite` | Complète, exacte, fraîche, cohérente, unique : cinq questions | O1 |
| 1 | `qualite-selon-usage` | Assez bonne pour quoi ? La qualité dépend de l'usage | O1 |
| 1 | `erreurs-silencieuses` | L'erreur silencieuse : tout est vert et tout est faux | O1 |
| 1 | `indicateurs-qualite` | Des indicateurs que le client comprend | O1 |
| 1 | `echantillon-verifie-main` | Vérifier à la main un échantillon tiré au hasard | O1 |
| 2 | `contenu-d-un-contrat` | Ce que dit un contrat : schéma, sens, fraîcheur, responsable | O2 |
| 2 | `contrat-pandera` | L'écrire avec Pandera | O2 |
| 2 | `contrat-great-expectations-soda` | Great Expectations et Soda : autres outils, même idée | O2 |
| 2 | `changement-compatible` | Changement compatible ou cassant | O2 |
| 2 | `negocier-contrat` | Négocier le contrat avec ceux qui lisent la donnée | O2 |
| 3 | `tests-schema-valeurs` | Types, bornes, formats, valeurs permises | O3 |
| 3 | `tests-entre-colonnes` | Les règles entre colonnes et entre tables | O3 |
| 3 | `tests-sans-tout-charger` | Tester 100 000 lignes sans tout charger en mémoire | O3 |
| 3 | `donnees-corrompues-expres` | Corrompre exprès pour vérifier que les tests voient | O3 |
| 3 | `tests-en-ci-donnees` | Les tests de données dans la CI et dans le pipeline | O3 |
| 4 | `profiler-un-jeu` | Profiler : la carte d'identité d'un jeu de données | O4 |
| 4 | `anomalie-de-volume` | Le volume qui chute ou qui double | O4 |
| 4 | `derive-des-valeurs` | La dérive des valeurs : comparer aujourd'hui à hier | O4 |
| 4 | `saisons-et-fetes` | Ramadan, rentrée, récolte : l'anormal qui est normal | O4 |
| 4 | `trop-d-alertes` | Régler les seuils pour que les alertes restent lues | O4 |
| 5 | `arreter-ou-continuer` | Arrêter, avertir ou continuer : décider à l'avance | O5 |
| 5 | `quarantaine` | La quarantaine : isoler sans jeter | O5 |
| 5 | `corriger-et-rejouer` | Corriger la cause, puis rejouer le lot | O5 |
| 5 | `datasheet-collecte` | La datasheet : origine, limites, usages déconseillés | O5 |
| 5 | `rapport-qualite-client` | Le rapport de qualité envoyé au client | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| contrat de données (data contract) | B | `contenu-d-un-contrat` |
| profilage (data profiling) | B | `profiler-un-jeu` |
| dérive (drift) | B | `derive-des-valeurs` |
| quarantaine (quarantine) | B | `quarantaine` |
| datasheet | A | `datasheet-collecte` |
| breaking change | A | `changement-compatible` |

## Fil rouge et ancrage local

- **Situation** : Un observatoire des prix de Bamako publie chaque lundi le panier de la ménagère. Un lundi, l'huile est affichée dix fois trop cher, à cause d'une virgule. Une radio reprend le chiffre. Tu construis les contrôles qui auraient arrêté l'erreur.
- **Personnages** : Fatoumata, statisticienne ; Modibo, responsable de la publication.
- **Données utilisées** : 100 000 produits fictifs, avec des corruptions connues ajoutées par un script à graine fixe.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.15-ex01 à ex03 | Définir la qualité | O1 | 1 | non |
| 7.15-ex04 à ex07 | Le contrat de données | O2 | 2 | non |
| 7.15-ex08 à ex11 | Tester à l'échelle | O3 | 2 | non |
| 7.15-ex12 à ex14 | Profiler et repérer l'anormal | O4 | 2 | non |
| 7.15-ex15 à ex18 | Réagir et documenter | O5 | 3 | non |
| 7.15-ex19 | Exercice clé : un pipeline qui s'arrête quand la donnée devient fausse | O2, O3, O5 | 3 | oui → GRILLE.md (datasheet et rapport de qualité) |

L'exercice clé est le TP 7.15 du programme. Les corruptions sont tirées au hasard : coder les réponses en dur ne marche pas.

## Épreuve de niveau expert

**Épreuve** : tous les tests passent, mais le client dit que les chiffres sont faux. Trouver l'erreur silencieuse par le profilage et un contrôle à la main, ajouter le test qui manquait, puis régler le seuil d'arrêt.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Pourquoi une donnée valide pour le schéma peut être fausse |
| Diagnostiquer | L'erreur silencieuse, trouvée et datée grâce à l'historique |
| Choisir | Arrêter, avertir ou mettre en quarantaine, selon le coût pour le lecteur |
| Implémenter | Le contrat, les tests et les alertes, prouvés par des corruptions au hasard |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Contrats et tests avec Pandera | établie | autonome, en local |
| Great Expectations et Soda | établie | un exemple de chaque, puis comparaison |
| Détection statistique d'anomalies | établie, sensible aux réglages | données simulées avec saisons |
| Datasheets for Datasets | établie en recherche, adoption inégale | rédaction guidée |

## Ressources matérielles

- **RAM maximale** : 2 Go
- **Téléchargements** : bibliothèques, moins de 500 Mo ; taille à relever à l'étape 2
- **Temps de calcul le plus long** : moins d'une minute pour 100 000 lignes, à confirmer
- **Dépendances nouvelles** : pandera, polars, great-expectations (option), soda (option)
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- La quarantaine peut contenir des données personnelles : mêmes règles d'accès et de conservation que le reste.
- Une donnée fausse publiée fait du tort : le module montre comment corriger publiquement, sans cacher l'erreur.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Pandera](https://pandera.readthedocs.io/) | anglais | documentation | accès libre | Écrire un contrat en Python. |
| [Great Expectations](https://docs.greatexpectations.io/) | anglais | documentation | accès libre | Une autre façon d'exprimer les attentes. |
| [Soda](https://docs.soda.io/) | anglais | documentation | accès libre | Des contrôles écrits hors du code. |
| [Datasheets for Datasets](https://arxiv.org/abs/1803.09010) | anglais | article | accès libre | Le modèle de fiche de Gebru et ses collègues. |
| [DuckDB et Parquet](https://duckdb.org/docs/stable/data/parquet/overview) | anglais | documentation | accès libre | Contrôler de gros fichiers sans les charger. |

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

- TODO(vérifier) : les fonctions gratuites de Soda et de Great Expectations à la date du cours.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
