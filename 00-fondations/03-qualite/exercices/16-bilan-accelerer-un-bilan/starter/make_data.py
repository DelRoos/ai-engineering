"""Crée vendors.csv et sales.csv : une journée de marché inventée."""

import random

PRODUCTS = ["farine", "haricots", "huile", "poisson", "sombe", "tomates"]
VENDORS = 80
SALES = 800

random.seed(16)

with open("vendors.csv", "w", encoding="utf-8", newline="") as file:
    file.write("vendor\n")
    file.writelines(f"V-{number:03}\n" for number in range(1, VENDORS + 1))

with open("sales.csv", "w", encoding="utf-8", newline="") as file:
    file.write("vendor,product,amount\n")
    for _ in range(SALES):
        if random.randrange(40) == 0:
            # Un vendeur de passage : il n'est pas inscrit au marché.
            vendor = f"P-{random.randrange(1, 9):03}"
        else:
            vendor = f"V-{random.randrange(1, VENDORS + 1):03}"
        product = random.choice(PRODUCTS)
        amount = random.randrange(5, 200) * 100
        file.write(f"{vendor},{product},{amount}\n")
