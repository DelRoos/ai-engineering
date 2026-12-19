---
id: "7.20"
titre: "Éthique appliquée et pratiques responsables"
parcours: "07-collecte-automatisation"
promesse: "Décider ce qu'on a le droit, et le devoir, de ne pas collecter, puis le prouver par une charte et un audit."
question_saut: "Tu sais déjà auditer une collecte et dire non à un projet, arguments à l'appui ?"
qcm: true
prerequis: ["7.7", "7.8", "7.13"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.20 — Éthique appliquée et pratiques responsables

## Extrait du programme

- **Contenu** : Charge imposée aux serveurs, robots.txt, consentement, souveraineté des données, impact social, réseaux de proxies résidentiels, alternatives à la collecte, transparence, charte, audit, études de cas (Clearview AI, Cambridge Analytica)
- **Exercice clé** : TP 7.20 : écrire une charte et auditer un projet

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Nommer les personnes touchées par une collecte et les effets sur elles. | ex01 à ex03, qcm |
| O2 | Évaluer le consentement et le risque pour les personnes. | ex04 à ex06, exercice clé (ex17), qcm |
| O3 | Tirer d'un cas réel les décisions qui auraient tout changé. | ex07 à ex09, qcm |
| O4 | Proposer une solution moins intrusive pour le même besoin. | ex10 à ex12, exercice clé (ex17), qcm |
| O5 | Écrire une charte et mener un audit fondé sur des preuves. | ex13 à ex16, exercice clé (ex17), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Qui paie le prix d'une collecte | 3 |
| 2 | Les personnes derrière les données | 3 |
| 3 | Apprendre des scandales | 3 |
| 4 | Faire autrement | 3 |
| 5 | Charte et audit | 5 |

## Notions, dans l'ordre

Le module 7.7 a traité la loi et le module 7.8 les protections. Ici, on pose la question suivante : c'est permis, mais est-ce juste ? On part des personnes touchées, on étudie des cas réels, puis on écrit une charte et on mène un audit.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `legal-mais-injuste` | Légal et pourtant injuste | O1 |
| 1 | `carte-personnes-touchees` | La carte des personnes touchées | O1 |
| 1 | `charge-d-un-petit-site` | Mesurer la charge imposée à un petit site | O1 |
| 1 | `sens-de-robots-txt` | robots.txt : ce que demande vraiment l'éditeur | O1 |
| 1 | `cout-environnement-collecte` | Le coût en énergie d'une collecte inutile | O1 |
| 2 | `public-n-est-pas-consenti` | Publié ne veut pas dire offert à tous les usages | O2 |
| 2 | `croiser-c-est-identifier` | Croiser deux jeux anodins peut identifier quelqu'un | O2 |
| 2 | `groupes-vulnerables` | Enfants, malades, réfugiés, militants : ce qui change | O2 |
| 2 | `souverainete-des-donnees` | La souveraineté : à qui profitent les données d'un pays | O2 |
| 2 | `langues-et-communautes` | Les données d'une communauté et d'une langue | O2 |
| 3 | `cas-clearview` | Clearview AI : des visages pris sur le web | O3 |
| 3 | `cas-cambridge-analytica` | Cambridge Analytica : un usage que personne n'avait accepté | O3 |
| 3 | `cas-donnees-sante` | Données de santé : quand l'anonymat ne tient pas | O3 |
| 3 | `proxies-a-l-insu` | Les proxies résidentiels installés à l'insu des gens | O3 |
| 3 | `petites-derives` | Les petites dérives, avant le scandale | O3 |
| 4 | `collecter-moins` | Collecter moins : partir de la question, pas de la source | O4 |
| 4 | `demander-et-partager` | Demander, payer, rendre quelque chose | O4 |
| 4 | `donnees-agregees` | Des chiffres agrégés à la place des personnes | O4 |
| 4 | `collecte-transparente` | S'annoncer : identité, but, contact, retrait | O4 |
| 4 | `dire-non-au-client` | Dire non à un client, et proposer autre chose | O4 |
| 5 | `charte-huit-dimensions` | Une charte en huit dimensions, vérifiable point par point | O5 |
| 5 | `methode-d-audit` | La méthode : périmètre, questions, preuves | O5 |
| 5 | `classer-les-problemes` | Classer un problème : gravité, probabilité, personnes touchées | O5 |
| 5 | `audit-prive-d-abord` | Prévenir les auteurs en privé avant de publier | O5 |
| 5 | `suivre-les-corrections` | Suivre les corrections et refaire l'audit | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| partie prenante (stakeholder) | B | `carte-personnes-touchees` |
| consentement (consent) | B | `public-n-est-pas-consenti` |
| réidentification (re-identification) | B | `croiser-c-est-identifier` |
| souveraineté des données (data sovereignty) | B | `souverainete-des-donnees` |
| audit | B | `methode-d-audit` |
| divulgation responsable (responsible disclosure) | B | `audit-prive-d-abord` |

## Fil rouge et ancrage local

- **Situation** : Une entreprise de Ouagadougou te propose un bon contrat : collecter les profils publics de commerçants pour noter leur solvabilité. Tout paraît légal. Tu dois décider si tu acceptes, à quelles conditions, et l'écrire.
- **Personnages** : Wendpanga, directeur commercial ; Salimata, commerçante dont le profil serait collecté.
- **Données utilisées** : dossiers de cas publics et datés ; un projet de collecte fictif à auditer est fourni.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.20-ex01 à ex03 | Qui paie le prix d'une collecte | O1 | 1 | non |
| 7.20-ex04 à ex06 | Les personnes derrière les données | O2 | 2 | non |
| 7.20-ex07 à ex09 | Apprendre des scandales | O3 | 2 | non |
| 7.20-ex10 à ex12 | Faire autrement | O4 | 2 | non |
| 7.20-ex13 à ex16 | Charte et audit | O5 | 3 | non |
| 7.20-ex17 | Exercice clé : écrire une charte et auditer un projet | O2, O4, O5 | 3 | oui → GRILLE.md (CHARTE.md et AUDIT.md) |

L'exercice clé est le TP 7.20 du programme. Sans pair disponible, on audite un projet open source ou le projet fictif fourni.

## Épreuve de niveau expert

**Épreuve** : un projet respecte la loi et sa propre charte, mais des personnes s'en plaignent. Comprendre le tort causé, trouver ce que la charte ne voyait pas, proposer une solution praticable et corriger la charte.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Ce qui sépare le permis, l'acceptable et le juste |
| Diagnostiquer | Le tort, les personnes touchées et la preuve |
| Choisir | Une réponse au besoin du client qui réduit le tort |
| Implémenter | Une charte corrigée, dont chaque point se vérifie |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Analyse des personnes touchées | établie | autonome, sur un cas fictif |
| Audit fondé sur des preuves | établie | autonome |
| Données agrégées | établie, protège mal les petits groupes | expérience en local |
| Autorégulation par une charte | utile, sans force de loi | rédaction et test |

## Ressources matérielles

- **RAM maximale** : moins de 1 Go
- **Téléchargements** : aucun ; les dossiers de cas sont dans le dépôt
- **Temps de calcul le plus long** : sans objet
- **Dépendances nouvelles** : aucune
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Un audit peut nuire : les problèmes graves sont signalés en privé, et les personnes ne sont jamais nommées sans accord.
- Ce module ne remplace pas l'avis d'un juriste.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [CNIL](https://www.cnil.fr/fr) | français | guides | accès libre | Des guides clairs sur les données personnelles. |
| [Datasheets for Datasets](https://arxiv.org/abs/1803.09010) | anglais | article | accès libre | Des questions à poser à tout jeu de données. |
| [RFC 9309 : Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309) | anglais | norme | accès libre | Ce que demande un éditeur. |
| [Masakhane](https://www.masakhane.io/) | anglais | communauté | accès libre | Des données construites avec les communautés. |
| [CCBot, le robot de Common Crawl](https://commoncrawl.org/ccbot) | anglais | documentation | accès libre | Un exemple de robot qui se présente et explique comment le refuser. |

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

- TODO(vérifier) : les faits des cas étudiés (Clearview AI, Cambridge Analytica, santé) : dates, sanctions et sources officielles à lire avant d'écrire.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
