"""Tests de duration.py, écrits par Issouf."""

import pytest
from duration import format_duration, parse_duration


def test_parse_song():
    assert parse_duration("3:45") == 225


def test_format_jingle():
    assert format_duration(7) == "0:07"


@pytest.mark.slow
def test_every_duration_of_a_day():
    # Une journée dure 86 400 secondes. On écrit chaque durée, puis on la relit.
    for seconds in range(86_400):
        assert parse_duration(format_duration(seconds)) == seconds


@pytest.mark.xfail(
    reason="bug connu : les durées avec des heures sont refusées",
    strict=True,
    raises=ValueError,
)
def test_parse_long_show():
    # 1 heure, 5 minutes et 30 secondes
    assert parse_duration("1:05:30") == 3_930
