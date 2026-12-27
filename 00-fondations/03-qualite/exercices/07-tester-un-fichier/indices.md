# Indices — Tester un fichier et un affichage

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Pour chaque fonction, demande-toi où arrive son résultat : dans une valeur renvoyée, dans un fichier, ou à l'écran ?

Deux fixtures de pytest t'aident. L'une te prête un dossier neuf. L'autre te donne le texte affiché. Tu n'as pas à les importer : leur nom entre les parenthèses du test suffit.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

- **Tester une lecture** : construis un chemin dans `tmp_path`, écris le texte du CSV à cet endroit, appelle la fonction, compare la liste entière.
- **Tester un compteur illisible** : même préparation, avec un mot à la place du nombre. L'appel va dans un bloc qui attend l'erreur.
- **Tester une écriture** : construis un chemin et une petite liste de relevés, appelle la fonction, puis relis le fichier et compare son texte.
- **Tester un affichage** : appelle la fonction, lis la capture **une seule fois**, garde le résultat dans une variable, puis vérifie ses deux textes.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici les morceaux utiles. Remplace chaque `…`.

Préparer un fichier :

```python
path = tmp_path / "…"
path.write_text("reader,meter\n…,…\n", encoding="utf-8")
```

Relire un fichier que la fonction vient d'écrire :

```python
text = path.read_text(encoding=…)
```

Lire ce qui a été affiché :

```python
captured = capsys.…()
```

Le texte de `stdout` est dans `captured.out`, celui de `stderr` dans `captured.err`. Il te faut un `assert` pour chacun. L'un contient le message, l'autre est égal à `""`.

</details>

<details>
<summary>Tu lis « travaille hors de tmp_path » ?</summary>

Regarde le chemin entre guillemets dans le message. S'il ne contient qu'un nom, comme `bilan.txt`, le fichier est dans ton dossier de travail. Commence le chemin par `tmp_path /`, et donne ce même chemin à la fonction.

Regarde ensuite dans `starter/` : supprime le fichier en trop, seulement s'il vient de ton test.

</details>

<details>
<summary>Les deux textes semblent identiques, mais le test échoue ?</summary>

Cherche un `\n`. `print` en ajoute un à la fin du message, et le bilan en a un à la fin de chaque ligne. Ajoute-le à ton texte attendu, ou cherche seulement un morceau du texte avec `in`. Ce morceau doit contenir le nombre.

</details>
