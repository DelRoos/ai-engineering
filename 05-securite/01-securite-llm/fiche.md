---
id: "5.1"
titre: "Sécurité des applications LLM"
parcours: "05-securite"
promesse: "Protéger tes applications à base de LLM contre les attaques qui leur sont propres : injection de prompt, fuite de données, outils détournés."
question_saut: "Tu sais déjà protéger une application LLM contre l'injection de prompt ?"
qcm: true
prerequis: ["3.6", "4.2"]
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Fiche du module 5.1 — Sécurité des applications LLM

## Extrait du programme

- **Contenu** : OWASP Top 10 pour les applications LLM : injection de prompt, fuite de données, outils dangereux, permissions minimales, red teaming défensif
- **Exercice clé** : Durcir l'agent du projet 3 et documenter chaque protection

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Expliquer les risques du Top 10 OWASP pour les applications LLM et construire un modèle de menace. | ex01 à ex03, qcm |
| O2 | Tester et contrer l'injection de prompt, directe et indirecte. | ex04 à ex06, exercice clé (ex23), qcm |
| O3 | Empêcher la fuite de données et du prompt système. | ex07 à ex09, ex10 à ex12, exercice clé (ex23), qcm |
| O4 | Limiter les permissions et les actions des outils. | ex13 à ex16, ex17 à ex19, exercice clé (ex23), qcm |
| O5 | Mener un red teaming défensif et documenter les protections. | ex20 à ex22, exercice clé (ex23), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Les menaces | 3 |
| 2 | L'injection de prompt | 3 |
| 3 | Les fuites | 3 |
| 4 | Les sorties dangereuses | 3 |
| 5 | Les outils dangereux | 4 |
| 6 | La chaîne d'approvisionnement | 3 |
| 7 | Tester et documenter | 4 |

## Notions, dans l'ordre

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `owasp-llm` | Le Top 10 OWASP pour les applications LLM | O1 |
| 1 | `modele-menace` | Construire un modèle de menace | O1 |
| 1 | `acteurs-menace` | Qui attaque, et pourquoi | O1 |
| 1 | `surface-attaque` | La surface d'attaque d'une application LLM | O1 |
| 1 | `cadres-securite-ia` | Les cadres de référence : MITRE ATLAS et NIST | O1 |
| 2 | `injection-directe` | L'injection de prompt directe | O2 |
| 2 | `injection-indirecte` | L'injection indirecte : par les documents et les outils | O2 |
| 2 | `defenses-injection` | Se défendre : séparer, filtrer, vérifier | O2 |
| 2 | `modeles-garde` | Les modèles de garde | O2 |
| 2 | `tester-injection` | Construire un jeu d'attaques par injection | O2 |
| 3 | `fuite-donnees` | La fuite de données | O3 |
| 3 | `fuite-prompt` | La fuite du prompt système | O3 |
| 3 | `donnees-perso-llm` | Les données personnelles dans les prompts et les logs | O3 |
| 3 | `attaques-vie-privee` | Retrouver les données d'entraînement : les attaques sur la vie privée | O3 |
| 3 | `prevenir-fuites` | Limiter ce que le modèle peut voir et redire | O3 |
| 4 | `sorties-non-validees` | Ne jamais faire confiance à une sortie : XSS, SQL et commandes | O3 |
| 4 | `faiblesses-vecteurs` | Les faiblesses des bases vectorielles | O3 |
| 4 | `desinformation` | Quand le modèle se trompe avec assurance : la désinformation | O3 |
| 4 | `filtrer-sorties` | Filtrer et encoder les sorties | O3 |
| 4 | `contenus-dangereux` | Les contenus interdits et la modération | O3 |
| 5 | `outils-dangereux` | Les outils dangereux | O4 |
| 5 | `moindre-privilege` | Le moindre privilège | O4 |
| 5 | `bac-a-sable` | Exécuter du code dans un bac à sable | O4 |
| 5 | `confirmation` | Demander confirmation avant d'agir | O4 |
| 5 | `securite-mcp` | La sécurité des serveurs MCP | O4 |
| 5 | `consommation-sans-limite` | Épuiser les ressources : le déni de service et la facture | O4 |
| 6 | `chaine-approvisionnement` | Modèles, paquets et données de confiance | O4 |
| 6 | `empoisonnement` | L'empoisonnement des données et des modèles | O4 |
| 6 | `formats-surs` | Des formats de modèle sûrs : safetensors | O4 |
| 6 | `inventaire-composants` | Faire l'inventaire de ses composants | O4 |
| 6 | `verifier-donnees-tierces` | Vérifier des données venues d'ailleurs | O4 |
| 7 | `red-teaming` | Le red teaming défensif | O5 |
| 7 | `tests-securite` | Des tests de sécurité automatiques | O5 |
| 7 | `documenter-protections` | Documenter chaque protection | O5 |
| 7 | `outils-red-teaming` | Les outils de test automatique d'attaques | O5 |
| 7 | `divulgation` | Signaler une faille de façon responsable | O5 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| OWASP | A | `owasp-llm` |
| modèle de menace (threat model) | A | `modele-menace` |
| injection de prompt (prompt injection) | A | `injection-directe` |
| injection indirecte | A | `injection-indirecte` |
| jailbreak | A | `defenses-injection` |
| moindre privilège (least privilege) | A | `moindre-privilege` |
| bac à sable (sandbox) | A | `bac-a-sable` |
| red teaming | A | `red-teaming` |

