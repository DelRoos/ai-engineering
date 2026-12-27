"""Tests des relevés du forage : fichiers et affichage."""

import pytest
from readings import read_readings, show_alert, write_report


def test_read_readings(tmp_path):
    """Tous les relevés du fichier sont lus, avec leurs accents."""
    path = tmp_path / "readings.csv"
    path.write_text("reader,meter\nAïchatou,1310\nHarouna,1342\n", encoding="utf-8")
    assert read_readings(path) == [
        {"reader": "Aïchatou", "meter": 1310},
        {"reader": "Harouna", "meter": 1342},
    ]


def test_unreadable_meter(tmp_path):
    """Un compteur illisible lève une ValueError."""
    path = tmp_path / "readings.csv"
    path.write_text("reader,meter\nHarouna,effacé\n", encoding="utf-8")
    with pytest.raises(ValueError, match="effacé"):
        read_readings(path)


def test_write_report(tmp_path):
    """Le bilan écrit contient le nombre de relevés et l'eau pompée."""
    path = tmp_path / "report.txt"
    readings = [
        {"reader": "Aïchatou", "meter": 1310},
        {"reader": "Harouna", "meter": 1342},
    ]
    write_report(path, readings)
    # La fonction ne renvoie rien : on relit le fichier.
    text = path.read_text(encoding="utf-8")
    assert text == "Relevés : 2\nEau pompée : 32 m3\n"


def test_normal_volume(capsys):
    """Un volume normal s'affiche sur la sortie normale, et là seulement."""
    show_alert(18)
    captured = capsys.readouterr()
    assert captured.out == "Normal : 18 m3 pompés\n"
    assert captured.err == ""


def test_alert(capsys):
    """Une alerte part sur la sortie d'erreur, et là seulement."""
    show_alert(65)
    captured = capsys.readouterr()
    assert "ALERTE : 65 m3" in captured.err
    assert captured.out == ""
