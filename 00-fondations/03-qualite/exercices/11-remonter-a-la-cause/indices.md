# Indices — Remonter à la cause

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste pour chaque panne</summary>

- **Panne 1.** Compare le nom de ville du message et le nom écrit dans `fares.py`. Il y a deux caractères de plus à l'écran, mais ils représentent un seul signe invisible. D'où peut-il venir ?
- **Panne 2.** La fonction refuse le nombre qu'elle a reçu, et elle a raison. Combien de voyageurs y a-t-il vraiment dans cette vente ?
- **Panne 3.** La recette est trop haute, pas trop basse. Quelles ventes pourraient être comptées en trop ?

</details>

<details>
<summary>Indice 2 — La méthode</summary>

**Panne 1.** Suis le nom de la ville à l'envers. `compute_price` le reçoit de `price_sales`, qui le lit dans `sale`. Quelle fonction a fabriqué `sale` ? Elle a déjà fini son travail, donc le traceback ne la montre pas. Regarde comment elle découpe chaque ligne du fichier, et ce qui se trouve tout au bout de la ligne.

**Panne 2.** Regarde les deux valeurs données à `compute_price` dans `price_sales`. Relis la première phrase de la règle. Compare aussi avec `count_by_town`, qui compte les voyageurs.

**Panne 3.** Fais deux contrôles :

1. juste avant `remove_cancelled`, combien de ventes y a-t-il dans `sales` ? Compare avec le fichier ;
2. juste après, laquelle des ventes de `paid` ne devrait pas y être ?

Cherche cette vente dans `sales.csv`, et regarde la ligne juste au-dessus d'elle.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

**Panne 1.** Une ligne lue dans un fichier se termine par `\n`, le retour à la ligne. Une méthode du texte, vue au module 0.1, enlève les blancs aux deux bouts. Appelle-la avant `split`.

**Panne 2.** Le nombre de billets, c'est les adultes **et** les enfants. Une seule ligne de `price_sales` change.

**Panne 3.** `remove_cancelled` retire des éléments de la liste qu'elle est en train de parcourir. Après un retrait, les ventes suivantes avancent d'une place, et la boucle en saute une. Construis plutôt une nouvelle liste, avec seulement les ventes à garder :

```python
    return [… for … in sales if …]
```

</details>

<details>
<summary>La vérification dit : la recette est juste, mais pas les voyageurs par ville ?</summary>

Tu as nettoyé le nom de la ville juste avant de chercher son prix. Mais `count_by_town` se sert du même nom, et le reçoit encore sale. Retire cette réparation, et nettoie le nom là où il est lu.

</details>

<details>
<summary>Le débogueur ne s'arrête pas ?</summary>

- Avec VS Code, regarde quel fichier est affiché quand tu tapes `F5` : ce doit être `day_report.py`. Le point d'arrêt, lui, peut être dans un autre fichier.
- Tu lis `No such file or directory: 'sales.csv'` ? Le programme n'est pas lancé depuis `starter/`. Dans le terminal, va dans ce dossier. Dans VS Code, ouvre ce dossier avec `code .`.
- Avec pdb, si le programme affiche son bilan sans planter, la panne 2 est déjà corrigée.

</details>

<details>
<summary>La valeur de PAID_COUNT est refusée ?</summary>

On demande le nombre lu dans le programme **avant** ta correction, pas le nombre juste. Vérifie aussi l'endroit : la ligne `paid = remove_cancelled(sales)` doit être déjà exécutée. La ligne surlignée est la prochaine, elle n'est pas encore faite.

</details>
