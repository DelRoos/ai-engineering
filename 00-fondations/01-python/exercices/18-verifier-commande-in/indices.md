# Indices — Vérifier une zone et un code promo avec in

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

L'opérateur `in` fonctionne aussi bien pour chercher un élément exact dans un tuple (`cleaned in DELIVERY_ZONES`) que pour chercher un morceau de texte dans une chaîne (`"VIP" in cleaned`).

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `is_delivery_zone`, écris `cleaned = district.strip().lower()` puis `return cleaned in DELIVERY_ZONES`.
2. Dans `check_promo_code`, commence par `cleaned = code.strip().upper()`.
3. Teste d'abord `"VIP" in cleaned and len(cleaned) >= 6`, puis `"DAKAR" in cleaned or "TABASKI" in cleaned`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
text = code.strip().upper()
if "VIP" in text and len(text) >= ...:
    return "remise 20%"
if ... in text or ... in text:
    return "remise 10%"
return "aucune remise"
```

</details>

<details>
<summary><code>is_delivery_zone("san")</code> renvoie <code>True</code> chez toi ?</summary>

Si tu as testé `cleaned in "sandaga plateau ..."` (une chaîne au lieu du tuple `DELIVERY_ZONES`), `"san"` est trouvé comme sous-chaîne de `"sandaga"`. Utilise bien le tuple `DELIVERY_ZONES` déjà défini en haut du fichier.

</details>
