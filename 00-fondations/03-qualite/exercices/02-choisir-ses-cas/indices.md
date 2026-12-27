# Indices — Choisir ses cas pour le tarif des bagages

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dessine une ligne avec les poids, de 1 kg à 60 kg. Trace un trait à chaque endroit où le prix change. Combien de traits vois-tu ? Quel poids se trouve juste à gauche de chaque trait, et lequel juste à droite ?

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Souligne dans la règle les mots « inclus », « au-dessus de », « à moins de » et « à partir de ». Ils disent de quel côté du bord se trouve le nombre écrit.
2. Il y a deux bords. Pour chacun, note le dernier poids d'une tranche et le premier de la suivante. Ce sont deux kilos qui se suivent.
3. À côté de chaque poids, écris le prix donné par la règle.
4. Pour les trois cas normaux, prends un poids vers le milieu de chaque tranche. La dernière tranche n'a pas de fin : prends un poids bien au-dessus de son début.
5. Écris un test par ligne de ton tableau.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Chaque test tient en une ligne, avec ton poids et ton prix à la place des points :

```python
assert luggage_fee(...) == ...
```

« Jusqu'à 15 kg inclus » : 15 est encore gratuit, donc le premier poids payant est le kilo suivant. « À partir de 40 kg » : 40 paie déjà le tarif lourd, donc le dernier poids au tarif standard est le kilo d'avant.

</details>

<details>
<summary>Un test reste vert quand tous les prix sont faux ?</summary>

Ce test ne compare rien. Deux causes sont probables :

- le mot `assert` manque devant la comparaison : Python compare, puis jette la réponse ;
- le test appelle la fonction, mais ne compare pas son résultat au prix avec `==`.

</details>

<details>
<summary>Le contrôle dit que <code>luggage.py</code> a changé ?</summary>

Tu as sans doute laissé un dégât de l'étape 4. Dans `luggage.py`, le premier `if` utilise `<=` et le second utilise `<`. Remets ces deux signes, enregistre, puis relance le contrôle.

</details>
