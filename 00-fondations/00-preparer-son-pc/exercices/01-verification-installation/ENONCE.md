---
id: "0.0-ex01"
titre: "La vérification de ton installation"
module: "0.0"
objectifs: [O1, O2, O3, O4, O5]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# La vérification de ton installation

**Objectifs évalués** : O1 à O5 — vérifier ton matériel, tes outils (Python 3.11+, Git, `pytest`, `ruff`), ton dépôt cloné et ta capacité à lire un message d'erreur.

## Contexte

Awa veut savoir si elle peut commencer Python. Tu vas vérifier ton installation sans écrire de code.
Tu peux faire cet exercice sans connexion après l’installation des outils.

## Ce que tu dois faire

Depuis le dossier de la formation, active `.venv` comme au chapitre 4. Lance ensuite cette commande.

```bash
python 00-fondations/00-preparer-son-pc/exercices/01-verification-installation/diagnostic.py
```

Corrige chaque problème signalé avant de continuer. Le diagnostic ne mesure ni ta RAM ni ton disque.
Ouvre `starter/observations.txt` dans le dossier de cet exercice. Complète les lignes après le signe `=`, sans guillemets.

- **version** — Recopie le numéro complet de Python affiché par le diagnostic.
- **editeur** — Dans VS Code, ouvre le fichier d’accueil à la racine du dépôt. Recopie son nom avec son extension.
- **erreur** — Dans le message fictif ci-dessous, relève le type d’erreur sur la dernière ligne.
- **materiel** — Vérifie ton système 64 bits, tes deux cœurs au minimum, tes 4 Go de RAM et tes 40 Go libres. Si ces conditions sont réunies, écris `prêt`. Sinon, reprends le chapitre 1.

## Exemple de message à lire

```text
Traceback (most recent call last):
  File "ventes.py", line 2
NameError: name 'stock' is not defined
```

## Vérifier ton travail

Enregistre tes réponses puis lance la vérification depuis la racine.

```bash
python outils/check.py 00-fondations/00-preparer-son-pc
```

Si une réponse manque, le message te dit quelle ligne compléter. Après la réussite, commence le module 0.1.

## Si tu bloques

Ouvre `indices.md` et découvre une seule piste à la fois.
