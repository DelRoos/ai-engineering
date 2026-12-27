"""Compte le travail fait par build_report. Tu n'as pas à lire ce fichier.

On remplace les lignes des deux fichiers par des copies qui comptent :
chaque valeur lue, et chaque comparaison entre deux textes.
"""

import coop_report

SIZE = 1_000
read_all_rows = coop_report.read_rows
work = {"reads": 0, "comparisons": 0}


class CountingText(str):
    """Un texte qui compte ses comparaisons avec ==."""

    def __eq__(self, other):
        work["comparisons"] += 1
        return str.__eq__(self, other)

    __hash__ = str.__hash__


class CountingRow(dict):
    """Une ligne qui compte les valeurs lues."""

    def __getitem__(self, key):
        work["reads"] += 1
        return super().__getitem__(key)

    def get(self, key, default=None):
        work["reads"] += 1
        return super().get(key, default)


def read_counting_rows(path):
    """Lit les premières lignes du fichier et les transforme en lignes qui comptent."""
    rows = []
    for row in read_all_rows(path)[:SIZE]:
        texts = {key: CountingText(value) for key, value in row.items()}
        rows.append(CountingRow(texts))
    return rows


if __name__ == "__main__":
    coop_report.read_rows = read_counting_rows
    coop_report.build_report("weighings.csv", "members.csv")
    print(f"Avec {SIZE} pesées et {SIZE} fiches :")
    print("Valeurs lues :", work["reads"])
    print("Comparaisons :", work["comparisons"])
    print("Total :", work["reads"] + work["comparisons"])
