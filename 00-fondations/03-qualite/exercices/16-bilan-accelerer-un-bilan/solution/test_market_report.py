"""Tests du rapport. Les résultats attendus sont calculés à la main."""

from market_report import build_report


def write_files(folder, vendors, sales):
    """Écrit les deux fichiers dans le dossier, et renvoie leurs chemins."""
    vendors_path = folder / "vendors.csv"
    sales_path = folder / "sales.csv"
    vendors_path.write_text("\n".join(["vendor", *vendors]) + "\n", encoding="utf-8")
    sales_path.write_text(
        "\n".join(["vendor,product,amount", *sales]) + "\n", encoding="utf-8"
    )
    return vendors_path, sales_path


def test_one_vendor(tmp_path):
    paths = write_files(tmp_path, ["V-001"], ["V-001,farine,6000"])
    assert build_report(*paths) == [("V-001", 6000, "farine", False)]


def test_vendors_keep_their_order_and_totals(tmp_path):
    vendors = ["V-001", "V-002", "V-003"]
    sales = ["V-002,huile,9000", "V-001,farine,2000", "V-003,sombe,1000"]
    paths = write_files(tmp_path, vendors, sales)
    # Moyenne du marché : 12 000 / 3 = 4 000 FC.
    assert build_report(*paths) == [
        ("V-001", 2000, "farine", False),
        ("V-002", 9000, "huile", True),
        ("V-003", 1000, "sombe", False),
    ]


def test_best_product_adds_its_sales(tmp_path):
    vendors = ["V-001", "V-002"]
    sales = [
        "V-001,huile,5000",
        "V-001,sombe,3000",
        "V-001,sombe,4000",
        "V-002,huile,2000",
    ]
    paths = write_files(tmp_path, vendors, sales)
    # Moyenne du marché : 14 000 / 2 = 7 000 FC.
    assert build_report(*paths) == [
        ("V-001", 12_000, "sombe", True),
        ("V-002", 2000, "huile", False),
    ]


def test_vendor_without_sale_stays_in_the_report(tmp_path):
    paths = write_files(tmp_path, ["V-001", "V-002"], ["V-002,huile,2000"])
    assert build_report(*paths) == [
        ("V-001", 0, None, False),
        ("V-002", 2000, "huile", True),
    ]
