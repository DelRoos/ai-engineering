---
id: "etape-1"
titre: "Étape 1 — Développement assisté par IA, données et machine learning classique"
ordre: 1
statut: brouillon
---

# Étape 1 — Développement assisté par IA, données et machine learning classique

**Objectif** : passer de données brutes à un modèle évalué honnêtement, et savoir expliquer ses résultats à un décideur non technique.

**Matériel** : 4 Go de RAM suffisent.

## Modules

| Module | Dossier | Contenu | Exercice clé |
| --- | --- | --- | --- |
| 1.1 Développement assisté par IA | `01-dev-assiste-ia/` | Assistants de code et options gratuites ou locales, décrire une tâche, relire et tester le code généré, limites et risques | Réaliser la même fonctionnalité avec et sans assistant, puis comparer temps, qualité et bugs |
| 1.2 Manipulation de données | `02-manipulation-donnees/` | pandas, nettoyage, valeurs manquantes, jointures, agrégations, visualisation | Analyse exploratoire complète d'un jeu de données réel et sale |
| 1.3 Données terrain : collecte et annotation | `03-donnees-terrain/` | KoboToolbox ou ODK, consentement et anonymisation, Label Studio, accord entre annotateurs, données synthétiques | Collecter et annoter seul au moins 200 exemples réels avec un protocole documenté |
| 1.4 Fondements du ML | `04-fondements-ml/` | Supervisé ou non, surapprentissage, biais/variance, découpage, fuite de données | Repérer et corriger 5 erreurs dans un notebook piégé |
| 1.5 Algorithmes essentiels | `05-algorithmes/` | Régressions, arbres, random forest, gradient boosting, k-means, PCA, recommandation | Régression linéaire codée de zéro, puis avec scikit-learn |
| 1.6 Évaluation et optimisation | `06-evaluation/` | Métriques, validation croisée, hyperparamètres, classes déséquilibrées | Choisir et justifier la bonne métrique pour 4 cas métier |
| 1.7 Feature engineering, pipelines et séries temporelles | `07-features-pipelines/` | Encodage, normalisation, pipelines scikit-learn, séries temporelles, SHAP | Pipeline reproductible de bout en bout |
| 1.8 Communiquer les résultats | `08-communiquer/` | Rapport d'analyse, tableau de bord Streamlit, présentation non technique | Vidéo de présentation de 5 minutes du projet 1 |
| 1.9 Benchmarking rigoureux et méthodologie de mesure | à créer | Warm-up, répétitions, variance, valeurs aberrantes ; biais de mesure (cache CPU, JIT, thermal throttling, charge du système, ordre des tests) ; intervalles de confiance sur une latence (bootstrap, percentiles) ; comparer deux implémentations (Mann-Whitney, bootstrap apparié) ; reproductibilité (seeds, versions, environnement, matériel) ; rapporter un benchmark (moyenne ± écart-type, P50/P95/P99, nombre de runs, matériel, code) | TP 1.9 : benchmark statistiquement valide de 3 implémentations |

## Projet 1 — Modèle de prédiction à impact local (`projet/`)

> La version 2.0 du programme (18 décembre 2026) renforce ce projet : la liste complète des livrables et des critères est dans [docs/programme.md](../docs/programme.md).

Au choix : prédire les prix de produits agricoles sur un marché, ou évaluer le risque de crédit pour la microfinance. Une partie des données est collectée et annotée par l'apprenant (module 1.3).

- **Livrables** : protocole de collecte, notebook d'analyse, pipeline reproductible, application Streamlit en ligne (hébergement gratuit), rapport de 2 pages.
- **Critères** : métrique justifiée, absence de fuite de données, comparaison avec un modèle de référence simple.
- **Point de contrôle sécurité et éthique** : consentement et anonymisation des données collectées, aucun secret dans le dépôt Git, revue du code généré par l'assistant.

## Anglais

README et commentaires de code en anglais.

## État

Modules ajoutés le 18 décembre 2026, fiche à écrire : 1.9.

Les fiches des modules 1.1 à 1.8 sont écrites (`fiche.md`, statut brouillon, à valider par le mainteneur) : objectifs, chapitres et leçons. Aucun cours n'est encore rédigé. La plateforme affiche chaque fiche sur `/modules/<slug>`.
