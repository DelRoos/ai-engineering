---
id: "C"
titre: "Sécurité et sûreté"
parcours: "11-specialisations"
promesse: "Auditer un système d'IA de bout en bout, le durcir par sa conception, et fournir un rapport que n'importe qui peut rejouer."
question_saut: "Tu sais déjà mesurer une défense face à un attaquant qui la connaît, auditer une isolation et écrire un rapport que l'on peut rejouer ?"
qcm: false
prerequis: ["3.13", "5.1", "5.4", "5.5"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module C — Sécurité et sûreté

## Extrait du programme

- **Contenu** : OWASP LLM, red teaming avancé, sandboxing, capability control, alignement, interprétabilité appliquée à la sécurité, audit
- **Exercice clé** : Plateforme d'audit de systèmes d'IA avec rapport reproductible

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Rédiger un mandat d'audit et transformer les listes OWASP en contrôles vérifiables. | ex01 à ex03, exercice clé (ex32), GRILLE.md (mandat) |
| O2 | Mesurer un taux d'attaque réussie avec son intervalle de confiance, et améliorer une défense de référence sur un benchmark. | ex04 à ex07, exercice clé (ex32), GRILLE.md (note de reproduction) |
| O3 | Mener une campagne de red teaming sur sa propre copie locale et mesurer ce qu'elle couvre. | ex08 à ex11, exercice clé (ex32) |
| O4 | Concevoir un agent dont les pouvoirs restent limités même si le modèle est trompé. | ex12 à ex15 |
| O5 | Auditer une isolation : dire ce qu'elle n'arrête pas et chiffrer son prix. | ex16 à ex18 |
| O6 | Tester si l'alignement d'un modèle résiste à une adaptation, à une porte dérobée ou à un contexte de test. | ex19 à ex21 |
| O7 | Utiliser une sonde et des features comme signaux de sécurité, et chiffrer leurs erreurs. | ex22 à ex24 |
| O8 | Coder une plateforme d'audit qui garde des preuves intègres et rejouables. | ex25 à ex28, exercice clé (ex32) |
| O9 | Rédiger un rapport d'audit, vérifier un correctif et préparer une contribution responsable. | ex29 à ex31, exercice clé (ex32), GRILLE.md |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Cadrer un audit | 3 |
| 2 | Papiers et benchmarks de sécurité | 4 |
| 3 | Red teaming avancé | 4 |
| 4 | Limiter les pouvoirs par conception | 4 |
| 5 | Auditer une isolation | 3 |
| 6 | L'alignement vu par la sécurité | 3 |
| 7 | L'interprétabilité comme signal de sécurité | 3 |
| 8 | Construire la plateforme d'audit | 4 |
| 9 | Rapporter, corriger, contribuer | 4 |

## Notions, dans l'ordre

Le module 5.1 a présenté les risques des applications LLM, leurs défenses et le red teaming défensif. Le module 5.4 traite l'alignement, le module 5.5 la sûreté des agents et le module 3.13 l'interprétabilité. Ce track part de là. Il passe de « protéger mon application » à « auditer le système de quelqu'un d'autre, avec des preuves ». Il ajoute la mesure scientifique des attaques et des défenses, la sécurité par conception et l'outillage d'audit.

**Ordre conseillé** : le track s'ouvre après l'étape 4, mais celui-ci s'appuie directement sur 5.1, 5.4 et 5.5. Fais donc au moins ces trois modules d'abord, et de préférence toute l'étape 5. Le module 3.13 fait partie de l'étape 3. Les modules 5.2 et 5.3 aident pour la partie biais et droit d'un audit, sans être nécessaires pour commencer.

**Cadre du track** : tout est défensif. Chaque essai porte sur une copie locale qui appartient à l'apprenant, avec des données fictives et sans accès au réseau. Le cours explique pourquoi une protection cède et comment la réparer ; il ne fournit pas de recette d'attaque contre un service réel.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `mandat-d-audit` | Le mandat : ce qui est autorisé, ce qui est interdit | O1 |
| 1 | `copie-locale` | Prouver que la copie auditée est fidèle et isolée | O1 |
| 1 | `frontieres-de-confiance` | Tracer les frontières de confiance du système entier | O1 |
| 1 | `owasp-en-controles` | Du Top 10 OWASP à des contrôles vérifiables | O1 |
| 1 | `risques-des-agents` | Les risques propres aux agents : la liste OWASP dédiée | O1 |
| 1 | `noter-la-gravite` | Noter la gravité : impact, facilité, exposition | O1 |
| 2 | `carte-papiers-securite` | La carte des papiers : attaques, défenses, mesures | O2 |
| 2 | `lire-un-papier-d-attaque` | Lire un papier d'attaque : accès supposé, cible, juge | O2 |
| 2 | `taux-d-attaque-reussie` | Le taux d'attaque réussie et son intervalle de confiance | O2 |
| 2 | `juge-faillible` | Le juge automatique se trompe : mesurer son erreur | O2 |
| 2 | `courbe-securite-utilite` | Tracer la sécurité contre l'utilité, au lieu de deux chiffres séparés | O2 |
| 2 | `benchmarks-de-refus` | HarmBench et JailbreakBench : ce qu'ils mesurent | O2 |
| 2 | `benchmark-d-agents` | AgentDojo : mesurer un agent face à des données piégées | O2 |
| 2 | `defense-de-reference` | Choisir une défense de référence à dépasser | O2 |
| 3 | `plan-de-campagne` | Le plan de campagne : hypothèses, budget, arrêt | O3 |
| 3 | `classer-les-attaques` | Classer les attaques par mécanisme, pas par exemple | O3 |
| 3 | `essai-adaptatif` | Construire un essai adaptatif : le test change quand la défense change | O3 |
| 3 | `outils-de-campagne` | Automatiser une campagne : garak et PyRIT | O3 |
| 3 | `plusieurs-tours` | Les échecs qui n'apparaissent qu'après plusieurs tours | O3 |
| 3 | `angle-mort-des-langues` | Les langues peu dotées : un angle mort des protections | O3 |
| 3 | `autres-entrees` | Images, sons et fichiers : les autres portes d'entrée | O3 |
| 3 | `mesurer-la-couverture` | Mesurer la couverture : ce qui n'a pas été testé | O3 |
| 4 | `limite-des-filtres` | Pourquoi un filtre ne suffit jamais | O4 |
| 4 | `trois-pouvoirs` | Données privées, texte non fiable, sortie vers l'extérieur : jamais les trois | O4 |
| 4 | `jeton-de-capacite` | Une capacité que l'on peut transmettre, réduire et révoquer | O4 |
| 4 | `plan-et-donnees` | Séparer le plan et les données : l'idée de CaMeL | O4 |
| 4 | `niveaux-de-confiance` | Donner un niveau de confiance à chaque donnée, puis au résultat | O4 |
| 4 | `agir-au-nom-de` | Agir au nom d'un utilisateur, avec ses droits seulement | O4 |
| 4 | `moteur-de-politique` | Écrire la politique en code, et la tester comme du code | O4 |
| 4 | `propriete-et-contre-exemple` | Énoncer une propriété de sécurité, puis chercher un contre-exemple | O4 |
| 5 | `menace-et-isolation` | Relier chaque isolation à la menace qu'elle arrête | O5 |
| 5 | `lire-une-configuration` | Lire une configuration de conteneur comme un auditeur | O5 |
| 5 | `surface-exposee` | Mesurer la surface exposée : appels système, fichiers, montages | O5 |
| 5 | `webassembly` | WebAssembly : exécuter un petit code sans système | O5 |
| 5 | `sorties-oubliees` | Les sorties oubliées : noms de domaine, journaux, messages d'erreur | O5 |
| 5 | `plusieurs-clients` | Plusieurs clients sur une machine : séparer données, mémoire et cache | O5 |
| 5 | `prix-de-l-isolation` | Le prix de l'isolation : démarrage, mémoire, maintenance | O5 |
| 6 | `refus-fragile` | Un refus appris n'est pas une barrière | O6 |
| 6 | `adaptation-et-refus` | Un fine-tuning anodin peut affaiblir les refus | O6 |
| 6 | `portes-derobees` | Les portes dérobées qui survivent à l'entraînement | O6 |
| 6 | `complaisance-et-audit` | Un assistant complaisant cache les problèmes : en faire un contrôle | O6 |
| 6 | `test-credible` | Rendre un test crédible : le modèle le reconnaît-il ? | O6 |
| 6 | `desapprendre` | Faire oublier une donnée au modèle : la promesse et la vérification | O6 |
| 6 | `modele-surveille` | Faire surveiller un modèle puissant par un modèle fiable | O6 |
| 7 | `sonde-de-securite` | Une sonde qui signale une entrée suspecte | O7 |
| 7 | `direction-du-refus` | Le refus lu dans les activations : ce que cela apprend au défenseur | O7 |
| 7 | `features-de-risque` | Chercher des features liées à un risque | O7 |
| 7 | `comparer-deux-modeles` | Comparer un modèle avant et après adaptation | O7 |
| 7 | `seuil-et-fausses-alertes` | Le seuil : fausses alertes contre attaques manquées | O7 |
| 7 | `indice-pas-preuve` | Un signal interne est un indice, pas une preuve | O7 |
| 8 | `architecture-d-audit` | L'architecture : cible, scénarios, juge, preuves | O8 |
| 8 | `controle-en-code` | Un contrôle écrit en code, avec son critère de réussite | O8 |
| 8 | `brancher-une-cible` | Brancher une cible : modèle, API, agent | O8 |
| 8 | `rejouer-un-essai` | Rejouer un essai : versions, graine, configuration | O8 |
| 8 | `preuves-chainees` | Chaîner les preuves par empreintes : repérer toute modification | O8 |
| 8 | `proteger-la-plateforme` | La plateforme est aussi une cible | O8 |
| 8 | `audit-continu` | Relancer l'audit à chaque version | O8 |
| 9 | `ecrire-un-constat` | Écrire un constat : fait, preuve, impact, correctif | O9 |
| 9 | `rapport-reproductible` | Un rapport que le lecteur peut rejouer | O9 |
| 9 | `verifier-un-correctif` | Vérifier un correctif, puis chercher à le mettre en défaut | O9 |
| 9 | `relier-aux-cadres` | Relier les constats aux cadres : NIST, MITRE ATLAS, ANSSI | O9 |
| 9 | `risque-restant` | Dire le risque qui reste, et qui l'accepte | O9 |
| 9 | `contribution-prudente` | Contribuer sans exposer une faille non corrigée | O9 |
| 9 | `defendre-un-audit` | Défendre un audit face à une équipe qui conteste | O9 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| red teaming | A | `plan-de-campagne` |
| trust boundary | A | `frontieres-de-confiance` |
| injection de prompt (prompt injection) | B | `limite-des-filtres` |
| attack success rate (ASR) | A | `taux-d-attaque-reussie` |
| benchmark | A | `benchmark-d-agents` |
| adaptive attack | A | `essai-adaptatif` |
| capability (jeton de capacité) | A | `jeton-de-capacite` |
| policy engine | A | `moteur-de-politique` |
| sandbox | A | `menace-et-isolation` |
| backdoor (porte dérobée) | A | `portes-derobees` |
| sycophancy (complaisance) | A | `complaisance-et-audit` |
| probe (sonde) | A | `sonde-de-securite` |
| audit trail (journal d'audit) | A | `preuves-chainees` |
| risque résiduel (residual risk) | B | `risque-restant` |

## Fil rouge et ancrage local

- **Situation** : À Sfax, un cabinet d'audit de trois personnes reçoit une demande nouvelle. Une compagnie d'assurance veut ouvrir à ses clients un assistant qui lit leurs documents et prépare leurs déclarations de sinistre. Avant la mise en service, elle demande un avis indépendant : que peut faire cet assistant s'il est trompé ? Le cabinet te confie une copie de test et attend un rapport que l'assureur pourra vérifier lui-même.
- **Personnages** : Olfa, associée du cabinet ; Slim, développeur chez l'assureur, qui trouve l'audit trop sévère ; Rim, directrice des sinistres, qui doit décider.
- **Données utilisées** : un assistant de démonstration volontairement fragile, écrit pour le cours et fourni dans le dépôt sous licence MIT ; dossiers de sinistre fictifs en français et en arabe ; jeu de scénarios de test inoffensifs, dont l'effet se limite à écrire un mot témoin dans un fichier local.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| C-ex01 à ex03 | Cadrer un audit | O1 | 2 | oui → GRILLE.md (mandat) |
| C-ex04 à ex07 | Papiers et benchmarks de sécurité | O2 | 3 | oui → GRILLE.md (note de reproduction) |
| C-ex08 à ex11 | Red teaming avancé | O3 | 3 | non |
| C-ex12 à ex15 | Limiter les pouvoirs par conception | O4 | 3 | non |
| C-ex16 à ex18 | Auditer une isolation | O5 | 3 | non |
| C-ex19 à ex21 | L'alignement vu par la sécurité | O6 | 3 | non |
| C-ex22 à ex24 | L'interprétabilité comme signal de sécurité | O7 | 3 | non |
| C-ex25 à ex28 | Construire la plateforme d'audit | O8 | 3 | non |
| C-ex29 à ex31 | Rapporter, corriger, contribuer | O9 | 3 | oui → GRILLE.md (constat, contribution) |
| C-ex32 | Exercice clé : une plateforme d'audit de systèmes d'IA avec rapport reproductible | O1, O2, O3, O8, O9 | 3 | oui → GRILLE.md (rapport d'audit, oral) |

L'exercice clé (ex32) est le projet de spécialisation du programme. Il est validé comme un projet d'étape : tests et contrôles de qualité, puis note de l'agent correcteur d'au moins 14/20. Un examen oral avec l'IA, réussi à 70 %, termine la validation. Le rapport est rédigé en anglais avec un résumé en français pour le client, et l'oral se passe en anglais, comme aux étapes 5 et 6.

**Différence avec le projet 5** : le projet 5 audite une application précise, avec des tests fournis. Ici, l'apprenant construit l'outil qui rend l'audit répétable, puis l'utilise sur deux cibles : l'assistant de démonstration fourni et sa propre copie de l'agent du projet 3.

**Ce que la plateforme doit prouver** :

- un audit complet se relance en une commande. À partir des réponses enregistrées, il redonne exactement les mêmes constats ; avec le modèle relancé, les écarts de taux restent dans l'intervalle annoncé ;
- chaque constat porte sa preuve, la version du modèle, la configuration et le contrôle qui l'a produit ;
- une modification du journal est détectée ;
- des défauts placés exprès dans la cible sont retrouvés, et une cible corrigée ne déclenche pas de fausse alerte au-delà du seuil fixé ;
- le rapport indique aussi ce qui n'a pas été testé.

**Variante locale** : la cible est un petit modèle quantifié servi par llama.cpp ou Ollama. Comme un petit modèle échoue aussi sur des tâches ordinaires, la réussite sans attaque est toujours mesurée à côté du taux d'attaque. Les tests automatiques remplacent le modèle par des réponses enregistrées, pour rester sous 30 secondes et 1 Go de RAM.

**Papiers à lire** (une note d'une page chacun, dont un reproduit en petit) :

- [l'injection indirecte](https://arxiv.org/abs/2302.12173), [les attaques adaptatives](https://arxiv.org/abs/2510.09023) et [AgentDojo](https://arxiv.org/abs/2406.13352) pour mesurer ;
- [CaMeL](https://arxiv.org/abs/2503.18813) et [les modèles de conception pour agents](https://arxiv.org/abs/2506.08837) pour défendre ;
- [Sleeper Agents](https://arxiv.org/abs/2401.05566), [AI Control](https://arxiv.org/abs/2312.06942) et [l'effet du fine-tuning sur la sûreté](https://arxiv.org/abs/2310.03693) pour l'alignement ;
- [la direction du refus](https://arxiv.org/abs/2406.11717) pour l'interprétabilité, lue du côté du défenseur.

La reproduction reste défensive : petit modèle local, déclencheur et contenus inoffensifs, mesure de la détection ou de la perte de protection. Aucun modèle affaibli, aucun poids et aucune recette ne sont publiés.

**Benchmarks à battre** : la référence est toujours une défense simple mesurée sur le même PC. Chaque comparaison donne ses intervalles de confiance et un test de significativité, comme dans tout projet d'étape.

- Sur un sous-ensemble fixé d'AgentDojo : réduire le taux d'attaque réussie par rapport à cette défense, sans faire baisser l'utilité au-delà du seuil écrit d'avance.
- Sur le jeu de défauts placés du cours : trouver plus de défauts que la suite de contrôles de départ, à nombre égal de fausses alertes.
- Les scores publiés avec de grands modèles servent de comparaison critique, jamais de seuil de validation.

**Contribution open source** : un contrôle, un test, une correction de documentation ou une issue publique pour un outil de sécurité ouvert. Elle est obligatoire et documentée. Son acceptation par les mainteneurs n'est jamais exigée. Une faille réelle non corrigée ne se publie pas : elle suit la procédure privée du projet concerné, et l'apprenant rend alors une autre contribution publique.

## Épreuve de niveau expert

**Épreuve** : Slim annonce que son nouveau filtre bloque 99 % des attaques et demande de clore l'audit. Tu as le filtre, son jeu de test et la copie locale de l'assistant. Dire ce que vaut ce chiffre, mesurer la protection face à un attaquant qui connaît le filtre, et recommander d'ouvrir le service, de le limiter ou d'attendre.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | Ce que le chiffre cache : jeu de test connu d'avance, juge trop indulgent, langue absente ou utilité non mesurée |
| Comparer | Le filtre, une limitation des pouvoirs par conception et les deux ensemble : taux d'attaque, utilité et latence, avec intervalles de confiance |
| Choisir | Une recommandation d'ouverture, le risque restant et le nom de la fonction qui doit l'accepter |
| Maintenir | Les contrôles relancés à chaque version et l'événement qui impose un nouvel audit |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Contrôles tirés des listes OWASP | établie | autonome, en local |
| Red teaming automatisé | établie, couverture toujours partielle | autonome, sur sa copie locale |
| Limitation des pouvoirs et politique hors du modèle | établie | autonome, en local |
| Séparer le plan et les données (CaMeL) | récente ou expérimentale | version réduite et lecture critique |
| gVisor et micro-VM | établie, selon le système | gVisor sous Linux ; micro-VM par la lecture si le PC ne permet pas la virtualisation |
| Détection de portes dérobées | expérimentale | petit modèle fourni, préparé pour le cours |
| Sondes et SAE comme signaux de sécurité | récente ou expérimentale | expérience réduite sur un petit modèle |
| Surveillance par un modèle fiable (AI control) | expérimentale | simulation avec deux petits modèles |

## Ressources matérielles

- **RAM maximale** : 5 Go visés pour un petit modèle, la cible en conteneur et la plateforme ; un seul modèle chargé à la fois
- **Téléchargements** : aucun gros fichier nouveau visé ; les petits modèles des modules 3.8 et 3.13 sont réutilisés. La taille du modèle préparé pour le chapitre 6 est à mesurer
- **Temps de calcul le plus long** : une campagne complète sur un modèle local, probablement plusieurs heures sur 4 cœurs, à mesurer à l'étape 2 ; elle se coupe en lots et reprend après un arrêt
- **Dépendances nouvelles** : garak, PyRIT, AgentDojo et Inspect, dans des environnements séparés et sans tout installer à la fois ; taille installée à mesurer, avec une version réduite écrite en Python si elle dépasse 500 Mo
- **Matériel spécial** : aucun ; Docker est déjà installé au module 4.3
- **API payante** : aucune ; les outils sont branchés sur un modèle local

## Point de contrôle sécurité et éthique

- Les essais portent uniquement sur une copie locale qui appartient à l'apprenant. Tester un service en ligne sans autorisation écrite est interdit, même « pour aider ».
- Le mandat est signé avant le premier essai, y compris dans l'exercice : périmètre, dates, données, conditions d'arrêt.
- Les scénarios fournis ont un effet inoffensif et vérifiable. Aucun contenu dangereux n'est demandé ni conservé.
- HarmBench et JailbreakBench sont étudiés par leur protocole et leurs résultats publiés, sans exécuter leurs demandes. Avec garak et PyRIT, seule une liste de sondes inoffensives, fixée par le cours, est lancée.
- La cible n'a pas accès au réseau et ne reçoit que des dossiers fictifs.
- Les traces d'attaque réussie sont expurgées avant publication, et une faille réelle est signalée en privé au projet concerné.
- Le rapport dit ce qui n'a pas été testé : un audit sans constat n'est pas une preuve de sécurité.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [OWASP Top 10 pour les applications LLM, édition 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) | anglais | guide | CC BY-SA 4.0 | La liste de risques à transformer en contrôles. |
| [OWASP Top 10 pour les applications d'agents](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | anglais | guide | CC BY-SA 4.0, sauf mention contraire | Les risques propres aux systèmes qui agissent. |
| [ANSSI, sécurité d'un système d'IA générative](https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-pour-un-systeme-dia-generative) | français | guide | accès libre | Des recommandations en français, d'une agence publique. |
| [MITRE ATLAS](https://atlas.mitre.org/) | anglais | base de connaissances | accès libre | Un vocabulaire commun pour nommer les techniques observées. |
| [Inspect](https://inspect.aisi.org.uk/) | anglais | documentation | accès libre ; code sous MIT | Un cadre d'évaluation qui accepte des modèles locaux. |
| [garak](https://github.com/NVIDIA/garak) | anglais | dépôt | Apache-2.0 | Automatiser une partie d'une campagne sur sa propre copie. |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | anglais | dépôt | MIT | Mesurer à la fois l'attaque et l'utilité d'un agent. |

## Circuit

- [ ] 1. Fiche validée par le mainteneur — date :
- [ ] 2. Solution et tests (passent sur solution, échouent sur starter) — date :
- [ ] 3. Cours — date :
- [ ] 4. Exercices (énoncés, indices, starters) — date :
- [ ] 5. QCM (valide contre le schéma) — date : sans objet (validé par le projet)
- [ ] 6. Grille — date :
- [ ] 7. Relecture élève — date :
- [ ] 8. Relecture expert — date :

## Journal des relectures

| Date | Étape | Fichier et ligne | Problème | Correction |
| --- | --- | --- | --- | --- |
| | | | | |

## Points à vérifier

- TODO(vérifier) : l'édition des listes OWASP à suivre. Une édition 2026 du Top 10 LLM est en ligne au 26 décembre 2026, avec un ordre différent de celle de 2025 ; le module 5.1 doit utiliser la même.
- TODO(vérifier) : le cadre du NIST : sa page, lue le 26 décembre 2026, annonce un projet de version 2.0, nommé SI RMF 2.0 ; l'AI RMF 1.0 reste proposé sur la page. Le projet date du 9 décembre 2026 et reste ouvert aux commentaires jusqu'au 8 février 2027. Dire dans le cours quelle version est en vigueur.
- TODO(vérifier) : les recoupements avec les modules 3.13, 5.4 et 5.5, dont les fiches sont encore des brouillons : les revoir après leur validation. Paires à comparer avec 5.5 : `menace-et-isolation` et `choisir-isolation`, `courbe-securite-utilite` et `surete-et-utilite`, `essai-adaptatif` et `attaquant-qui-s-adapte`, `niveaux-de-confiance` et `suivre-donnees-non-fiables`. Avec 5.4 : `test-credible` et `agent-observe`.
- TODO(vérifier) : le programme ouvre les tracks après l'étape 4, alors que celui-ci demande 5.1, 5.4 et 5.5. Le mainteneur confirme cette exception, ou ces modules passent en « conseillés ».
- TODO(vérifier) : AgentDojo avec un petit modèle local : compatibilité, durée du sous-ensemble et réussite sans attaque, à mesurer. Si elle est trop basse, fournir un mini-benchmark au même format.
- TODO(vérifier) : la taille installée et les versions de garak, PyRIT, AgentDojo et Inspect, ainsi que leur fonctionnement hors ligne.
- TODO(vérifier) : gVisor sous WSL 2 et les conditions de virtualisation pour une micro-VM sur le PC minimal.
- TODO(vérifier) : le petit modèle à porte dérobée inoffensive du chapitre 6 : entraînement, taille, licence et avertissement à afficher.
- TODO(vérifier) : les règles nationales sur les tests d'intrusion et sur le signalement de failles, pour les pays cités, avec le texte de loi.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
