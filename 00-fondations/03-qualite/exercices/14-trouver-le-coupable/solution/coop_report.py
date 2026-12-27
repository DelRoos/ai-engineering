"""Bilan des pesées de cacao du mois, section par section."""

import csv

MAX_MOISTURE = 12
BAG_TYPES = ["jute", "plastique", "vrac"]
UNKNOWN = "À vérifier"


def read_rows(path):
    """Renvoie les lignes d'un fichier CSV, un dictionnaire par ligne."""
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def keep_accepted(weighings):
    """Retire les pesées trop humides, que la coopérative refuse."""
    accepted = []
    for weighing in weighings:
        if int(weighing["moisture"]) <= MAX_MOISTURE:
            accepted.append(weighing)
    return accepted


def compute_net_weight(weighing):
    """Renvoie le poids net d'une pesée, en kg, selon le règlement."""
    gross = int(weighing["gross"])
    bags = int(weighing["bags"])
    moisture = int(weighing["moisture"])
    waste = int(weighing["waste"])

    # 1. On retire le poids des sacs vides.
    if weighing["bag_type"] == "jute":
        # Un sac de jute vide compte pour 1 kg.
        tare = bags
    elif weighing["bag_type"] == "plastique":
        # Cinq sacs en plastique comptent pour 1 kg, arrondi au kg supérieur.
        tare = (bags + 4) // 5
    else:
        # En vrac, il n'y a pas de sac.
        tare = 0
    weight = gross - tare

    # 2. L'humidité : 1 % de moins par point au-dessus de 8 %.
    penalty = max(0, moisture - 8)

    # 3. Les déchets : 1 % de moins au-dessus de 2 %, 3 % de moins au-dessus de 5 %.
    if waste > 5:
        penalty += 3
    elif waste > 2:
        penalty += 1

    # 4. On arrondit au kg inférieur.
    return weight * (100 - penalty) // 100


def count_by_bag_type(weighings):
    """Compte les pesées pour chaque sorte de sac."""
    counts = {}
    for bag_type in BAG_TYPES:
        counts[bag_type] = 0
        for weighing in weighings:
            if weighing["bag_type"] == bag_type:
                counts[bag_type] += 1
    return counts


def weight_by_section(weighings, members):
    """Additionne les poids nets de chaque section."""
    # Les fiches sont lues une seule fois, avant la boucle des pesées.
    section_by_code = {}
    for member in members:
        # Deux fiches pour un même code : la première compte.
        if member["code"] not in section_by_code:
            section_by_code[member["code"]] = member["section"]

    totals = {}
    for weighing in weighings:
        section = section_by_code.get(weighing["member"], UNKNOWN)
        net_weight = compute_net_weight(weighing)
        totals[section] = totals.get(section, 0) + net_weight
    return totals


def build_report(weighings_path, members_path):
    """Renvoie le bilan : nombre de pesées, sortes de sacs, poids par section."""
    weighings = read_rows(weighings_path)
    members = read_rows(members_path)
    accepted = keep_accepted(weighings)
    return {
        "weighings": len(weighings),
        "bag_types": count_by_bag_type(accepted),
        "sections": weight_by_section(accepted, members),
    }


if __name__ == "__main__":
    report = build_report("weighings.csv", "members.csv")
    print("Pesées du mois :", report["weighings"])
    for name, count in report["bag_types"].items():
        print("Pesées acceptées,", name, ":", count)
    for name, weight in sorted(report["sections"].items()):
        print("Poids net,", name, ":", weight, "kg")
