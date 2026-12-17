# Indices — Portefeuille mobile, variables de classe et convention _

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Initialise `self._history = []` dans `__init__`, jamais directement dans le bloc `class`. Sinon, tous les portefeuilles partageraient le même historique.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `withdraw(self, amount)`, lis `self.fee_rate` (et non `MobileWallet.fee_rate`). Ainsi, si un compte possède son propre attribut `wallet.fee_rate = 0.01`, Python utilisera ce taux local ; sinon il remontera à la variable de classe.

</details>

<details>
<summary>Indice 3 — Erreur fréquente avec history()</summary>

Si `history()` renvoie directement `self._history` sans `list(self._history)`, un appelant qui écrit `wallet.history().append(1000)` modifierait l'historique interne du portefeuille. Renvoyer une copie protège `self._history`.

</details>
