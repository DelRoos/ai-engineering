---
id: "0.3-ex06"
titre: "Trouver les oublis"
module: "0.3"
objectifs: [O1, O2]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Trouver les oublis

**Objectifs évalués** : O2 — mesurer la couverture de tests d'un module. O1 — écrire des tests pytest qui couvrent les cas normaux, les cas limites et les erreurs.

## Contexte

À San-Pédro, en Côte d'Ivoire, une coopérative achète des sacs de cacao aux planteurs. Affoué tient la caisse. Son programme, `cocoa.py`, calcule la somme à payer pour chaque sac.

Serge a déjà écrit deux tests, et les deux sont verts. Affoué se demande ce qu'il a oublié. Tu vas trouver les oublis avec la couverture, puis écrire les tests qui manquent.

Le code est donné, complet et juste. **Tu ne le corriges pas : tu écris seulement des tests.**

## La règle de la coopérative

Cette règle et ces prix sont inventés pour l'exercice.

- Un sac dont l'humidité dépasse 12 % est refusé.
- Un kilo de première qualité est payé 1 000 FCFA. Un kilo de deuxième qualité est payé 800 FCFA.
- Si l'humidité dépasse 8 %, on enlève 100 FCFA au prix de chaque kilo. C'est la **retenue**.
- Un sac de 60 kg ou plus reçoit une **prime** de 2 000 FCFA, une seule fois par sac.

La fonction s'appelle `compute_payment(weight, grade, moisture)`. Elle reçoit, dans cet ordre :

- `weight` : le poids du sac, en kilos ;
- `grade` : la qualité, `1` ou `2` ;
- `moisture` : l'humidité, en pour cent.

Elle renvoie la somme à payer, en FCFA. Si le sac est refusé, elle lève une `ValueError`, avec un message qui commence par « sac trop humide ».

**Exemple calculé à la main.** Un sac de 62 kg, de deuxième qualité, avec 9 % d'humidité :

1. le prix du kilo : 800 − 100 = 700 FCFA, car 9 % dépasse 8 % ;
2. le sac : 62 × 700 = 43 400 FCFA ;
3. la prime : 43 400 + 2 000 = 45 400 FCFA.

## Ce que tu dois faire

Tu travailles dans le dossier `starter/`. Il contient `cocoa.py`, à lire sans le modifier, et `test_cocoa.py`, à compléter.

### 1. Mesure la couverture

Ouvre ton terminal Ubuntu, active l'environnement, puis va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/06-trouver-les-oublis/starter
code .
python -m pytest --cov=cocoa --cov-branch --cov-report=term-missing
```

Tu lis `unrecognized arguments` ? Il te manque pytest-cov, installé dans la leçon 2.1. Lance `python -m pip install pytest-cov==7.1.0` (environ 290 Ko, une seule fois), puis recommence.

Voici un extrait de la sortie, relevée le 27 décembre 2026 :

```text
Name       Stmts   Miss Branch BrPart  Cover   Missing
------------------------------------------------------
cocoa.py      17      2      8      3    80%   13, 18, 20->22
------------------------------------------------------
TOTAL         17      2      8      3    80%
============================== 2 passed in 0.15s ===============================
```

Deux tests verts, 80 % de couverture : le chiffre semble bon. Pourtant, `Missing` montre trois oublis.

### 2. Traduis chaque oubli

Ouvre `cocoa.py` dans VS Code. Pour chaque élément de `Missing`, note sur papier :

1. ce que fait cette ligne, ou ce que fait Python quand il prend ce chemin ;
2. la phrase de la règle qui correspond ;
3. un sac qui passerait par là : son poids, sa qualité, son humidité.

Fais-le avant de lire l'étape 3.

### 3. Écris les tests qui manquent

Voici les trois tests à ajouter à la fin de `test_cocoa.py`. Garde exactement ces noms : la vérification les cherche.

| Test à écrire | Ce qu'il vérifie | Oubli de `Missing` |
| --- | --- | --- |
| `test_too_wet_sack` | Un sac trop humide est refusé avec une `ValueError` | à trouver |
| `test_moist_sack` | Un sac humide, mais accepté, est payé avec la retenue | à trouver |
| `test_light_sack` | Un sac trop léger ne reçoit pas la prime | à trouver |

- Choisis tes propres sacs, différents de l'exemple.
- Calcule chaque somme à la main, **sans lancer le code**.
- Un test a besoin de `pytest` : ajoute son `import` en haut du fichier.
- Garde les deux tests de Serge comme ils sont.

Écris **un seul test à la fois**. Enregistre, puis relance la commande de l'étape 1. Un élément doit disparaître de `Missing`. Si rien ne disparaît, ton sac ne passe pas par l'oubli que tu vises.

### 4. Arrive à 100 %

Avec les trois tests, tu dois lire `5 passed`, `100%`, et plus rien sous `Missing`.

### 5. Vérifie que 100 % ne suffit pas

Dans `cocoa.py`, écris `MOISTURE_CUT = 10`, une faute volontaire, et enregistre. Les planteurs seraient trop payés. Relance la commande de l'étape 1.

Le tableau affiche toujours `100%`. L'outil sait que la ligne a été exécutée, pas que la somme est juste. Seul `test_moist_sack` doit être rouge, grâce à la somme que tu as calculée à la main. S'il est vert, il ne compare pas la bonne somme : corrige-le.

**Remets ensuite `cocoa.py` comme au départ**, puis relance :

```bash
git restore cocoa.py
```

Cette commande efface tes changements dans ce fichier seulement. Tes tests ne bougent pas.

## Vérifier ton travail

Reviens à la racine du dépôt, puis lance la vérification :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/06-trouver-les-oublis
```

Cette commande ne mesure pas la couverture : tu l'as fait toi-même. Elle juge **tes tests**. Ils doivent d'abord réussir sur le code juste. Elle les lance ensuite sur trois versions fausses de `cocoa.py`, une par oubli. Chaque test doit échouer sur la version qui le concerne. Un test sans `assert` donne 100 % de couverture, mais il est refusé ici.

## Pour toi, avant de finir

Relis la règle. Elle contient trois nombres où la réponse change : 12 %, 8 % et 60 kg. Tes tests essaient-ils exactement ces valeurs ? La couverture, elle, est déjà à 100 %. Cette question n'est pas notée, mais tu peux ajouter ces cas limites.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
