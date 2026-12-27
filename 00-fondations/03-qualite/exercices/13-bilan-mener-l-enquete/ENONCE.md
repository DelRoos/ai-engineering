---
id: "0.3-ex13"
titre: "Bilan : mener l'enquête"
module: "0.3"
objectifs: [O3]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Bilan : mener l'enquête

**Objectif évalué** : O3 — trouver et corriger un bug avec méthode (trace d'erreur, débogueur).

## Contexte

À Tamatave, à Madagascar, Fara tient une petite boutique de crédit téléphonique. Un programme calcule le crédit de ses clients, prépare leurs tickets et désigne le gagnant du jour. Il ne plante jamais. Pourtant, cette semaine, trois clients se sont plaints.

Fara te confie le programme et les trois plaintes. À toi de retrouver chaque bug, puis de le corriger.

## La règle

Ces tarifs sont inventés pour l'exercice. Les montants sont des nombres entiers d'ariary (Ar), la monnaie de Madagascar. Ce sont toujours des multiples de 100.

- **Le crédit.** Le client reçoit le montant payé. À partir de 10 000 Ar, il reçoit 10 % de crédit en plus. À partir de 30 000 Ar, il reçoit 20 % en plus, à la place des 10 %.
- **Le ticket.** Il liste les services du forfait, puis les options demandées par **ce** client, dans l'ordre. Rien d'autre. Le forfait Famille contient les appels et les SMS. Le forfait Étudiant contient les SMS et internet.
- **Le gagnant du jour.** C'est le client qui a payé la plus grosse recharge. En cas d'égalité, c'est le premier de la journée. La boutique affiche aussi le classement, de la plus grosse recharge à la plus petite.

La règle a toujours raison. Si le programme donne autre chose, c'est lui qui est faux.

## Les trois plaintes

**Plainte 1, Hanta.** « L'affiche promet 10 % en plus à partir de 10 000 Ar. J'ai payé 10 000 Ar, en billets tout neufs. Je n'ai reçu que 10 000 Ar de crédit ! Mon frère a payé 12 000 Ar le même jour, et il a bien eu son bonus. »

**Plainte 2, Voahirana.** « J'ai pris le forfait Famille, sans option. Mon ticket dit : appels, SMS, radio. Je n'ai jamais demandé la radio ! Je suis passée vers midi. Juste avant moi, un monsieur a pris le même forfait, avec la radio. » Fara ajoute : « J'ai fermé le programme, je l'ai relancé, et j'ai refait son ticket. Il était juste. »

**Plainte 3, Naivo.** « Hier, nous étions deux clients. Mamy a payé 9 000 Ar, et moi 15 000 Ar. Le programme a désigné Mamy ! Avant-hier, le nom affiché était pourtant le bon. »

Tout ce que disent les clients est vrai. Mais un détail ne sert pas toujours à l'enquête.

## Ce que tu dois faire

Tu travailles dans le dossier `starter/`. Il contient deux fichiers, et tu gardes leurs noms :

- `shop.py` : le programme de la boutique, avec ses bugs.
- `test_shop.py` : trois tests à écrire, un par plainte.

Voici les fonctions de `shop.py` :

| Fonction | Ce qu'elle renvoie | Exemple d'appel |
| --- | --- | --- |
| `compute_credit(amount)` | le crédit reçu, un nombre entier | `compute_credit(12_000)` |
| `build_ticket(pack, options)` | la liste des services du ticket | `build_ticket("Étudiant", ["sport"])` |
| `find_winner(lines)` | le nom du gagnant | `find_winner(["Lanto;3000"])` |
| `rank_clients(lines)` | la liste des noms, dans l'ordre du classement | `rank_clients(["Lanto;3000"])` |
| `read_sales(lines)` | les couples (client, montant), pour les deux fonctions précédentes | `read_sales(["Lanto;3000"])` |

Une ligne de vente s'écrit `client;montant`. Sans option, `options` est une liste vide : `[]`.

### 1. Reproduire les trois plaintes

Ouvre ton terminal Ubuntu, active l'environnement, puis va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/13-bilan-mener-l-enquete/starter
code .
python -m pytest
```

Les trois tests échouent avec `NotImplementedError` : ils ne sont pas encore écrits. Dans `test_shop.py`, importe les fonctions utiles depuis `shop`. Puis écris les tests, sans toucher à `shop.py` :

| Test | Ce qu'il rejoue |
| --- | --- |
| `test_complaint_1_credit` | la plainte de Hanta |
| `test_complaint_2_ticket` | la plainte de Voahirana |
| `test_complaint_3_winner` | la plainte de Naivo |

Chaque test rejoue l'histoire **telle que le client la raconte**, puis compare avec le résultat **juste**, calculé avec la règle. Il doit suffire à lui seul : lancé sans les autres, il montre encore le bug.

Relance `python -m pytest`. Tu dois lire `3 failed`, sans `NotImplementedError`. Vérifie sur chaque ligne `E` que le résultat faux est bien celui de la plainte. Un test est déjà vert ? La plainte n'est pas encore reproduite : relis-la.

### 2. Mener l'enquête, une plainte à la fois

Choisis une plainte. Prends une feuille et remplis un carnet, comme en leçon 3.5 :

| Plainte | Hypothèse | Prédiction | Expérience | Observé |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

Pour relancer un seul test, donne son nom :

```bash
python -m pytest test_shop.py::test_complaint_1_credit
```

Pour observer, prends l'outil que tu préfères : un `print(f"{…=}")`, `breakpoint()`, ou le débogueur de VS Code, réglé comme en leçon 3.2. Écris ta prédiction **avant** de lancer. Tu peux trouver une cause en lisant le code. C'est alors une hypothèse : fais quand même une expérience pour la vérifier.

### 3. Corriger la cause

Avant de modifier `shop.py`, complète cette phrase sur ta feuille : « le bug arrive parce que… ». Puis :

1. corrige ce qui suit « parce que », en changeant le moins de lignes possible ;
2. relance les trois tests : celui de la plainte devient vert, et aucun test vert ne redevient rouge ;
3. cherche la même faute ailleurs dans `shop.py`. Si tu la trouves, ajoute un test avec le nom que tu veux, puis corrige ;
4. passe à la plainte suivante.

Garde les noms des fonctions. Ne change jamais un résultat attendu juste pour obtenir du vert.

### 4. Ranger

Retire de tes deux fichiers les `print` et les `breakpoint()` de l'enquête. Relance `python -m pytest` : tu dois lire `3 passed`, ou plus si tu as ajouté des tests.

## Vérifier ton travail

Reviens à la racine du dépôt, puis lance le contrôle :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/13-bilan-mener-l-enquete
```

Tu peux le lancer après chaque plainte. Le début du message dit ce qui est en cause :

| Début du message | Ce qui est jugé | Ce que tu corriges |
| --- | --- | --- |
| `TES TESTS` | Le contrôle remplace ton `shop.py` par le sien. Tes tests doivent être verts avec un code juste. Le test de chaque plainte doit être rouge quand son bug est là. | `test_shop.py` |
| `TON CODE` | Ton `shop.py` doit régler la plainte, et aussi des cas du même genre que tu n'as pas choisis. | `shop.py`, avec un test s'il en manque un |

Une correction qui traite seulement l'exemple du client est donc refusée. Le code d'une plainte est regardé seulement quand son test est écrit.

Le contrôle **ne peut pas voir** ton carnet, ni l'outil que tu as utilisé. Personne ne te surveille : fais l'enquête pour toi, c'est elle que tu apprends ici.

## Pour toi, avant de finir

Dans chaque plainte, quel détail t'a le plus aidé à trouver la cause ? Et lequel ne servait à rien ? Réponds en trois phrases, sur papier. Cette question n'est pas notée.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
