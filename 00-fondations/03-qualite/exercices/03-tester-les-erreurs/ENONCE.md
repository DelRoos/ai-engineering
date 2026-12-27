---
id: "0.3-ex03"
titre: "Tester les refus de la caisse d'entraide"
module: "0.3"
objectifs: [O1]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Tester les refus de la caisse d'entraide

**Objectif évalué** : O1 — écrire des tests automatiques avec pytest.

## Contexte

À Ouagadougou, les couturières d'un atelier gardent une caisse d'entraide. Rasmata tient les comptes avec un petit programme, `savings.py`. Quand un retrait est interdit, le programme doit le refuser et dire pourquoi.

Le code est juste aujourd'hui. Rasmata veut des tests qui la préviennent si quelqu'un casse un refus demain. Les règles et les montants sont inventés pour l'exercice.

## Le code à tester

La fonction `withdraw(fund, amount)` retire `amount` FCFA de la caisse. Elle renvoie le nouveau solde.

`fund` est un dictionnaire, avec deux clés :

- `"balance"` : le solde, en FCFA ;
- `"withdrawals"` : la liste des retraits déjà faits.

Voici un retrait accepté :

```python
>>> fund = {"balance": 12_000, "withdrawals": []}
>>> withdraw(fund, 2_500)
9500
>>> fund
{'balance': 9500, 'withdrawals': [2500]}
```

La fonction refuse trois sortes de retraits. Elle les contrôle dans cet ordre :

| Retrait refusé | Erreur levée | Message |
| --- | --- | --- |
| Montant nul ou négatif | `ValueError` | `montant refusé : il doit être plus grand que 0 FCFA` |
| Montant qui n'est pas un multiple de 500 | `ValueError` | `montant refusé : il doit être un multiple de 500 FCFA` |
| Montant plus grand que le solde | `NotEnoughMoneyError` | `solde insuffisant : … FCFA en caisse` |

`NotEnoughMoneyError` est une exception personnalisée, définie dans `savings.py`. Un retrait refusé ne change rien à la caisse : ni le solde, ni la liste.

## Ce que tu dois faire

Dans `starter/`, lis `savings.py` **sans le modifier**. Puis complète `test_savings.py`. Garde les noms des quatre tests.

1. Écris en haut du fichier les imports dont tu as besoin : `pytest`, puis `withdraw` et `NotEnoughMoneyError`, qui viennent de `savings`.
2. Remplace chaque ligne `raise NotImplementedError(...)` par ton test :

| Test | Ce qu'il doit vérifier |
| --- | --- |
| `test_amount_must_be_positive` | Un montant nul ou négatif est refusé : le type d'erreur **et** la raison |
| `test_amount_must_be_multiple_of_500` | Un montant qui n'est pas un multiple de 500 est refusé : le type d'erreur **et** la raison |
| `test_not_enough_money` | Un montant plus grand que le solde est refusé, avec le bon type d'erreur |
| `test_refused_withdrawal_changes_nothing` | Après un refus faute d'argent, le solde **et** la liste sont comme avant |

Dans chaque test, crée ta propre caisse et choisis tes montants. Le retrait ne doit enfreindre **qu'une seule** règle : sinon, tu ne sais pas quel refus tu testes.

## Lancer tes tests

Ouvre ton terminal Ubuntu, active l'environnement et va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/03-tester-les-erreurs/starter
python -m pytest
```

Au départ, les quatre tests échouent avec `NotImplementedError` : c'est normal, ils ne sont pas écrits. Écris-en un, enregistre, puis relance. À la fin, tu dois lire `4 passed`.

## Vérifier ton travail

Quatre tests verts ne suffisent pas : un bon test doit aussi **échouer** quand le code est faux. La vérification lance donc tes tests sur le code juste, puis sur cinq versions fausses de `savings.py`. Par exemple, l'une d'elles accepte tous les retraits.

Depuis la racine du dépôt :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/03-tester-les-erreurs
```

Tous les contrôles doivent passer. Le message « reste vert alors que… » veut dire que ton test n'a pas vu l'erreur d'une version fausse. Le mot `skipped` compte les contrôles mis de côté : ils attendent que ton test réussisse d'abord sur le code juste.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
