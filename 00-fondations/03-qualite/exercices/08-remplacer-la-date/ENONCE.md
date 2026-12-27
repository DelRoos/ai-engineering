---
id: "0.3-ex08"
titre: "Remplacer la date du jour"
module: "0.3"
objectifs: [O1]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Remplacer la date du jour

**Objectif évalué** : O1 — écrire des tests automatiques avec pytest.

## Contexte

À Lubumbashi, Mwamba s'occupe d'une bibliothèque de quartier. Un livre rendu trop tard coûte une petite amende. Un programme la calcule, dans `fines.py` (*fine* veut dire « amende »).

Mwamba a déjà écrit un test. Il était vert le jour même, et rouge la semaine suivante. Le code n'avait pas changé, mais la date, oui. Mwamba a effacé ce test. À toi d'en écrire quatre qui donnent le même résultat tous les jours.

## La règle

La règle et les montants sont inventés pour l'exercice. L'amende est en francs congolais (FC).

- Un livre rendu avant la date prévue, ou ce jour-là, ne coûte rien.
- Il y a une tolérance : jusqu'à 2 jours de retard **inclus**, l'amende est de 0 FC.
- À partir de 3 jours de retard, l'amende est de 200 FC par jour. **Tous** les jours de retard comptent, y compris les deux premiers.
- L'amende ne dépasse jamais 5 000 FC.

Par exemple, un livre rendu avec 4 jours de retard coûte 4 × 200 = 800 FC.

## Le code à tester

`fines.py` est donné, et il est juste. Il contient deux fonctions :

| Fonction | Ce qu'elle fait |
| --- | --- |
| `get_today()` | Renvoie la date du jour, lue sur le PC |
| `compute_fine(due_date)` | Renvoie l'amende d'un livre rendu aujourd'hui. `due_date` est la date de retour prévue |

`compute_fine` ne reçoit pas la date du jour : elle la demande à `get_today`. Pour compter les jours de retard, elle soustrait deux dates, comme au module 0.1 :

```python
>>> from datetime import date
>>> (date(2026, 9, 8) - date(2026, 9, 3)).days
5
```

## Ce que tu dois faire

Dans `starter/`, lis `fines.py` **sans le modifier**. Puis complète `test_fines.py`. Garde les noms des quatre tests.

1. Écris en haut du fichier les deux imports dont tu as besoin : `date`, qui vient de `datetime`, et le module `fines` tout entier.
2. Dans les parenthèses de chaque test, demande la fixture `monkeypatch`.
3. Remplace chaque ligne `raise NotImplementedError(...)` par ton test :

| Test | Ce qu'il doit vérifier |
| --- | --- |
| `test_early_return_is_free` | Un livre rendu quelques jours **avant** la date prévue ne coûte rien |
| `test_last_free_day` | Le dernier jour de tolérance ne coûte rien |
| `test_every_late_day_counts` | Après la tolérance, tous les jours de retard sont payés. Garde une amende sous le maximum |
| `test_fine_has_a_maximum` | Avec un très long retard, l'amende s'arrête au maximum |

Chaque test choisit **deux** dates : le jour « d'aujourd'hui », donné par ton remplacement, et la date de retour prévue. Écris-les en entier, comme `date(2026, 9, 3)`. Ne lis jamais la date du PC dans tes tests.

Fais chaque remplacement avec `monkeypatch`, pour que pytest remette la vraie fonction à la fin du test. Calcule les amendes attendues à la main, avec la règle.

## Lancer tes tests

Ouvre ton terminal Ubuntu, active l'environnement et va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/08-remplacer-la-date/starter
python -m pytest
```

Au départ, les quatre tests échouent avec `NotImplementedError` : c'est normal, ils ne sont pas écrits. Écris-en un, enregistre, puis relance. À la fin, tu dois lire `4 passed`.

## Vérifier ton travail

Quatre tests verts aujourd'hui ne prouvent pas qu'ils seront verts demain. La vérification lance donc tes tests **à deux dates très éloignées**, en 2009 et en 2071. Elle ne touche pas à l'horloge de ton PC : elle change seulement la date que Python donne à tes tests.

Elle les lance aussi sur une version fausse de `fines.py`. Chaque test doit alors devenir rouge.

Depuis la racine du dépôt :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/08-remplacer-la-date
```

Tous les contrôles doivent passer. Le message « reste vert alors que… » veut dire que ton test n'a pas vu l'erreur de la version fausse. Le mot `skipped` compte les contrôles mis de côté : ils attendent que ton test réussisse d'abord sur le code juste.

## Pour toi, avant de finir

Mwamba peut encore changer ses fonctions. Comment écrire `compute_fine` pour que tes tests n'aient plus rien à remplacer ? Réponds en une phrase, sur papier. Cette question n'est pas notée : la réponse est dans la leçon 2.4.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
