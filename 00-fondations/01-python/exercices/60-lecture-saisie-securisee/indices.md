# Indices — Lecture et saisies sécurisées au marché

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Tu peux regrouper plusieurs types d'erreurs dans un même `except` avec un tuple : `except (ValueError, TypeError):`.
2. Attention à `.strip()` : si l'entrée vaut `None`, appeler `text.strip()` directement lève `AttributeError` au lieu de `TypeError`. Vérifie d'abord `isinstance(text, str)`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `parse_int_or_default`, prépare `cleaned = text.strip() if isinstance(text, str) else text`, puis retourne `int(cleaned)` dans le bloc `try`.
2. Dans `safe_unit_price`, fais les deux conversions `float(...)` et `round(total / qty, 2)` dans le même `try`, puis attrape `(ValueError, TypeError, ZeroDivisionError)` pour renvoyer `None`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour `sum_valid_amounts`, initialise `total = 0`, puis dans une boucle `for entry in entries:`, place `raw_value = entry[key]` et `total += int(...)` dans un bloc `try`, suivi de `except (KeyError, ValueError, TypeError): continue`.

</details>

<details>
<summary>Une erreur AttributeError sur None ?</summary>

Si tu as écrit `int(text.strip())` sans tester `isinstance(text, str)`, passer `None` lève `AttributeError: 'NoneType' object has no attribute 'strip'`, qui n'est pas attrapée par `except (ValueError, TypeError):`.

</details>
