# Indices — Billets de car et manifestes avec dataclasses

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `label(self)`, prépare un préfixe `"[Express] "` quand `self.express` vaut `True`, et `""` sinon, puis assemble la f-string.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `total_revenue(self)`, utilise `sum(ticket.price for ticket in self.tickets)`. Si la liste est vide, `sum(...)` renvoie automatiquement `0`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente avec asdict</summary>

La fonction `asdict(self)` est déjà importée depuis `dataclasses` : elle convertit récursivement `TripManifest` et chaque `BusTicket` contenu dans `self.tickets` en dictionnaires Python.

</details>
