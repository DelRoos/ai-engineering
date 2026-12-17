---
id: "0.1-ex79"
titre: "SMS Mobile Money et facturation exacte"
module: "0.1"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# SMS Mobile Money et facturation exacte

**Objectif évalué** : O6 (combiner les expressions régulières `re` et les calculs exacts `decimal`).

## Contexte

Au marché de Sandaga, à Dakar, Fatou et son neveu Ibrahima reçoivent des SMS de paiement Mobile Money. Ils veulent valider les codes de commande, extraire les références et les montants depuis les messages, puis calculer des totaux TTC exacts sans erreur de flottant binaire.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions :

1. `is_valid_order_ref(ref: str) -> bool` :
   - Renvoie `True` uniquement si toute la chaîne `ref` respecte le motif `r"CMD-\d{4}"` (avec `re.fullmatch`).
2. `extract_payment_info(sms: str) -> dict[str, str] | None` :
   - Cherche dans `sms` une référence `r"REF-(\w+)"` et un montant `r"(\d+(?:\.\d+)?)\s*FCFA"`.
   - Si l'un des deux manque, renvoie `None`.
   - Sinon renvoie `{"reference": ..., "amount": ...}` avec les deux valeurs capturées.
3. `normalize_sms_spaces(text: str) -> str` :
   - Remplace toute suite d'espacements (`\s+`) par un seul espace `" "` avec `re.sub`, puis supprime les espaces en début et fin avec `.strip()`.
4. `compute_net_total(unit_price: str, quantity: int, discount_rate: str, tax_rate: str) -> Decimal` :
   - Lève `ValueError` si `quantity < 0`.
   - Convertit `unit_price`, `discount_rate` et `tax_rate` en `Decimal` (attrape `InvalidOperation` et lève `ValueError`).
   - Lève `ValueError` si `discount < 0`, `discount >= 1` ou `tax < 0`.
   - Calcule `unit_price * quantity * (1 - discount) * (1 + tax)`.
   - Arrondit le résultat à 2 décimales avec `.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)`.

## Exemples

```python
>>> is_valid_order_ref("CMD-0428")
True
>>> extract_payment_info("Reçu REF-AB129 pour 2500 FCFA")
{'reference': 'AB129', 'amount': '2500'}
>>> compute_net_total("12.25", 1, "0", "0.10")
Decimal('13.48')
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/79-facturation-decimal-regex
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
