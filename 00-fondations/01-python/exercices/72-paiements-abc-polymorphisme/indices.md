# Indices — Moyens de paiement, classes abstraites et polymorphisme

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Réutiliser total_to_charge dans les sous-classes</summary>

Dans chaque méthode `pay(self, amount)`, appelle `total = self.total_to_charge(amount)` : cette méthode concrète héritée de `PaymentMethod` vérifie déjà `amount <= 0` et additionne `amount` et `self.fee(amount)`.

</details>

<details>
<summary>Indice 2 — Rester polymorphe dans collect_payments</summary>

Dans `collect_payments`, n'écris aucun `if isinstance(method, CashPayment)` ou `elif isinstance(method, PrepaidCardPayment)` : toutes les sous-classes partagent les mêmes méthodes `total_to_charge(amount)` et `pay(amount)`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente avec PrepaidCardPayment</summary>

Dans `PrepaidCardPayment.pay(self, amount)`, vérifie `if total > self.balance:` **avant** de soustraire `total` à `self.balance`, sinon le solde deviendrait négatif même en cas d'erreur.

</details>
