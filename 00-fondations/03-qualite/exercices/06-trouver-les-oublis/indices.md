# Indices — Trouver les oublis

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `Missing`, un nombre seul est une ligne que rien n'a lancée. Deux nombres avec une flèche sont un chemin jamais pris : de la première ligne, directement à la seconde.

Regarde maintenant les deux sacs de Serge. Sont-ils secs ou humides ? Légers ou lourds ? Ce qu'ils ont en commun explique les trois oublis.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour chaque oubli :

1. Remonte au `if` qui décide. Pour une ligne seule, c'est le `if` juste au-dessus : sa condition doit être vraie. Pour la flèche, le `if` est au départ de la flèche : sa condition doit être fausse.
2. Choisis un sac qui remplit cette condition. Pour le reste, prends des valeurs ordinaires : un seul changement à la fois.
3. Calcule la somme dans l'ordre de la règle : prix du kilo, retenue, multiplication par le poids, prime.
4. Écris le test, relance la mesure, et regarde ce qui a disparu de `Missing`.

Attention au sac humide : s'il dépasse aussi 12 %, il est refusé avant la retenue.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

- **Ligne 13**, le refus : il faut plus de 12 % d'humidité. Il n'y a pas de somme à comparer. Appelle la fonction dans un bloc `with pytest.raises(…, match="…"):`, comme en leçon 1.5.
- **Ligne 18**, la retenue : il faut plus de 8 % d'humidité, et 12 % au plus. Le kilo perd 100 FCFA avant la multiplication.
- **Chemin `20->22`**, sans la prime : il faut moins de 60 kg. La somme est le poids multiplié par le prix du kilo, rien de plus.

Les deux derniers tests ont la même forme que ceux de Serge :

```python
def test_…():
    assert compute_payment(…, …, …) == …
```

</details>

<details>
<summary>100 % de couverture, mais la vérification dit « reste vert » ?</summary>

Ton test exécute la ligne sans vérifier le résultat. Regarde trois choses :

- il contient `assert`, avec `==` et une somme exacte ;
- cette somme est un nombre écrit par toi, pas un calcul avec `MOISTURE_CUT` ou une autre constante de `cocoa.py` : si la constante est fausse, ton calcul le devient aussi ;
- ton sac correspond au nom du test : un sac de 60 kg, par exemple, reçoit encore la prime.

</details>

<details>
<summary>Tu lis « No data to report » ou « No module named 'cocoa' » ?</summary>

Vérifie avec `pwd` que tu es bien dans `starter/`. Vérifie aussi l'option : `--cov=cocoa`, avec le signe `=` et sans `.py`.

</details>
