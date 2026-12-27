# Indices — Garder une trace

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

**Partie 1.** Cherche d'abord la ligne qui annonce le début de la deuxième nuit. Lis seulement ce qui suit. Le mot après l'heure te dit où regarder.

**Partie 2.** Avance en trois temps, et relance le programme à chaque fois :

1. règle la sortie dans `night_run.py`, et écris le début et la fin ;
2. dans `pumping.py`, remplace les `print` ;
3. occupe-toi des deux pannes : le relevé illisible, puis le fichier absent.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

- **Le réglage** va juste avant l'appel à `main()`, sous `if __name__ == "__main__":`. Il a quatre arguments, comme dans l'exemple 2 de la leçon.
- **Le détail d'un relevé** s'écrit au début de la boucle, avant la conversion en nombre. Sinon, un relevé illisible n'en laisse pas.
- **Le relevé illisible** : deux lignes peuvent lever la `ValueError`. Mets les deux dans le `try`. Dans le `except`, écris le message, puis passe au relevé suivant.
- **Le fichier absent** : l'erreur arrive quand `main` appelle `read_readings`. C'est donc là qu'il faut l'attraper. Après le message, quitte la fonction.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Voici la forme de la boucle. Remplace chaque `…` :

```python
for … in …:
    logger.…("%s : …", …)
    try:
        level = …
        total += …
    except …:
        logger.…("%s : …", …)
        …
    if level < …:
        logger.…("%s : …", …)
```

Et celle de la lecture, dans `main` :

```python
try:
    readings = …
except …:
    logger.…("…")
    …
```

Une seule méthode du logger ajoute le traceback toute seule : relis la phrase qui suit l'exemple 2 de la leçon.

</details>

<details>
<summary>`night.log` n'est pas créé, ou il reste vide ?</summary>

Vérifie trois choses. Le réglage est-il placé **avant** `main()` ? As-tu écrit `logger.info`, et pas `logging.info` ? Le seuil est-il bien donné ? Sans lui, les messages `INFO` sont ignorés.

</details>

<details>
<summary>Tu lis « Aucun message DEBUG ne nomme le réservoir… » ?</summary>

Chaque message doit contenir `reading["tank"]`. Regarde aussi sa place : il doit être écrit même si le niveau n'est pas un nombre.

</details>

<details>
<summary>Tu lis « ne peut pas être assemblé » ?</summary>

Compte les `%s` du message, puis les valeurs qui suivent : il en faut autant. Un signe `%` tout seul compte aussi comme une place vide, mal écrite. Écris `%%`.

</details>
