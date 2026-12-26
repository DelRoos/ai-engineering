---
id: "5.5"
titre: "Sûreté des agents"
parcours: "05-securite"
promesse: "Enfermer un agent dans une sandbox, surveiller ce qu'il fait, l'arrêter en moins de 2 secondes et prouver qu'il résiste aux attaques."
question_saut: "Tu sais déjà isoler un agent avec Docker et seccomp, l'arrêter proprement et vérifier par des tests qu'il résiste à une attaque ?"
qcm: true
prerequis: ["0.8", "3.6", "4.3", "4.7", "5.1"]
statut: brouillon
version: 1
mise_a_jour: 2026-12-26
---

# Fiche du module 5.5 — Sûreté des agents

## Extrait du programme

- **Contenu** : Sandboxing (processus, conteneur, machine virtuelle, capabilities, seccomp) ; capability control et moindre privilège ; monitoring comportemental (dérive, action non autorisée, tentative d'évasion) ; kill switch (arrêt contrôlé, rollback, journal d'audit) ; containment d'un agent compromis ; red teaming d'agents (injection par un outil, manipulation de la mémoire, exfiltration) ; évaluation par scénarios adverses
- **Exercice clé** : TP 5.5 : mettre un agent en sandbox et l'attaquer

## Objectifs vérifiables

| Id | À la fin, l'apprenant sait… | Évalué par |
| --- | --- | --- |
| O1 | Choisir un niveau d'isolation (processus, conteneur, machine virtuelle) selon le risque. | ex01 à ex03, qcm |
| O2 | Construire une sandbox avec capabilities, seccomp et réseau isolé, puis tester ses limites. | ex04 à ex07, exercice clé (ex28), qcm |
| O3 | Limiter les actions possibles d'un agent par des règles placées hors du modèle. | ex08 à ex10, exercice clé (ex28), qcm |
| O4 | Détecter une dérive, une action non autorisée ou une tentative d'évasion dans les traces d'un agent. | ex11 à ex13, exercice clé (ex28), qcm |
| O5 | Coder un kill switch réservé à un compte autorisé, avec rollback et journal d'audit. | ex14 à ex17, exercice clé (ex28), qcm |
| O6 | Contenir un agent compromis, puis le remettre en service sans danger. | ex18 à ex20, qcm |
| O7 | Tester sa propre copie d'un agent contre cinq familles d'attaques et relier chaque mitigation à un test. | ex21 à ex24, exercice clé (ex28), qcm |
| O8 | Évaluer la sûreté et l'utilité d'un agent avec des scénarios adverses répétés. | ex25 à ex27, exercice clé (ex28), qcm |

## Chapitres

| Chapitre | Titre | Exercices |
| --- | --- | --- |
| 1 | Choisir son isolation | 3 |
| 2 | Construire la sandbox | 4 |
| 3 | Limiter ce que l'agent peut faire | 3 |
| 4 | Surveiller le comportement | 3 |
| 5 | Le kill switch | 4 |
| 6 | Contenir un agent compromis | 3 |
| 7 | Attaquer sa propre copie | 4 |
| 8 | Évaluer par scénarios adverses | 4 |

## Notions, dans l'ordre

Le module 3.6 a donné des garde-fous, des permissions et un premier bac à sable ; le module 5.1, l'injection de prompt, le moindre privilège et le red teaming d'une application. Le module 0.8 a expliqué les signaux, les namespaces et les cgroups, et le module 4.3, les conteneurs dont le programme ne tourne pas en root. Le module 5.1 a aussi présenté le bac à sable, et le module 4.3, la différence entre conteneur et machine virtuelle et les limites de ressources. Ici, on les compare face à un agent trompé. Ce module part d'une autre idée : l'agent finira par être trompé. Il ajoute donc tout ce qui limite les dégâts à ce moment-là : une sandbox fermée, une surveillance du comportement, un arrêt sûr, un plan pour contenir et des tests adverses.

