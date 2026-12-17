# Indices — Validation de paiements Mobile Money

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Pour enchaîner une exception, utilise `except (ValueError, TypeError) as err:` puis `raise InvalidAmountError("...") from err`.
2. N'oublie pas qu'un montant égal à `0` ou négatif doit aussi lever `InvalidAmountError`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `parse_fcfa_amount`, convertis d'abord `raw_amount` dans un bloc `try/except (ValueError, TypeError) as err:` pour lever `InvalidAmountError(...) from err`. Ensuite, **en dehors** du `try`, teste `if amount <= 0:` pour lever `InvalidAmountError`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `debit_account`, commence par `if balance < 0: raise InvalidAmountError(...)`, puis `amount = parse_fcfa_amount(raw_amount)`, puis `if amount > balance: raise InsufficientBalanceError(...)`, et enfin `return balance - amount`.

</details>

<details>
<summary>Le test sur __cause__ échoue ?</summary>

Si tu écris `raise InvalidAmountError("...")` sans `from err`, Python laisse `__cause__` à `None`. Ajoute bien `from err` à la fin du `raise`.

</details>
