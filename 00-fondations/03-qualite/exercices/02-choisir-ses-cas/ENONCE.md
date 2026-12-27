---
id: "0.3-ex02"
titre: "Choisir ses cas pour le tarif des bagages"
module: "0.3"
objectifs: [O1]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Choisir ses cas pour le tarif des bagages

**Objectif évalué** : O1 — écrire des tests pytest qui couvrent les cas normaux et les cas limites.

## Contexte

À la gare routière d'Adjamé, à Abidjan, Adjoua pèse les bagages du car pour Bouaké. Un petit programme écrit par Yao lui donne le prix à demander.

Yao va bientôt modifier ce programme. Une erreur d'un seul kilo, et des passagers paieront 2 000 FCFA pour rien. Il te demande des tests qui la verraient tout de suite.

## La règle

Ce tarif est inventé pour l'exercice. Le prix est celui du bagage entier, pas un prix par kilo.

- Jusqu'à 15 kg inclus, le bagage est gratuit.
- Au-dessus de 15 kg et à moins de 40 kg, il coûte 2 000 FCFA : c'est le tarif standard.
- À partir de 40 kg, il coûte 5 000 FCFA : c'est le tarif lourd.

La balance affiche des kilos entiers, à partir de 1. Il n'y a donc pas de cas d'erreur à tester ici.

## Ce que tu dois faire

Le dossier `starter/` contient deux fichiers :

- `luggage.py` : le code de Yao. Il est complet et juste. **Ne le modifie pas.**
- `test_luggage.py` : sept tests à écrire. Garde leurs noms.

La fonction à tester s'utilise ainsi : `luggage_fee(weight)` reçoit un poids en kilos et renvoie un prix en FCFA.

### 1. Choisir les cas sur papier

Trouve les bords de la règle, puis remplis ce tableau. Lis la règle, pas le code. Calcule chaque prix toi-même.

| Test | Type de cas | Poids choisi | Prix attendu |
| --- | --- | --- | --- |
| `test_light_luggage_is_free` | normal | … | … |
| `test_medium_luggage_pays_the_standard_fee` | normal | … | … |
| `test_large_luggage_pays_the_heavy_fee` | normal | … | … |
| `test_last_free_weight` | limite | … | … |
| `test_first_weight_with_the_standard_fee` | limite | … | … |
| `test_last_weight_with_the_standard_fee` | limite | … | … |
| `test_first_weight_with_the_heavy_fee` | limite | … | … |

Pour un cas normal, prends un poids loin des bords. Pour un cas limite, un seul poids convient.

### 2. Lancer les tests vides

Ouvre ton terminal Ubuntu, active l'environnement, puis va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/02-choisir-ses-cas/starter
python -m pytest
```

Les sept tests échouent avec `NotImplementedError` : c'est normal, ils ne sont pas écrits. La dernière ligne ressemble à celle-ci (sortie relevée le 27 décembre 2026, la durée change) :

```text
============================== 7 failed in 0.35s ===============================
```

### 3. Écrire les tests

Dans `test_luggage.py`, remplace chaque ligne `raise NotImplementedError(…)` par ta vérification. Tu peux garder ou effacer le texte entre `"""`. Enregistre et relance `python -m pytest` après chaque test. À la fin, tu dois lire `7 passed`.

### 4. Vérifier que tes tests voient une erreur

Sept tests verts ne prouvent pas que tes poids sont bien choisis. Abîme donc le code exprès, un dégât à la fois :

1. Dans `luggage.py`, remplace `<=` par `<`, enregistre et relance `python -m pytest`. Un test doit devenir rouge. Lequel, et pourquoi ?
2. Remets `<=` avec `Ctrl+Z`. Remplace ensuite le `<` de l'autre `if` par `<=`, enregistre et relance. Un autre test doit devenir rouge.
3. Remets `<`, enregistre et relance : tout doit être vert.

Si tout reste vert après un dégât, il te manque un cas limite.

## Vérifier ton travail

Reviens à la racine du dépôt, puis lance le contrôle :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/02-choisir-ses-cas
```

Il lance tes tests sur le code juste, puis sur des versions fausses de `luggage.py`. Tes tests doivent réussir sur la première et repérer toutes les autres. Si un contrôle échoue, lis son message : il dit ce que tes tests ne surveillent pas.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