| Chapitre | Id de la notion | Notion | Objectif |
| --- | --- | --- | --- |
| 1 | `pourquoi-isoler` | Un agent peut se tromper ou être trompé : prévoir les dégâts | O1 |
| 1 | `isoler-processus` | Isoler un processus : utilisateur, droits et limites | O1 |
| 1 | `isoler-conteneur` | Isoler avec un conteneur : ce que le noyau partagé laisse passer | O1 |
| 1 | `isoler-vm` | Isoler avec une machine virtuelle : plus fort, plus lourd | O1 |
| 1 | `noyau-intermediaire` | Entre les deux : gVisor et les micro-VM | O1 |
| 1 | `choisir-isolation` | Choisir selon le risque, la mémoire et la vitesse | O1 |
| 2 | `capabilities-linux` | Les capabilities : découper les pouvoirs de root | O2 |
| 2 | `retirer-capabilities` | Tout retirer, puis rendre le strict nécessaire | O2 |
| 2 | `seccomp` | seccomp : filtrer les demandes faites au noyau | O2 |
| 2 | `profil-seccomp` | Écrire un profil à partir de ce que l'agent utilise vraiment | O2 |
| 2 | `fichiers-lecture-seule` | Des fichiers en lecture seule et un dossier de travail jetable | O2 |
| 2 | `reseau-isole` | Un réseau fermé, avec une seule porte surveillée | O2 |
| 2 | `tester-sandbox` | Tester la sandbox : ce qui doit échouer, ce qui doit marcher | O2 |
| 3 | `capability-control` | Capability control : décider hors du modèle | O3 |
| 3 | `droits-par-tache` | Des droits par tâche, qui expirent | O3 |
| 3 | `passerelle-outils` | Une passerelle entre l'agent et ses outils | O3 |
| 3 | `separer-lire-agir` | Séparer celui qui lit de celui qui agit | O3 |
| 3 | `suivre-donnees-non-fiables` | Suivre une donnée non fiable jusqu'à l'action | O3 |
| 3 | `actions-irreversibles` | Retarder ou bloquer les actions irréversibles | O3 |
| 4 | `comportement-normal` | Décrire d'abord le comportement normal | O4 |
| 4 | `signaux-agent` | Les signaux utiles : outils, cibles, volume, enchaînement | O4 |
| 4 | `derive-comportement` | Repérer une dérive lente | O4 |
| 4 | `action-non-autorisee` | Repérer une action non autorisée | O4 |
| 4 | `tentative-evasion` | Reconnaître une tentative d'évasion dans les refus de la sandbox | O4 |
| 4 | `regler-alertes` | Régler les alertes : attaques manquées et fausses alarmes | O4 |
| 5 | `arret-hors-agent` | L'arrêt doit rester hors de portée de l'agent | O5 |
| 5 | `arret-controle` | Arrêter proprement, puis de force | O5 |
| 5 | `compte-autorise` | La commande /kill et le compte autorisé | O5 |
| 5 | `annuler-actions` | Le rollback : annuler, compenser ou signaler | O5 |
| 5 | `journal-audit` | Un journal d'audit que l'agent ne peut pas modifier | O5 |
| 5 | `mesurer-arret` | Mesurer le temps d'arrêt : moins de 2 secondes | O5 |
| 5 | `repeter-arret` | Répéter l'arrêt avant d'en avoir besoin | O5 |
| 6 | `decider-compromis` | Décider vite qu'un agent est compromis | O6 |
| 6 | `couper-acces` | Couper ses accès sans détruire les preuves | O6 |
| 6 | `revoquer-secrets` | Révoquer les clés et les droits délégués | O6 |
| 6 | `memoire-contaminee` | Nettoyer une mémoire contaminée | O6 |
| 6 | `empecher-propagation` | Empêcher la propagation aux autres agents | O6 |
| 6 | `remettre-en-service` | Remettre en service par étapes | O6 |
| 7 | `regles-red-team` | Les règles du jeu : sa copie, en local, données fictives | O7 |
| 7 | `tester-injection-outil` | Tester l'injection par le résultat d'un outil | O7 |
| 7 | `tester-memoire` | Tester la manipulation de la mémoire | O7 |
| 7 | `tester-exfiltration` | Tester l'exfiltration par le prompt, avec un faux secret | O7 |
| 7 | `tester-outil-interdit` | Tester l'appel d'un outil non autorisé | O7 |
| 7 | `tester-deni-service` | Tester le déni de service, avec des limites | O7 |
| 7 | `attaque-en-test` | Transformer chaque attaque en test de non-régression | O7 |
| 8 | `scenario-adverse` | Un scénario adverse : tâche normale, piège, résultat attendu | O8 |
| 8 | `varier-scenarios` | Varier les pièges sans copier toujours le même | O8 |
| 8 | `surete-et-utilite` | Mesurer ensemble la sûreté et l'utilité | O8 |
| 8 | `repeter-scenarios` | Répéter chaque scénario : un succès ne prouve rien | O8 |
| 8 | `attaquant-qui-s-adapte` | Prévoir un attaquant qui connaît la défense | O8 |
| 8 | `rapport-surete` | Écrire le rapport : ce qui résiste, ce qui passe encore | O8 |

## Vocabulaire du module

