# Indices — Compter et valider des appels avec des décorateurs

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Un décorateur est une fonction qui reçoit `func`, définit une fonction interne `wrapper(*args, **kwargs)` décorée avec `@functools.wraps(func)`, et renvoie `wrapper`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `count_calls`, attache `wrapper.calls = 0` sur la fonction interne `wrapper` avant le `return wrapper`, puis fais `wrapper.calls += 1` à l'intérieur.
2. Dans `ensure_positive_amount`, si `not args` ou si `args[0] <= 0`, lève `ValueError`.
3. Dans `apply_transfer_fee`, calcule `round(amount * (1 + rate), 2)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
from functools import wraps

def mon_decorateur(fn):
    @wraps(fn)
    def interne(*args, **kwargs):
        interne.calls += 1
        return fn(*args, **kwargs)

    interne.calls = 0
    return interne
```

</details>

<details>
<summary>Le nom de la fonction décorée devient « wrapper » ?</summary>

N'oublie pas `@functools.wraps(func)` juste au-dessus de `def wrapper(...)`. Sans lui, Python remplace `__name__` et `__doc__` par ceux de `wrapper`.

</details>
