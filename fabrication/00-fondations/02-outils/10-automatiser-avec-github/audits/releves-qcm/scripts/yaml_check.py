"""Charge avec PyYAML chaque bloc yaml du QCM donné, et affiche ce qu'il devient."""
import re
import sys

import yaml

for q in yaml.safe_load(open(sys.argv[1], encoding="utf-8"))["questions"]:
    for block in re.findall(r"```yaml[^\n]*\n(.*?)```", q["question"], re.S):
        print(q["id"], yaml.safe_load(block))