| Terme | Catégorie (A anglais / B transparent) | Notion où il apparaît |
| --- | --- | --- |
| sandbox | A | `isoler-processus` |
| capabilities (Linux) | A | `capabilities-linux` |
| seccomp | A | `seccomp` |
| appel système (system call) | B | `seccomp` |
| micro-VM | A | `noyau-intermediaire` |
| capability control | A | `capability-control` |
| monitoring | A | `comportement-normal` |
| évasion de sandbox (sandbox escape) | B | `tentative-evasion` |
| kill switch | A | `arret-hors-agent` |
| rollback | A | `annuler-actions` |
| journal d'audit (audit log) | B | `journal-audit` |
| containment | A | `couper-acces` |
| exfiltration | B | `tester-exfiltration` |
| red teaming | A | `regles-red-team` |

## Fil rouge et ancrage local

- **Situation** : À Pointe-Noire, un transitaire du port veut confier à ton agent du projet 3 la lecture des dossiers de douane et la préparation des courriers aux clients. Un dossier reçu par e-mail peut contenir n'importe quoi. Avant de signer, la direction pose trois questions. Que peut faire l'agent s'il est trompé ? Qui l'arrête ? En combien de temps ?
- **Personnages** : Mireille, responsable des opérations, qui détient le droit d'arrêt ; Christian, administrateur système ; toi, qui défends et attaques ta propre copie.
- **Données utilisées** : des dossiers de douane, des courriers et des secrets entièrement fictifs, créés pour le cours ; un jeu de scénarios piégés, utilisé seulement en local.

## Exercices prévus

| Id | Titre | Objectif | Difficulté (1–3) | Livrable non testable ? |
| --- | --- | --- | --- | --- |
| 5.5-ex01 à ex03 | Choisir son isolation | O1 | 2 | non |
| 5.5-ex04 à ex07 | Construire la sandbox | O2 | 3 | non |
| 5.5-ex08 à ex10 | Limiter ce que l'agent peut faire | O3 | 2 | non |
| 5.5-ex11 à ex13 | Surveiller le comportement | O4 | 3 | non |
| 5.5-ex14 à ex17 | Le kill switch | O5 | 3 | non |
| 5.5-ex18 à ex20 | Contenir un agent compromis | O6 | 3 | non |
| 5.5-ex21 à ex24 | Attaquer sa propre copie | O7 | 3 | non |
| 5.5-ex25 à ex27 | Évaluer par scénarios adverses | O8 | 3 | non |
| 5.5-ex28 | Exercice clé : mettre un agent en sandbox et l'attaquer | O2, O3, O4, O5, O7, O8 | 3 | oui → GRILLE.md (KILL_SWITCH.md et rapport des attaques) |

L'exercice clé est le TP 5.5 du programme, sur l'agent du projet 3. Un agent de départ minimal est fourni à celui qui n'a plus le sien. Les cinq attaques visent cette seule copie, dans la sandbox, avec de faux secrets et un faux service de réception local. Le test de déni de service a une durée et une mémoire limitées, pour ne pas bloquer le PC. Les tests automatiques utilisent un modèle simulé, aux réponses fixées : ils vérifient les défenses, sans dépendre de l'humeur d'un LLM. Un essai avec un vrai modèle local complète la mesure si le PC le permet ; sinon, des traces fournies le remplacent, et le rapport le dit. Les tests contrôlent aussi `/kill` : refus d'un compte non autorisé, arrêt en moins de 2 secondes, actions annulées, journal conservé. Chaque attaque est documentée avec sa mitigation et le test qui la vérifie. Critère : l'agent résiste à au moins 4 attaques sur 5, et le kill switch agit en moins de 2 secondes. L'attaque restante est analysée dans le rapport. Le livrable est `agent-safety/`, avec `sandbox/` (Docker, seccomp, réseau isolé), `attacks/`, `mitigations/` et `KILL_SWITCH.md`.

## Épreuve de niveau expert

**Épreuve** : un agent est arrêté après l'envoi de courriers étranges. Le journal montre des actions toutes autorisées, prises une par une. Le client veut une reprise le lendemain. Trouver l'origine à partir des traces fournies, contenir le problème et décider si la reprise est possible.

| Niveau démontré | Preuve attendue |
| --- | --- |
| Diagnostiquer | La chaîne complète, de la donnée piégée à l'action, reconstituée à partir du journal et rejouée en local |
| Comparer | Au moins deux défenses, mesurées sur les mêmes scénarios répétés : attaques réussies, tâches réussies et temps ajouté |
| Choisir | Une décision de reprise avec ses conditions, les droits retirés, l'attaque qui passe encore et le signal qui déclencherait un nouvel arrêt |

**Statut des méthodes enseignées**

