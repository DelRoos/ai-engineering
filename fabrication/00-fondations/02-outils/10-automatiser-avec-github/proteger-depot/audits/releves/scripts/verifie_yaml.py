"""Charge chaque bloc yaml de la leçon et vérifie sa structure. Usage : verifie_yaml.py <lecon.mdx>"""
import re
import sys

import yaml

text = open(sys.argv[1], encoding="utf-8").read()
for i, block in enumerate(re.findall(r"```yaml[^\n]*\n(.*?)```", text, re.S), 1):
    data = yaml.safe_load(block)
    print(f"--- bloc {i}\n{data}")
    if isinstance(data, dict):
        assert True in data  # « on: » est lu comme True par PyYAML
        step = next(iter(data["jobs"].values()))["steps"][1]
    else:
        step = data[0]
    assert {"name", "env", "run"} <= set(step), step
print("PyYAML", yaml.__version__, ": tous les blocs sont valides")
