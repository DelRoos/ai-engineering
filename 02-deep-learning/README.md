---
id: "etape-2"
titre: "Étape 2 — Deep learning"
ordre: 2
statut: brouillon
---

# Étape 2 — Deep learning

**Objectif** : comprendre les réseaux de neurones de l'intérieur et savoir entraîner, adapter et alléger un modèle avec PyTorch.

**Matériel** : 8 Go de RAM, aucun GPU. Tout s'entraîne sur processeur ; le GPU gratuit de Colab ou Kaggle est une option pour aller plus vite.

## Modules

| Module | Dossier | Contenu | Exercice clé |
| --- | --- | --- | --- |
| 2.1 Réseaux de neurones de zéro | `01-reseaux-de-zero/` | Perceptron, couches denses, activations, rétropropagation, fonctions de perte | Mini-réseau en NumPy pur, sans bibliothèque |
| 2.2 PyTorch | `02-pytorch/` | Tenseurs, autograd, Dataset et DataLoader, boucle d'entraînement, entraînement efficace sur processeur | Reproduire 2.1 en PyTorch et comparer |
| 2.3 Vision par ordinateur | `03-vision/` | CNN, augmentation de données, transfer learning (MobileNet, EfficientNet-B0), détection d'objets | Fine-tuning d'un modèle pré-entraîné sur 500 images, en moins de 30 minutes sur processeur |
| 2.4 Séquences et Transformers | `04-transformers/` | Embeddings, attention, architecture Transformer, tokenisation, Hugging Face | Coder un mini-Transformer qui génère du texte, entraîné sur processeur |
| 2.5 Entraîner efficacement | `05-entrainer-efficacement/` | Régularisation, taux d'apprentissage, MLflow en local, quantification, distillation, export ONNX | Réduire la taille d'un modèle de 4 fois en perdant moins de 2 points de précision |
| 2.6 Entraînement distribué (théorie et expérience réduite) | `06-entrainement-distribue/` | Data parallelism (DDP, all-reduce des gradients, communication et calcul) ; model parallelism (tensor parallel de Megatron, pipeline parallel avec GPipe et 1F1B) ; sharding (ZeRO 1, 2 et 3, FSDP, DeepSpeed) ; gradient checkpointing ; budget mémoire (poids, gradients, états de l'optimiseur, activations) ; budget temps (FLOPs par token, taux d'utilisation, surcoût de communication) ; mixed precision (FP16, BF16, FP8) | TP 2.6 : entraîner sur 2 processus avec DDP, puis simuler FSDP |
| 2.7 Performance engineering et profilage | `07-performance-profilage/` | Profilage CPU (`cProfile`, `py-spy`, `perf`, flame graphs) et GPU (`torch.profiler`, Nsight, TensorBoard) ; goulots CPU, GPU, I/O et mémoire ; DataLoader (`num_workers`, `pin_memory`, `persistent_workers`, prefetching) ; mémoire (gradient checkpointing, mixed precision) ; opérateurs (fusion, produit matriciel, quantification des activations) ; mesure sous charge concurrente (throughput, latence) | TP 2.7 : rendre un pipeline d'entraînement 3 fois plus rapide |

## Projet 2 — Détection de maladies des plantes sur mobile (`projet/`)

> La version 2.0 du programme (18 décembre 2026) renforce ce projet : la liste complète des livrables et des critères est dans [docs/programme.md](../docs/programme.md).

Un classifieur d'images de feuilles (manioc, maïs, cacao) entraîné par transfer learning sur processeur en moins d'une heure, puis quantifié pour tourner hors ligne sur un smartphone d'entrée de gamme.

- **Livrables** : modèle publié sur Hugging Face, démo en ligne, fiche du modèle (model card).
- **Critères** : précision mesurée sur un jeu de test séparé, taille et temps d'inférence documentés.
- **Point de contrôle sécurité et éthique** : performance mesurée séparément par région ou type de culture, limites du modèle écrites dans la model card.

## Consolidation 1 (après cette étape)

Tu reproduis un résultat publié récent sur ta machine et tu rédiges une note de reproduction dans `papers/`. Utilise aussi cette pause pour terminer un projet en retard ou revoir les étapes 1 et 2.

## Anglais

README et commentaires de code en anglais.

## État

Module ajouté le 18 décembre 2026, fiche écrite le 26 décembre 2026 (à valider par le mainteneur) : 2.6.

Les fiches des modules 2.1 à 2.5 et 2.7 sont écrites (`fiche.md`, statut brouillon, à valider par le mainteneur) : objectifs, chapitres et leçons. Aucun cours n'est encore rédigé. La plateforme affiche chaque fiche sur `/modules/<slug>`.
