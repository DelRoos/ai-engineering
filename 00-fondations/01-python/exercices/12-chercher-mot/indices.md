# Indices — Chercher dans un texte et contrôler des étiquettes

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`startswith()` et `endswith()` renvoient directement un booléen (`True` ou `False`). Tu peux combiner toutes les conditions de `is_valid_reference` avec `and`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Pour `is_valid_reference`, vérifie les 5 conditions reliées par `and`.
2. Pour `analyze_message`, teste d'abord `if len(keyword) == 0:` pour lever `ValueError`.
3. Teste ensuite `if keyword not in message:` pour renvoyer `"absent"`.
4. Enfin, récupère l'indice avec `message.find(keyword)` et le nombre avec `message.count(keyword)`, puis assemble le résultat avec une f-string.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if not keyword:
    raise ValueError("...")
if keyword in message:
    pos = message.find(...)
    nb = message.count(...)
    return f"trouvé {nb} fois (indice {pos})"
return "absent"
```

</details>

<details>
<summary>Tu confonds <code>find()</code> et l'opérateur <code>in</code> ?</summary>

`message.find(keyword)` renvoie `0` quand le mot est au tout début du message. Si tu écris `if not message.find(keyword):`, Python considère `0` comme faux ! Utilise `keyword not in message` (ou teste `== -1`) pour savoir si le mot est absent.

</details>
