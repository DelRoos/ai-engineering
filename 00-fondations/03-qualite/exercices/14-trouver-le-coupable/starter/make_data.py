"""Crée weighings.csv et members.csv : une coopérative inventée."""

import random

SECTIONS = ["Est", "Gare", "Nord", "Ouest", "Plateau", "Sud"]
MEMBERS = 2_000
WEIGHINGS = 6_000


def write_members(path):
    """Écrit une fiche par membre, puis 40 fiches de membres qui ont déménagé."""
    codes = list(range(1, MEMBERS + 1))
    codes += random.sample(codes, 40)
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write("code,section\n")
        for code in codes:
            section = random.choice(SECTIONS)
            file.write(f"M-{code:04},{section}\n")


def write_weighings(path):
    """Écrit les pesées du mois. Quelques codes de membre n'existent pas."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write("ticket,member,bag_type,bags,gross,moisture,waste\n")
        for number in range(1, WEIGHINGS + 1):
            member = random.randint(1, MEMBERS + 20)
            bag_type = random.choice(["jute", "jute", "plastique", "vrac"])
            bags = 0 if bag_type == "vrac" else random.randint(1, 12)
            gross = random.randint(50, 70) * max(1, bags)
            moisture = random.randint(6, 13)
            waste = random.randint(0, 7)
            file.write(
                f"P-{number:05},M-{member:04},{bag_type},{bags},"
                f"{gross},{moisture},{waste}\n"
            )


if __name__ == "__main__":
    random.seed(14)
    write_members("members.csv")
    write_weighings("weighings.csv")