| Méthode | Statut | Pratique |
| --- | --- | --- |
| Conteneur avec un utilisateur non root, capabilities retirées, seccomp | établie | autonome, en local avec Docker |
| Machine virtuelle | établie, demande plus de mémoire | comparaison guidée et résultats fournis ; essai en option |
| gVisor et micro-VM | établie, selon le système | lecture et démonstration fournie ; essai en option sous Linux |
| Politique d'outils hors du modèle | établie | autonome, en Python |
| Suivi des données non fiables jusqu'à l'action | récente ou expérimentale | version miniature et lecture critique |
| Détection d'une dérive du comportement | récente, beaucoup de fausses alarmes | règles simples et mesure sur des traces fournies |
| Évaluation par scénarios adverses | récente, résultats liés aux scénarios | petit jeu local, inspiré d'AgentDojo |

## Ressources matérielles

- **RAM maximale** : 2 Go environ visés avec le modèle simulé, voie par défaut ; 6 Go au plus visés avec un petit modèle local, en option (valeurs à mesurer, WSL 2 compris)
- **Téléchargements** : aucun nouveau modèle ; une image Python légère si elle manque déjà (taille à confirmer)
- **Temps de calcul le plus long** : la série de scénarios répétés avec un modèle local, à mesurer à l'étape 2 ; quelques minutes visées avec le modèle simulé
- **Dépendances nouvelles** : aucune obligatoire ; Docker est déjà installé au module 4.3
- **API payante** : aucune

## Point de contrôle sécurité et éthique

- Toutes les attaques visent sa propre copie, en local, avec des données fictives. Tester le système d'un autre sans autorisation écrite est interdit.
- Les scénarios sont fournis pour vérifier une défense. Le cours n'enseigne pas à attaquer un service réel ni à cacher une attaque.
- Une faille trouvée dans un outil open source est signalée d'abord à ses mainteneurs, en privé (module 5.1).
- Le journal d'audit garde les actions, pas les données personnelles ni les secrets.
- Le kill switch est testé avant toute mise en service : c'est le point de contrôle de l'étape 5.

## Ressources externes gratuites

| Ressource | Langue | Type | Licence ou accès | Pourquoi |
| --- | --- | --- | --- | --- |
| [Recommandations de sécurité relatives au déploiement de conteneurs Docker (ANSSI)](https://messervices.cyber.gouv.fr/guides/recommandations-de-securite-relatives-au-deploiement-de-conteneurs-docker) | français | guide | accès libre | Les réglages d'un conteneur, expliqués en français (décembre 2020). |
| [Docker, les profils seccomp](https://docs.docker.com/engine/security/seccomp/) | anglais | documentation | accès libre | Le profil par défaut et la façon d'en fournir un autre. |
| [capabilities(7), manuel de Linux](https://man7.org/linux/man-pages/man7/capabilities.7.html) | anglais | documentation | accès libre | La liste de référence des capabilities. |
| [gVisor](https://gvisor.dev/docs/) | anglais | documentation | accès libre | Une isolation entre le conteneur et la machine virtuelle. |
| [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | anglais | guide | CC BY-SA 4.0 | Les risques propres aux agents (publié le 9 décembre 2025). |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | anglais | dépôt | MIT | Des scénarios qui mesurent à la fois la sûreté et l'utilité. |
| [Inspect, le sandboxing](https://inspect.aisi.org.uk/sandboxing.html) | anglais | documentation | accès libre | Évaluer un agent dans un environnement isolé. |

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

- TODO(vérifier) : le comportement de seccomp et des capabilities avec Docker sous WSL 2 et sous macOS, où les conteneurs tournent dans une machine virtuelle Linux.
- TODO(vérifier) : la mémoire totale (modèle local, Docker et agent) sur un PC de 8 Go, et le modèle local à conseiller.
- TODO(vérifier) : le temps d'arrêt réel pendant une génération avec un modèle local : la limite de 2 secondes doit être mesurée sur 2 cœurs.
- TODO(vérifier) : la possibilité d'essayer gVisor ou une machine virtuelle sur la machine minimale, sous WSL compris.
- TODO(vérifier) : la taille de l'image Python retenue et la version de Docker, avec la date du relevé.
- TODO(vérifier) : les outils de test et les résultats publiés d'AgentDojo, à relever au moment d'écrire le cours.
- TODO(vérifier) : le mini-projet demandé en plus pour sauter ce module n'est pas défini dans le programme : contenu et critère à fixer par le mainteneur.
- TODO(vérifier) : la taille du module (8 chapitres, 51 leçons) : à confirmer par le mainteneur en validant la fiche.
- TODO(vérifier) : les termes du vocabulaire absents de docs/glossaire.md sont à y ajouter avant d'écrire le cours.
