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
    # « À partir de » : le montant écrit sur l'affiche donne déjà droit au bonus.
    if amount >= BIG_BONUS_FROM:
        return amount + amount * BIG_BONUS_PERCENT // 100
    if amount >= SMALL_BONUS_FROM:
        return amount + amount * SMALL_BONUS_PERCENT // 100
    return amount


def build_ticket(pack, options):
    """Renvoie la liste des services écrits sur le ticket d'un client."""
    # Une copie : la liste de PACKS sert à tous les clients, elle ne doit pas changer.
    services = PACKS[pack].copy()
    for option in options:
        services.append(option)
    return services


def read_sales(lines):
    """Renvoie les recharges du jour, en couples (client, montant)."""
    sales = []
    for line in lines:
        client, amount = line.split(";")
        # Le montant arrive en texte : on en fait un nombre dès la lecture.
        sales.append((client, int(amount)))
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
