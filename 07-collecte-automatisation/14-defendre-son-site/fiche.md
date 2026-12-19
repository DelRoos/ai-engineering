---
id: "7.14"
titre: "Défendre son propre site"
parcours: "07-collecte-automatisation"
promesse: "Protéger un site contre la collecte abusive sans bloquer les clients ni les bons robots."
question_saut: "Tu sais déjà protéger un site contre les robots abusifs et mesurer les clients bloqués à tort ?"
qcm: true
prerequis: ["7.13"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.14 — Défendre son propre site

## Extrait du programme

- **Contenu** : Rate limiting, pare-feu applicatif (ModSecurity, OWASP CRS), honeypots, vérification des robots (robots.txt, reverse DNS, plages d'IP, Web Bot Auth), attestation et preuve de travail, surveillance, réponse à incident, faux positifs
- **Exercice clé** : TP 7.14 : protéger une boutique sans bloquer ses clients

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Décrire la menace et fixer ce qu'une défense doit atteindre. | ex01 à ex03, qcm |
| O2 | Régler une limite de débit juste pour les clients. | ex04 à ex06, exercice clé (ex19), qcm |
| O3 | Configurer un pare-feu et un piège sans gêner les visiteurs. | ex07 à ex10, qcm |
| O4 | Vérifier l'identité d'un robot qui se présente comme légitime. | ex11 à ex14, exercice clé (ex19), qcm |
| O5 | Surveiller les défenses et conduire une réponse à incident. | ex15 à ex18, exercice clé (ex19), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Savoir ce qu'on protège | 3 |
| 2 | Limiter le débit | 3 |
| 3 | Filtrer et piéger | 4 |
| 4 | Reconnaître les bons robots | 4 |
| 5 | Surveiller et réagir | 5 |

## Notions, dans l'ordre

Le module 7.8 a donné les grandes règles de protection, et le module 7.13 a montré les signaux. Ici, on construit une défense complète, couche par couche. À chaque couche, on mesure deux choses : l'abus arrêté et les clients gênés.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `inventaire-a-proteger` | Ce qui a de la valeur sur un site : prix, comptes, calcul, contenu | O1 |
| 1 | `trois-types-de-robots` | Robot utile, robot maladroit, robot abusif | O1 |
| 1 | `lire-ses-journaux` | Lire ses journaux : qui vient, à quel rythme, pour quoi | O1 |
| 1 | `mesurer-avant-defendre` | Mesurer avant de défendre : trafic, coût, abus | O1 |
| 1 | `defense-en-couches` | La défense en couches : aucune mesure ne suffit seule | O1 |
| 2 | `algorithmes-limite-debit` | Fenêtre fixe, fenêtre glissante, token bucket | O2 |
| 2 | `limiter-par-quoi` | Limiter par adresse, par compte, par clé ou par route | O2 |
| 2 | `reponse-429-utile` | Une réponse 429 utile : Retry-After et message clair | O2 |
| 2 | `limites-reseaux-partages` | Ne pas bloquer tout un quartier derrière une seule adresse | O2 |
| 2 | `cache-et-api-publique` | Servir moins cher : cache, export, API publique | O2 |
| 3 | `modsecurity-crs` | ModSecurity et les règles OWASP CRS | O3 |
| 3 | `regles-en-observation` | Faire tourner une règle en observation avant de bloquer | O3 |
| 3 | `honeypot-lien-cache` | Le honeypot : un lien que seuls les robots suivent | O3 |
| 3 | `pieges-accessibles` | Un piège qui épargne les lecteurs d'écran et les bons robots | O3 |
| 3 | `defi-en-dernier` | Le défi en dernier recours, avec une solution accessible | O3 |
| 4 | `robots-txt-portee` | robots.txt : une demande claire, pas une serrure | O4 |
| 4 | `verifier-reverse-dns` | Vérifier un moteur de recherche par le reverse DNS | O4 |
| 4 | `plages-ip-publiees` | Les plages d'adresses publiées par les exploitants | O4 |
| 4 | `verifier-signature-robot` | Vérifier une signature Web Bot Auth en local | O4 |
| 4 | `politique-robots-ia` | Choisir et publier sa politique envers les robots d'IA | O4 |
| 4 | `jetons-de-controle` | Robot ou simple jeton de contrôle : l'exemple de Google-Extended | O4 |
| 5 | `tableau-bord-defense` | Le tableau de bord : abus arrêté, clients gênés, coût | O5 |
| 5 | `taux-faux-positifs` | Mesurer les clients bloqués à tort | O5 |
| 5 | `alerte-pic-trafic` | Distinguer un succès, une attaque et un robot mal réglé | O5 |
| 5 | `repondre-incident-collecte` | La réponse à incident : contenir, prévenir, réparer, apprendre | O5 |
| 5 | `contacter-exploitant` | Écrire à l'exploitant d'un robot trop pressant | O5 |
| 5 | `donnees-des-visiteurs` | Ce qu'on a le droit de garder sur ses visiteurs | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| rate limiting | A | `algorithmes-limite-debit` |
| honeypot | A | `honeypot-lien-cache` |
| reverse DNS | A | `verifier-reverse-dns` |
| WAF (web application firewall) | A | `modsecurity-crs` |
| faux positif (false positive) | B | `taux-faux-positifs` |
| réponse à incident (incident response) | B | `repondre-incident-collecte` |

## Fil rouge et ancrage local

- **Situation** : Une boutique en ligne de Saint-Louis, au Sénégal, vend du tissu. Chaque nuit, un robot copie son catalogue et le site ralentit. La première défense installée a bloqué un opérateur mobile entier : les ventes ont chuté. Tu reprends le travail proprement.
- **Personnages** : Coumba, propriétaire de la boutique ; Ibrahima, développeur.
- **Données utilisées** : boutique FastAPI de démonstration, catalogue fictif, trafic de clients et de robots simulé.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.14-ex01 à ex03 | Savoir ce qu'on protège | O1 | 1 | non |
| 7.14-ex04 à ex06 | Limiter le débit | O2 | 2 | non |
| 7.14-ex07 à ex10 | Filtrer et piéger | O3 | 2 | non |
| 7.14-ex11 à ex14 | Reconnaître les bons robots | O4 | 3 | non |
| 7.14-ex15 à ex18 | Surveiller et réagir | O5 | 3 | non |
| 7.14-ex19 | Exercice clé : protéger une boutique sans bloquer ses clients | O2, O4, O5 | 3 | oui → GRILLE.md (plan de réponse à incident) |

L'exercice clé est le TP 7.14 du programme : cinq défenses, trois types de robots, et moins de 1 % de clients bloqués à tort.

## Épreuve de niveau expert

**Épreuve** : la direction veut « bloquer tous les robots ». Montrer les conséquences sur le référencement et les clients, proposer une politique graduée, puis la prouver par des mesures avant et après.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Ce que chaque couche arrête, et ce qu'elle laisse passer |
| Diagnostiquer | La règle responsable des clients bloqués à tort, trouvée dans les journaux |
| Choisir | Une politique par type de robot, avec ses coûts pour les clients |
| Implémenter | Cinq défenses mesurées, et un retour arrière testé |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Limite de débit et cache | établie | autonome, en local |
| ModSecurity et OWASP CRS | établie | autonome, en local avec Docker |
| Reverse DNS et plages d'adresses | établie | exemples enregistrés |
| Web Bot Auth | norme en cours à l'IETF | expérience réduite en local |

## Ressources matérielles

- **RAM maximale** : 2 Go
- **Téléchargements** : une image Docker avec ModSecurity, quelques centaines de Mo, une seule fois
- **Temps de calcul le plus long** : quelques minutes de trafic simulé
- **Dépendances nouvelles** : fastapi, redis, prometheus-client
- **API payante** : aucune ; les protections commerciales sont décrites, jamais exigées

## Point de contrôle sécurité et éthique

- La défense reste passive : aucune contre-attaque, aucun piège qui abîme la machine d'un visiteur.
- Les journaux contiennent des données personnelles (adresses IP) : durée de conservation courte et accès limité.
- Le trafic abusif est simulé sur sa propre machine, jamais envoyé à un tiers.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [OWASP Core Rule Set](https://coreruleset.org/docs/) | anglais | documentation | accès libre | Installer et régler des règles ouvertes. |
| [RFC 9309 : Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309) | anglais | norme | accès libre | Ce que robots.txt dit, et ce qu'il ne garantit pas. |
| [Google, vérifier ses robots](https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot) | anglais | documentation | accès libre | La méthode du reverse DNS. |
| [Google-Extended](https://developers.google.com/crawling/docs/google-extended) | anglais | documentation | accès libre | Un jeton de contrôle, sans robot séparé. |
| [OpenAI, ses robots](https://platform.openai.com/docs/bots) | anglais | documentation | accès libre | Les robots d'une entreprise d'IA et leurs adresses. |
| [Web Bot Auth, groupe de travail IETF](https://datatracker.ietf.org/wg/webbotauth/about/) | anglais | norme en cours | accès libre | La signature des robots. |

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

- TODO(vérifier) : l'état du groupe Web Bot Auth à la date du cours.
- TODO(vérifier) : l'image Docker ModSecurity et CRS à retenir, avec sa version.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
