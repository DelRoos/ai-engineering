---
id: "7.13"
titre: "Empreintes, détection et blocage : comprendre pour se défendre"
parcours: "07-collecte-automatisation"
promesse: "Comprendre comment un site reconnaît un robot, lire les indices d'un blocage et y répondre sans le contourner."
question_saut: "Tu sais déjà dire, preuves en main, quel signal a déclenché un blocage ?"
qcm: true
prerequis: ["0.8", "7.8"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Fiche du module 7.13 — Empreintes, détection et blocage : comprendre pour se défendre

## Extrait du programme

- **Contenu** : Empreintes TLS et HTTP/2 (JA3, JA4), empreinte du navigateur, détection de l'automatisation, comportement, réputation des IP, défis, pare-feu applicatifs, outils d'observation (Wireshark, mitmproxy sur ses propres applications, curl)
- **Exercice clé** : TP 7.13 : diagnostiquer cinq blocages simulés

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Lire une empreinte réseau et expliquer ce qu'elle prouve ou non. | ex01 à ex04, exercice clé (ex17), qcm |
| O2 | Expliquer les signaux qu'un navigateur donne à un site. | ex05 à ex07, qcm |
| O3 | Distinguer un blocage lié au rythme, au parcours ou à l'adresse IP. | ex08 à ex10, exercice clé (ex17), qcm |
| O4 | Décrire ce que vérifie un défi et lire la décision d'un pare-feu applicatif. | ex11 à ex13, qcm |
| O5 | Établir la cause d'un blocage par une expérience, et choisir une réponse légitime. | ex14 à ex16, exercice clé (ex17), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Ce que le réseau révèle | 4 |
| 2 | Ce que le navigateur révèle | 3 |
| 3 | Comportement et réputation | 3 |
| 4 | Défis et pare-feu | 3 |
| 5 | Diagnostiquer et répondre | 4 |

## Notions, dans l'ordre

Le module 7.8 a présenté les familles de protections. Ici, on les observe sur son propre réseau : on capture, on mesure, on compare. On suit le chemin d'une requête, du câble au navigateur, puis on apprend à conclure. Le contournement n'est pas enseigné.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `couches-d-une-requete` | Les couches d'une requête, et ce que chacune laisse voir | O1 |
| 1 | `poignee-de-main-tls` | La poignée de main TLS, observée avec Wireshark | O1 |
| 1 | `calcul-ja3-ja4` | Comment JA3 et JA4 se calculent à partir d'une capture | O1 |
| 1 | `empreinte-http2` | L'empreinte HTTP/2 : ordre des en-têtes et réglages | O1 |
| 1 | `limites-empreinte-reseau` | Une empreinte n'est pas une identité : partages et faux positifs | O1 |
| 2 | `signaux-navigateur` | Canvas, WebGL, polices, écran : pourquoi leur réunion est rare | O2 |
| 2 | `automatisation-visible` | Pourquoi un navigateur piloté se remarque | O2 |
| 2 | `coherence-des-signaux` | La cohérence : quand deux signaux se contredisent | O2 |
| 2 | `vie-privee-empreinte` | L'empreinte et la vie privée des visiteurs | O2 |
| 2 | `voir-sa-propre-empreinte` | Observer sa propre empreinte sur une page locale | O2 |
| 3 | `signal-rythme` | Le rythme : régulier, trop rapide, sans pause | O3 |
| 3 | `signal-parcours` | Le parcours : des pages qu'aucun humain n'enchaîne | O3 |
| 3 | `score-de-risque` | Le score de risque : plusieurs petits signaux, une décision | O3 |
| 3 | `reputation-reseau` | Réseau mobile, entreprise, centre de données : ce que dit une adresse | O3 |
| 3 | `adresse-partagee-afrique` | Des milliers d'abonnés derrière une adresse : le cas des réseaux mobiles africains | O3 |
| 4 | `defi-cote-serveur` | Un défi vu du serveur : émettre, vérifier, expirer | O4 |
| 4 | `preuve-de-travail` | La preuve de travail : un petit coût pour un, un grand pour mille | O4 |
| 4 | `accessibilite-defis` | Les défis et l'accessibilité : qui reste dehors | O4 |
| 4 | `fonctionnement-waf` | Le pare-feu applicatif : règles, score et action | O4 |
| 4 | `grands-acteurs-protection` | Les grands acteurs de la protection, et ce qu'ils publient | O4 |
| 5 | `lire-reponse-bloquee` | Codes, en-têtes, cookies, page reçue : relever les indices | O5 |
| 5 | `outils-observation` | curl, Wireshark, mitmproxy sur ses propres applications | O5 |
| 5 | `une-variable-a-la-fois` | Changer une seule chose à la fois, sur son propre site | O5 |
| 5 | `blocage-ou-panne` | Blocage, panne ou erreur de son propre code | O5 |
| 5 | `reponse-legitime` | Ralentir, s'identifier, demander, acheter ou renoncer | O5 |
| 5 | `rapport-diagnostic` | Écrire un diagnostic qu'un client peut lire | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| empreinte (fingerprint) | B | `calcul-ja3-ja4` |
| handshake | A | `poignee-de-main-tls` |
| headless | A | `automatisation-visible` |
| WAF (web application firewall) | A | `fonctionnement-waf` |
| proof of work | A | `preuve-de-travail` |
| faux positif (false positive) | B | `limites-empreinte-reseau` |

## Fil rouge et ancrage local

- **Situation** : Un service public de Lomé publie des avis de marchés. Depuis une mise à jour, l'outil de veille d'une association est bloqué, et des citoyens aussi. Tu aides les deux côtés à comprendre ce qui se passe.
- **Personnages** : Kossi, bénévole de l'association ; Akouvi, administratrice du site.
- **Données utilisées** : captures réseau et journaux produits sur un site local ; cinq blocages simulés, sans aucun site réel.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 7.13-ex01 à ex04 | Ce que le réseau révèle | O1 | 2 | non |
| 7.13-ex05 à ex07 | Ce que le navigateur révèle | O2 | 2 | non |
| 7.13-ex08 à ex10 | Comportement et réputation | O3 | 2 | non |
| 7.13-ex11 à ex13 | Défis et pare-feu | O4 | 2 | non |
| 7.13-ex14 à ex16 | Diagnostiquer et répondre | O5 | 3 | non |
| 7.13-ex17 | Exercice clé : diagnostiquer cinq blocages simulés | O1, O3, O5 | 3 | oui → GRILLE.md (rapport de diagnostic) |

L'exercice clé est le TP 7.13 du programme. Une réponse qui propose de contourner une protection fait échouer l'exercice.

## Épreuve de niveau expert

**Épreuve** : un sixième blocage arrive par moments, sans cause évidente. Poser des hypothèses, les départager par des expériences sur le site local, puis rendre un diagnostic avec son degré de certitude.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Expliquer | Ce que chaque signal prouve, et ce qu'il ne prouve pas |
| Diagnostiquer | La cause, isolée en changeant une seule variable à la fois |
| Choisir | Ralentir, s'identifier, demander un accès, acheter ou renoncer |
| Implémenter | Un diagnostic reproductible, avec captures et commandes |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Empreintes TLS (JA3, JA4) | établie | capture et calcul en local |
| Empreinte du navigateur | établie | observation de son propre navigateur |
| Score de risque des acteurs commerciaux | établie, fonctionnement non public | lecture de ce qu'ils publient |
| Contournement des protections | non enseigné | aucune |

## Ressources matérielles

- **RAM maximale** : 2 Go avec un navigateur ouvert
- **Téléchargements** : Wireshark et un navigateur pour Playwright, quelques centaines de Mo, une seule fois
- **Temps de calcul le plus long** : quelques minutes
- **Dépendances nouvelles** : mitmproxy, playwright, httpx
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- On capture uniquement son propre trafic, sur ses propres applications : écouter celui d'autrui est illégal dans de nombreux pays.
- Aucun exercice ne vise un site réel, et aucun corrigé ne montre comment échapper à une protection.
- Le cours rappelle que les blocages touchent aussi des personnes : réseaux partagés, vieux navigateurs, lecteurs d'écran.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [JA4+ (FoxIO)](https://github.com/FoxIO-LLC/ja4) | anglais | dépôt | licences du dépôt | Le calcul exact des empreintes. |
| [mitmproxy, la documentation](https://docs.mitmproxy.org/stable/) | anglais | documentation | accès libre | Observer le trafic de ses propres applications. |
| [OWASP Automated Threats](https://owasp.org/www-project-automated-threats-to-web-applications/) | anglais | référence | accès libre | Nommer les menaces automatisées. |
| [OWASP Core Rule Set](https://coreruleset.org/docs/) | anglais | documentation | accès libre | Lire les règles d'un pare-feu ouvert. |
| [RFC 9110 : HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110) | anglais | norme | accès libre | Le sens exact des codes de réponse. |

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

- TODO(vérifier) : les licences de JA4 et de JA4+ : elles diffèrent selon les méthodes.
- TODO(vérifier) : le nom actuel des acteurs cités (PerimeterX est devenu HUMAN) et leurs produits, à la date du cours.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
