"""Caisse d'une boutique de crédit téléphonique à Tamatave (tarifs fictifs)."""

SMALL_BONUS_FROM = 10_000
SMALL_BONUS_PERCENT = 10
BIG_BONUS_FROM = 30_000
BIG_BONUS_PERCENT = 20

PACKS = {
    "Famille": ["appels", "SMS"],
    "Étudiant": ["SMS", "internet"],
}


def compute_credit(amount):
    """Renvoie le crédit reçu, en ariary, pour une recharge de amount ariary."""
    if amount > BIG_BONUS_FROM:
        return amount + amount * BIG_BONUS_PERCENT // 100
    if amount > SMALL_BONUS_FROM:
        return amount + amount * SMALL_BONUS_PERCENT // 100
    return amount


def build_ticket(pack, options):
    """Renvoie la liste des services écrits sur le ticket d'un client."""
    services = PACKS[pack]
    for option in options:
        services.append(option)
    return services


def read_sales(lines):
    """Renvoie les recharges du jour, en couples (client, montant)."""
    sales = []
    for line in lines:
        client, amount = line.split(";")
        sales.append((client, amount))
    return sales


def find_winner(lines):
    """Renvoie le client qui a payé la plus grosse recharge du jour."""
    sales = read_sales(lines)
    best = max(sales, key=lambda sale: sale[1])
    return best[0]


def rank_clients(lines):
    """Renvoie les clients, de la plus grosse recharge à la plus petite."""
    sales = read_sales(lines)
    ranking = sorted(sales, key=lambda sale: sale[1], reverse=True)
    return [client for client, amount in ranking]
