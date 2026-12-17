# Indices — Expéditions de bissap : dates, heures et fuseaux

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Distinguer .replace(tzinfo=...) et .astimezone(...)</summary>

`.replace(tzinfo=ZoneInfo(tz_name))` colle une étiquette de fuseau sur un `datetime` naïf sans changer l'heure affichée. `.astimezone(ZoneInfo(target_tz))` convertit un `datetime` déjà aware vers un autre fuseau en ajustant l'heure locale.

</details>

<details>
<summary>Indice 2 — Calculer une durée totale en heures</summary>

Sur un `timedelta`, l'attribut `.seconds` ne donne que le reste après les jours complets (toujours inférieur à 86 400). Utilise `.total_seconds() / 3600` pour obtenir la durée totale en heures, même au-delà de 24 heures.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur les objets naïfs</summary>

Pour savoir si un `datetime` obtenu via `datetime.fromisoformat()` porte un fuseau horaire, teste `if dt.utcoffset() is None:` et lève `ValueError` avant d'appeler `.astimezone()` ou de soustraire deux dates.

</details>
