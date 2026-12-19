---
id: "7.18"
titre: "Maintenir une flotte de scrapers"
parcours: "07-collecte-automatisation"
promesse: "Garder en vie des dizaines de scrapers quand les sites changent, sans y passer ses nuits."
question_saut: "Tu sais déjà détecter et réparer une casse de scraper avant que le client la voie ?"
qcm: true
prerequis: ["4.7", "7.3", "7.5"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.18 — Maintenir une flotte de scrapers

## Extrait du programme

- **Contenu** : Détection de casse, observabilité, réparation assistée et ses garde-fous, tests de non-régression par rejeu HAR, versions, incidents, post-mortems, SLA, runbooks
- **Exercice clé** : TP 7.18 : dix scrapers, trente jours simulés, cinq casses

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Classer les casses et connaître l'état de toute une flotte. | ex01 à ex03, qcm |
| O2 | Détecter une casse, même silencieuse, en moins de 24 heures. | ex04 à ex07, exercice clé (ex19), qcm |
| O3 | Protéger une flotte contre les régressions avec des tests de rejeu. | ex08 à ex10, qcm |
| O4 | Proposer une réparation automatique et la valider avant de l'appliquer. | ex11 à ex14, exercice clé (ex19), qcm |
| O5 | Conduire un incident, écrire un post-mortem et tenir un SLA. | ex15 à ex18, exercice clé (ex19), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Pourquoi un scraper casse | 3 |
| 2 | Voir la casse | 4 |
| 3 | Tester et versionner | 3 |
| 4 | Réparer avec des garde-fous | 4 |
| 5 | Incidents et engagements | 5 |

## Notions, dans l'ordre

Le module 4.7 a appris à observer un service et le module 7.5 a montré des scrapers qui se réparent. Ici, on tient une flotte dans la durée : voir la casse, réparer avec des garde-fous, gérer l'incident, puis tenir un engagement.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `familles-de-casses` | Les familles de casses : structure, accès, contenu, code | O1 |
| 1 | `casse-silencieuse` | La casse silencieuse : des données, mais fausses | O1 |
| 1 | `inventaire-flotte` | L'inventaire : qui, quoi, pour qui, depuis quand | O1 |
| 1 | `scrapers-communs` | Ce que tous les scrapers partagent, ce qui reste propre à chacun | O1 |
| 1 | `mesurer-la-maintenance` | Mesurer la maintenance : casses, heures, coût | O1 |
| 2 | `taux-remplissage-champs` | Le taux de remplissage de chaque champ | O2 |
| 2 | `page-temoin` | La page témoin : une page dont on connaît la réponse | O2 |
| 2 | `comparer-a-hier` | Comparer à hier : volume, valeurs, structure | O2 |
| 2 | `tableau-bord-flotte` | Le tableau de bord de la flotte | O2 |
| 2 | `alertes-utiles-flotte` | Des alertes peu nombreuses, avec un responsable | O2 |
| 3 | `rejeu-har` | Rejouer une visite enregistrée dans un fichier HAR | O3 |
| 3 | `nettoyer-har` | Nettoyer un HAR : cookies, jetons, données personnelles | O3 |
| 3 | `renouveler-enregistrements` | Renouveler les enregistrements sans cacher une casse | O3 |
| 3 | `versionner-scrapers` | Versionner un scraper et revenir en arrière | O3 |
| 3 | `deploiement-progressif-scraper` | Déployer d'abord sur un site, puis sur tous | O3 |
| 4 | `diagnostiquer-changement` | Trouver ce qui a changé entre deux pages | O4 |
| 4 | `selecteurs-resistants` | Des sélecteurs qui résistent mieux | O4 |
| 4 | `reparation-proposee` | Un modèle local propose un nouveau sélecteur | O4 |
| 4 | `valider-reparation` | Valider : pages témoins, tests de rejeu, accord humain | O4 |
| 4 | `quand-ne-pas-reparer` | Captcha ou refus : s'arrêter et chercher un accès légitime | O4 |
| 5 | `gravite-incident` | Classer la gravité et prévenir le client | O5 |
| 5 | `runbook-scraper` | Le runbook : une page par type de casse | O5 |
| 5 | `post-mortem-sans-blame` | Le post-mortem : chercher la cause, pas le coupable | O5 |
| 5 | `slo-sla-collecte` | SLO et SLA : promettre ce qu'on peut tenir | O5 |
| 5 | `retirer-un-scraper` | Retirer un scraper devenu inutile | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| flotte (fleet) | B | `inventaire-flotte` |
| HAR (HTTP Archive) | A | `rejeu-har` |
| régression (regression) | B | `rejeu-har` |
| runbook | A | `runbook-scraper` |
| post-mortem | A | `post-mortem-sans-blame` |
| SLO, SLA | A | `slo-sla-collecte` |
| self-healing | A | `reparation-proposee` |

## Fil rouge et ancrage local

- **Situation** : Un portail d'offres d'emploi de Libreville agrège dix sites. Un lundi, tous les salaires valent zéro depuis quatre jours et personne ne l'a vu. Les entreprises clientes appellent. Tu reprends la flotte.
- **Personnages** : Ornella, cheffe de produit ; Landry, seul développeur avant toi.
- **Données utilisées** : dix sites simulés qui changent selon un calendrier ; cinq casses en 30 jours simulés, dont une silencieuse.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.18-ex01 à ex03 | Pourquoi un scraper casse | O1 | 1 | non |
| 7.18-ex04 à ex07 | Voir la casse | O2 | 2 | non |
| 7.18-ex08 à ex10 | Tester et versionner | O3 | 2 | non |
| 7.18-ex11 à ex14 | Réparer avec des garde-fous | O4 | 3 | non |
| 7.18-ex15 à ex18 | Incidents et engagements | O5 | 3 | non |
| 7.18-ex19 | Exercice clé : tenir dix scrapers pendant trente jours simulés, avec cinq casses | O2, O4, O5 | 3 | oui → GRILLE.md (runbooks et post-mortem) |

L'exercice clé est le TP 7.18 du programme. Le calendrier des casses est tiré au hasard : il faut détecter, pas deviner.

## Épreuve de niveau expert

**Épreuve** : une réparation automatique passe tous les tests, puis écrit le prix barré à la place du prix réel. Expliquer pourquoi les tests l'ont laissée passer, corriger les données touchées, renforcer la validation et écrire le post-mortem.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Pourquoi un sélecteur qui renvoie un nombre n'est pas un sélecteur juste |
| Diagnostiquer | La casse, son début exact et les lignes touchées |
| Choisir | Réparer automatiquement, demander un accord ou arrêter, selon le risque |
| Implémenter | La validation renforcée, testée sur les casses passées |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Pages témoins et taux de remplissage | établie | autonome, en local |
| Tests par rejeu HAR | établie | autonome, en local |
| Réparation proposée par un LLM | récente, à valider | petit modèle local, accord humain |
| Réparation sans aucun contrôle | déconseillée | étudiée comme erreur |

## Ressources matérielles

- **RAM maximale** : 6 Go avec un petit modèle local ; 2 Go sans lui
- **Téléchargements** : un petit modèle, de 1 à 3 Go, une seule fois, déjà utilisé au module 7.5
- **Temps de calcul le plus long** : à mesurer à l'étape 2 ; l'horloge simulée permet de rejouer 30 jours en quelques minutes
- **Dépendances nouvelles** : playwright, prefect, prometheus-client
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Un fichier HAR contient souvent des cookies et des jetons : il est nettoyé avant d'entrer dans le dépôt.
- Un captcha ou un refus n'est pas une casse à réparer : la collecte s'arrête sur ce site.
- Un modèle qui propose du code ne l'applique jamais seul en production.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Google SRE, la culture du post-mortem](https://sre.google/sre-book/postmortem-culture/) | anglais | livre | lecture gratuite en ligne | Apprendre d'un incident sans chercher un coupable. |
| [PagerDuty, la réponse à incident](https://response.pagerduty.com/) | anglais | guide | accès libre | Les rôles et les étapes d'un incident. |
| [Playwright pour Python](https://playwright.dev/python/docs/intro) | anglais | documentation | accès libre | Enregistrer et rejouer une visite. |
| [OpenTelemetry pour Python](https://opentelemetry.io/docs/languages/python/) | anglais | documentation | accès libre | Suivre chaque scraper. |
| [Prefect](https://docs.prefect.io/) | anglais | documentation | accès libre | Planifier et relancer les collectes. |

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

- TODO(vérifier) : le petit modèle local à retenir pour proposer un sélecteur, avec sa taille et sa licence.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
