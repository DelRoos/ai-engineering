"""Lecture des deux fichiers du marché. Ce fichier est juste : ne le modifie pas."""

import csv


def read_vendors(path):
    """Renvoie la liste des codes des vendeurs inscrits, dans l'ordre du fichier."""
    with open(path, encoding="utf-8", newline="") as file:
        return [row["vendor"] for row in csv.DictReader(file)]


def read_sales(path):
    """Renvoie la liste des ventes : un dictionnaire par vente, le montant en nombre."""
    sales = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            row["amount"] = int(row["amount"])
            sales.append(row)
    return sales
