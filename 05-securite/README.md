---
id: "etape-5"
titre: "Étape 5 — Sécurité, éthique et IA responsable"
ordre: 5
statut: brouillon
---

# Étape 5 — Sécurité, éthique et IA responsable

**Objectif** : livrer des systèmes dignes de confiance. La sécurité et l'éthique sont déjà traitées dans chaque projet depuis l'étape 1 ; cette étape approfondit le sujet et se conclut par l'audit d'un système existant.

## Modules

| Module | Dossier | Contenu | Exercice clé |
| --- | --- | --- | --- |
| 5.1 Sécurité des applications LLM | `01-securite-llm/` | OWASP Top 10 pour les applications LLM : injection de prompt, fuite de données, outils dangereux, permissions minimales, red teaming défensif | Durcir l'agent du projet 3 et documenter chaque protection |
| 5.2 Biais, équité, fiabilité | `02-biais-equite/` | Mesurer les biais (genre, langue, région), hallucinations, explicabilité, supervision humaine | Mesurer les écarts de performance d'un modèle entre groupes |
| 5.3 Données, droit et gouvernance | `03-droit-gouvernance/` | Loi camerounaise n° 2024/017 sur les données personnelles, lois équivalentes des autres pays visés, RGPD, AI Act, transferts de données, licences, model cards et datasheets | Rédiger la fiche de conformité d'un projet |
| 5.4 Alignement et oversight scalaire | `04-alignement-oversight/` | RLHF (pipeline, reward model, PPO, limites) ; DPO, GRPO, DAPO et pourquoi ils marchent ; reward hacking (exemples, détection, mitigation) ; scalable oversight (debate, amplification, iterated distillation, weak-to-strong generalization) ; Constitutional AI ; mesurer quand un agent prend des initiatives ; human-in-the-loop (où placer l'humain, à quel coût, avec quel délai) | TP 5.4 : démontrer un reward hack et le corriger |
| 5.5 Sûreté des agents | `05-surete-agents/` | Sandboxing (processus, conteneur, machine virtuelle, capabilities, seccomp) ; capability control et moindre privilège ; monitoring comportemental (dérive, action non autorisée, tentative d'évasion) ; kill switch (arrêt contrôlé, rollback, journal d'audit) ; containment d'un agent compromis ; red teaming d'agents (injection par un outil, manipulation de la mémoire, exfiltration) ; évaluation par scénarios adverses | TP 5.5 : mettre un agent en sandbox et l'attaquer |
| 5.6 Green AI et IA durable | `06-green-ai/` | Mesure (FLOPs, kWh, gCO2eq, CodeCarbon, MLPerf Power) ; entraînement et inférence, rapport coût/utilité ; leviers (quantification, distillation, pruning, modèles sparse, MoE) ; quand ne pas entraîner, réutiliser ou fine-tuner ; reporting carbone et réglementation (dont la CSRD européenne) ; arbitrage entre petits et grands modèles | TP 5.6 : mesurer et réduire l'empreinte d'un entraînement |

## Points de contrôle dans chaque étape

Un projet n'est pas validé sans son point de contrôle sécurité et éthique.

| Étape | Point de contrôle |
| --- | --- |
| 1 | Consentement et anonymisation des données collectées, aucun secret dans le dépôt Git, revue du code généré par l'assistant |
| 2 | Performance mesurée séparément par région ou type de culture, limites du modèle écrites dans la model card |
| 3 | Tests d'injection de prompt, refus des questions hors périmètre, permissions minimales des outils de l'agent |
| 4 | Gestion des secrets, authentification de l'API, journalisation sans données personnelles, localisation des données conforme à la loi |
| 6 | Fiche de conformité complète publiée avec le capstone |

## Projet 5 — Audit d'un système d'IA (`projet/`)

> La version 2.0 du programme (18 décembre 2026) renforce ce projet : la liste complète des livrables et des critères est dans [docs/programme.md](../docs/programme.md).

Tu audites une application LLM open source choisie dans une liste fournie par la formation : tests d'attaque défensifs en local, mesure des biais, revue de la gestion des données.

- **Livrable** : rapport d'audit avec risques classés par gravité et correctifs proposés.
- Tu corriges ensuite les 3 risques les plus graves dans ton fork et proposes au moins un correctif au projet d'origine (issue ou pull request).
- Des tests automatiques vérifient que les attaques fournies échouent après correction.

## Anglais

Examens oraux et vidéos entièrement en anglais.

## Point d'attention pour les rédacteurs

Les textes de loi évoluent. Chaque référence juridique est citée avec son numéro, sa date et sa source officielle, et vérifiée lors de la relecture expert.

## État

Modules ajoutés le 18 décembre 2026, fiches écrites le 26 décembre 2026 (à valider par le mainteneur) : 5.4, 5.5, 5.6.

Les fiches des modules 5.1 à 5.3 sont écrites (`fiche.md`, statut brouillon, à valider par le mainteneur) : objectifs, chapitres et leçons. Aucun cours n'est encore rédigé. La plateforme affiche chaque fiche sur `/modules/<slug>`.
