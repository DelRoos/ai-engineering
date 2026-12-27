# Indices — Bilan : mener l'enquête

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Reproduire les plaintes</summary>

Pour chaque plainte, réponds à trois questions sur ta feuille :

1. **Qui** a utilisé le programme, et dans quel ordre ? Chaque passage d'un client à la caisse est un appel de fonction.
2. Qu'est-ce que le programme a répondu ?
3. Qu'aurait-il dû répondre, d'après la règle ?

Ton test contient tous les appels de la question 1, dans le même ordre. L'`assert` compare le dernier résultat avec la réponse à la question 3.

Fara a refait un ticket juste après avoir relancé le programme. Qu'est-ce qui manquait, dans son essai, pour revoir le bug ?

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour chaque plainte, compare un cas juste et un cas faux, presque pareils. Cherche ce qui change entre les deux.

- **Plainte 1.** Hanta et son frère n'ont pas payé le même montant. Suis les deux montants, ligne par ligne, dans `compute_credit`. À quelle ligne prennent-ils des chemins différents ?
- **Plainte 2.** Le même appel donne un ticket juste, puis un ticket faux. Quelque chose a donc changé entre les deux. Affiche, au début de `build_ticket`, tout ce dont la fonction se sert, même ce qui n'est pas dans ses parenthèses.
- **Plainte 3.** Coupe le trajet en deux, comme en leçon 3.1. Affiche `sales` avec `print(f"{sales=}")`, juste avant le choix du gagnant. Lis chaque caractère de la sortie.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

- **Plainte 1.** Dans la règle, « à partir de » comprend le nombre écrit. Lis à voix haute le signe de comparaison de chaque `if`. Dit-il la même chose ? Vérifie toutes les lignes de ce genre, pas seulement la première.
- **Plainte 2.** `services` et la liste du forfait dans `PACKS` : deux listes, ou deux noms pour la même liste ? L'opérateur `is` te répond. Le chapitre 6 du module 0.1, sur les listes, montre comment obtenir une liste séparée.
- **Plainte 3.** Autour des montants, tu as vu des guillemets. Python compare deux textes caractère par caractère, comme on range les mots dans un dictionnaire de français : lequel des deux commence par le plus grand chiffre ? Remonte ensuite jusqu'à la fonction où ces textes **naissent**, et corrige là. Deux fonctions s'en servent.

</details>

<details>
<summary>Le contrôle dit que ton test « reste vert alors que le bug est là » ?</summary>

Ton test réussit même avec le bug : il ne raconte pas toute l'histoire. Vérifie trois points :

- les nombres sont exactement ceux du client ;
- tous les appels sont **dans** la même fonction de test, y compris ceux des clients précédents ;
- la dernière ligne est un `assert`, avec le résultat juste.

</details>

<details>
<summary>Le contrôle dit « la plainte est réglée, mais un cas du même genre reste faux » ?</summary>

Ta correction marche pour l'exemple du client, pas pour les autres. Copie le cas du message dans un nouveau test et regarde-le échouer. Puis relis ta phrase « le bug arrive parce que… ». Parle-t-elle d'un client précis, ou d'une ligne du code ? Cherche enfin si une autre ligne contient la même faute.

</details>
