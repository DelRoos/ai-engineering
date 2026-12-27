"""Prend la place du shop.py de l'apprenante : la version juste, ou un seul des trois bugs.

« version » dit laquelle répond. Le plugin rejoue.py la change avant chaque test.
"""

VERSIONS = ["juste", "bug_1", "bug_2", "bug_3"]
version = "juste"

SMALL_BONUS_FROM = 10_000
SMALL_BONUS_PERCENT = 10
BIG_BONUS_FROM = 30_000
BIG_BONUS_PERCENT = 20

PACKS = {}


def reset(new_version):
    """Repart d'un programme neuf : aucun test ne profite des appels d'un autre."""
    global version
    version = new_version
    PACKS["Famille"] = ["appels", "SMS"]
    PACKS["Étudiant"] = ["SMS", "internet"]


def compute_credit(amount):
    """Bug 1 : le montant exact de la plainte ne donne pas de bonus."""
    if version == "bug_1" and amount == SMALL_BONUS_FROM:
        return amount
    if amount >= BIG_BONUS_FROM:
        return amount + amount * BIG_BONUS_PERCENT // 100
    if amount >= SMALL_BONUS_FROM:
        return amount + amount * SMALL_BONUS_PERCENT // 100
    return amount


def build_ticket(pack, options):
    """Bug 2 : les options s'ajoutent à la liste commune du forfait."""
    services = PACKS[pack] if version == "bug_2" else PACKS[pack].copy()
    for option in options:
        services.append(option)
    return services


def read_sales(lines):
    """Bug 3 : les montants restent du texte."""
    sales = []
    for line in lines:
        client, amount = line.split(";")
        sales.append((client, amount if version == "bug_3" else int(amount)))
    return sales


def find_winner(lines):
    """Renvoie le client qui a payé la plus grosse recharge."""
    return max(read_sales(lines), key=lambda sale: sale[1])[0]


def rank_clients(lines):
    """Renvoie les clients, de la plus grosse recharge à la plus petite."""
    ranking = sorted(read_sales(lines), key=lambda sale: sale[1], reverse=True)
    return [client for client, amount in ranking]


reset("juste")