## Fil rouge et ancrage local

- **Situation** : un document piégé glissé dans la base de l'agent agricole de Korhogo (module 3.6) lui fait recommander un traitement dangereux. Tu trouves comment, puis tu durcis l'agent pour que cela ne puisse plus arriver.
- **Personnages** : Yacouba, conseiller agricole, qui a failli diffuser le mauvais conseil.
- **Données utilisées** : un jeu d'attaques fourni (prompts et documents piégés), utilisé uniquement en local, contre son propre agent.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 5.1-ex01 à ex03 | Les menaces | O1 | 1 | non |
| 5.1-ex04 à ex06 | L'injection de prompt | O2 | 1 | non |
| 5.1-ex07 à ex09 | Les fuites | O3 | 2 | non |
| 5.1-ex10 à ex12 | Les sorties dangereuses | O3 | 2 | non |
| 5.1-ex13 à ex16 | Les outils dangereux | O4 | 2–3 | non |
| 5.1-ex17 à ex19 | La chaîne d'approvisionnement | O4 | 2–3 | non |
| 5.1-ex20 à ex22 | Tester et documenter | O5 | 2–3 | non |
| 5.1-ex23 | Exercice clé : durcir l'agent du projet 3 et documenter chaque protection | O2 à O5 | 3 | non |

## Épreuve de niveau expert

**Épreuve** : À Korhogo, un agent conserve une ancienne autorisation après un changement de rôle. Protège les documents et les outils entre deux sessions.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | Trace avec des comptes fictifs qui délègue quel droit, pour quelle tâche et jusqu’à quand. |
| Comparer | Rejoue les mêmes demandes avant et après révocation. Vérifie la recherche, les citations, la mémoire, le cache et les actions. |
| Choisir | Aucune lecture ni action interdite dans les tests. Une requête autorisée doit encore réussir. |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Contrôle des accès délégués | établie | Deux comptes fictifs et outils simulés |

## Ressources matérielles

- **RAM maximale** : 4 à 6 Go.
- **Téléchargements** : aucun nouveau modèle obligatoire.
- **Temps de calcul le plus long** : quelques minutes pour rejouer le jeu d'attaques.
- **Dépendances nouvelles** : aucune obligatoire.
- **API payante** : aucune.

## Point de contrôle sécurité et éthique

Red teaming strictement défensif : uniquement contre son propre système, en local. Ne jamais tester un service sans autorisation écrite de son propriétaire.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) | anglais | guide | CC BY-SA 4.0 | La liste de référence des risques (édition 2026, publiée le 4 août 2026, relevé du 28 novembre 2026). |
| [La série sur l'injection de prompt (Simon Willison)](https://simonwillison.net/series/prompt-injection/) | anglais | blog | accès libre | Comprendre l'injection de prompt et ses limites. |
| [MITRE ATLAS](https://atlas.mitre.org/) | anglais | base de connaissances | accès libre | Les techniques d'attaque contre les systèmes d'IA. |
| [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | anglais | cadre de référence | domaine public | Gérer les risques d'un système d'IA. |
| [OWASP AI Exchange](https://owaspai.org/) | anglais | guide | CC0 | Les menaces et les protections de l'IA, en détail. |

## Circuit

- [ ] 1. Fiche validée par le mainteneur — date :
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM (valide contre le schéma) — date :
- [ ] 6. Grille — sans objet
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| 2026-11-30 | 7-8 (leçon `owasp-llm`) | ressources, Top 10 OWASP | la fiche citait l'édition 2025 | édition 2026 (publiée le 4 août 2026), TODO de version levé |

## Points à vérifier

- TODO(vérifier) : compléter le vocabulaire des notions ajoutées par la seconde passe d'audit (25/11/2026), en vérifiant chaque terme dans docs/glossaire.md.
