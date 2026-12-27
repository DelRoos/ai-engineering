# Indices — Remplacer la date du jour

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

De quoi dépend l'amende ? De la date prévue, que tu donnes dans les parenthèses. Et du jour d'aujourd'hui, que tu ne donnes nulle part.

Quelle petite fonction de `fines.py` donne ce jour ? C'est elle, et elle seule, que tu dois remplacer.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour chaque test :

1. Dessine une ligne de temps sur papier. Place la date prévue, puis le jour où le livre revient.
2. Compte les jours entre les deux. Pour la tolérance, il t'en faut exactement 2. Pour le maximum, cherche à partir de combien de jours 200 FC par jour dépassent 5 000 FC, et prends plus.
3. Calcule l'amende à la main.
4. Dans le test, remplace d'abord `get_today`. Ta fonction de remplacement ne reçoit rien et renvoie le jour choisi.
5. Appelle ensuite `compute_fine` avec la date prévue, et compare avec ton calcul.

L'ordre compte : un remplacement écrit après l'appel arrive trop tard.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici la forme d'un test. Remplace chaque `…` :

```python
def test_…(monkeypatch):
    monkeypatch.setattr(…, "…", lambda: …)
    assert fines.compute_fine(…) == …
```

`setattr` reçoit trois choses : le module, le nom à remplacer entre guillemets, puis la fonction de remplacement.

Pour le premier test, le jour d'aujourd'hui est **avant** la date prévue. Pour les trois autres, il est après.

</details>

<details>
<summary>Tu lis « lance encore la vraie fonction get_today » ?</summary>

Ton remplacement manque, ou il arrive après l'appel à `compute_fine`. Vérifie que `monkeypatch.setattr` est la première ligne du test, et qu'elle vise `fines` et `"get_today"`.

</details>

<details>
<summary>Tu lis « 'datetime.date' object is not callable » ?</summary>

Tu as donné une date à `setattr`. Il attend une fonction qui renvoie cette date : que faut-il écrire devant ?

</details>

<details>
<summary>Tu lis « reste vert alors que… » ?</summary>

Regarde tes deux dates : le nombre de jours correspond-il au cas décrit par le nom du test ? Vérifie aussi qu'il y a un `assert`, et que tu n'as pas remplacé `compute_fine`. Si tu la remplaces, tu ne testes plus que ta propre réponse.

</details>
