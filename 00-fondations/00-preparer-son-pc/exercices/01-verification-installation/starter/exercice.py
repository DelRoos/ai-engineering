"""Lecture automatique de tes observations. Modifie seulement observations.txt."""

from pathlib import Path

observations = {}
for line in Path(__file__).with_name("observations.txt").read_text(encoding="utf-8-sig").splitlines():
    key, _, value = line.partition("=")
    observations[key.strip()] = value.strip()
