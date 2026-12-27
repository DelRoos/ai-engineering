"""Refait tous les relevés de la leçon, et peut les écrire dans lecon.mdx.

python releves.py <python3.14> <python3.12> [--ecrire]

Sans --ecrire : un essai, qui ne modifie aucun fichier.
Avec --ecrire : garde les relevés dans audits/ et met lecon.mdx à jour, seulement
si le PC est au calme du début à la fin et si les mesures sont cohérentes.

Les fichiers viennent du texte de lecon.mdx. Le travail se fait dans un dossier
temporaire. Durée : une minute sur un PC au calme,
plus les pauses qui laissent refroidir le processeur.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LESSON = HERE.parents[1] / "lecon.mdx"
ENV = {**os.environ, "COLUMNS": "80", "NO_COLOR": "1", "PYTHONDONTWRITEBYTECODE": "1"}
RUNS = 3
HEAD = "ncalls  tottime"
MAX_LOAD = 4.0  # charge sur 1 minute ; le script en ajoute environ 1
MIN_SPEED = 80  # vitesse du processeur, en %


def machine_state(moment):
    """Charge et vitesse du processeur ; renvoie le texte et les problèmes."""
    load = os.getloadavg()[0]
    speed = None
    if shutil.which("pmset"):
        out = subprocess.run(["pmset", "-g", "therm"], capture_output=True, text=True).stdout
        found = re.search(r"CPU_Speed_Limit\s*=\s*(\d+)", out)
        speed = int(found[1]) if found else None
    shown = "non indiquée" if speed is None else f"{speed} %"
    line = f"{moment} ({time.strftime('%Y-%m-%d %H:%M:%S')}) : charge {load:.2f}, vitesse du processeur {shown}"
    problems = []
    if load > MAX_LOAD:
        problems.append(f"{moment} : PC chargé ({load:.2f}, maximum {MAX_LOAD})")
    if speed is not None and speed < MIN_SPEED:
        problems.append(f"{moment} : processeur ralenti ({speed} %, minimum {MIN_SPEED} %)")
    print(line, flush=True)
    return line, problems


def cool_down():
    """Entre deux séries, laisse le processeur retrouver sa vitesse (2 minutes au plus)."""
    if not shutil.which("pmset"):
        return
    for _ in range(24):
        out = subprocess.run(["pmset", "-g", "therm"], capture_output=True, text=True).stdout
        found = re.search(r"CPU_Speed_Limit\s*=\s*(\d+)", out)
        if found is None or int(found[1]) >= 97:
            return
        time.sleep(5)


def refuse(problems):
    print("REFUSÉ, rien n'est écrit :")
    for problem in problems:
        print(" -", problem)
    sys.exit(1)


def files_of(text):
    """Fichiers donnés par la leçon, et les deux fonctions corrigées."""
    files = dict(re.findall(r'```python title="([^"]+)"\n(.*?)```', text, re.S))
    fixes = {}
    for block in re.findall(r"```python\n(.*?)```", text, re.S):
        name = re.match(r"def (\w+)", block)
        if name:
            fixes[name[1]] = block
    return files, fixes


def replace_function(path, name, code):
    source = path.read_text(encoding="utf-8")
    new, n = re.subn(rf"def {name}\(.*?\n(?=\n\n)", lambda _: code, source, flags=re.S)
    assert n == 1, name
    path.write_text(new, encoding="utf-8")


def total_of(profile):
    return float(re.search(r"in ([\d.]+) seconds", profile)[1])


def survey(python, out_dir, files, fixes):
    """Joue la leçon dans l'ordre avec un Python ; renvoie les sorties utiles."""
    out_dir.mkdir(parents=True, exist_ok=True)
    result = {}
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp).resolve()

        def run(*args):
            done = subprocess.run([python, *args], cwd=tmp, env=ENV, text=True, encoding="utf-8",
                                  stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            text = done.stdout.replace(str(tmp), "/home/awa/frais-profiler-code")
            return re.sub(r'"/[^"]*/python3\.', '"…/lib/python3.', text)

        def save(name, texts):
            result[name] = texts
            (out_dir / f"{name}.txt").write_text("\n".join(texts), encoding="utf-8")
            cool_down()

        def head(text, n):
            return "\n".join(text.splitlines()[:n]) + "\n"

        def profile_after():
            return run("-m", "cProfile", "-o", "day.prof", "day_stats.py") + run("show_profile.py")

        for name, code in files.items():
            (tmp / name).write_text(code, encoding="utf-8")
        for name in ("receipts.py", "cmp.py"):
            (tmp / name).write_text((HERE / name).read_text(encoding="utf-8"), encoding="utf-8")
        run("make_data.py")
        test = ("-m", "pytest", "-q", "-p", "no:cacheprovider")
        cum = ("-m", "cProfile", "-s", "cumtime")
        tot = ("-m", "cProfile", "-s", "tottime")
        save("01-cumtime", [head(run(*cum, "day_stats.py"), 25) for _ in range(RUNS)])
        save("02-pstats", [profile_after() for _ in range(RUNS)])
        save("03-sans-et-avec-profileur", [run("cmp.py") for _ in range(2 * RUNS)])
        save("04-test-avant", [run(*test)])
        save("05-etapes-avant", [run("time_steps.py") for _ in range(RUNS + 2)])
        replace_function(tmp / "day_stats.py", "count_clients", fixes["count_clients"])
        save("06-test-apres", [run(*test)])
        save("07-bilan-apres", [run("day_stats.py")])
        save("08-etapes-apres", [run("time_steps.py") for _ in range(RUNS + 2)])
        save("09-pstats-apres", [profile_after() for _ in range(RUNS)])
        save("10-option-mal-placee", [head(run("-m", "cProfile", "day_stats.py", "-s", "tottime"), 12)])
        save("11-exercice-1", [head(run(*tot, "receipts.py"), 15) for _ in range(RUNS)])
        save("12-exercice-2", [head(run(*tot, "shares.py"), 15) for _ in range(RUNS)])
        replace_function(tmp / "shares.py", "compute_shares", fixes["compute_shares"])
        fixed = run(*tot, "shares.py")
        save("13-exercice-2-corrige", [head(fixed, 15), "".join(
            line + "\n" for line in fixed.splitlines() if "day_total" in line)])
        (tmp / "profile.py").write_text('CLIENT = "Brice"\n', encoding="utf-8")
        save("14-profile-py", [run(*tot, "day_stats.py")])
    return result


def extract(text, keys, lead=False):
    """Garde les lignes qui contiennent une clé ; « … » marque chaque coupe.

    lead : marque aussi les lignes retirées avant la première gardée.
    """
    kept, cut = [], False
    for line in text.splitlines():
        if any(key in line for key in keys):
            if cut and (kept or lead):
                kept.append("…")
            kept.append(line)
            cut = False
        elif line.strip():
            cut = True
        elif kept and kept[-1] and not cut:
            kept.append("")
    return "\n".join(kept).strip("\n")


def steps(texts):
    """Le passage dont le total est le plus petit."""
    runs = [[float(x) for x in re.findall(r": ([\d.]+) s", t)] for t in texts]
    return min(runs, key=lambda r: r[-1]), [r[-1] for r in runs]


def fr(x):
    return f"{x:.3f}".replace(".", ",")


def pair(texts, name):
    """Le passage le plus court où « avec le profileur » >= « sans », ou None."""
    values = [tuple(map(float, re.search(name + r" ([\d.]+) ([\d.]+)", t).groups())) for t in texts]
    return min((v for v in values if v[1] >= v[0]), default=None)


def own_order(profile):
    """Nos fonctions, dans l'ordre du tableau."""
    return re.findall(r"day_stats\.py:\d+\((\w+)\)", profile)


def incoherences(r14, r12):
    """Ce que le texte de la leçon affirme et que les relevés doivent montrer."""
    problems = []
    for version, r in (("3.14", r14), ("3.12", r12)):
        for name in ("total_fees", "count_clients"):
            # La leçon ne montre ces durées que pour 3.14.
            if version == "3.14" and pair(r["03-sans-et-avec-profileur"], name) is None:
                problems.append(f"{version} : {name} jamais plus lente avec le profileur (bruit)")
        for key in ("04-test-avant", "06-test-apres"):
            if "1 passed" not in r[key][0]:
                problems.append(f"{version} : {key} n'est pas vert")
        for key, first in (("02-pstats", "count_clients"), ("09-pstats-apres", "read_transfers")):
            if own_order(min(r[key], key=total_of))[0] != first:
                problems.append(f"{version} : {first} n'est pas en tête dans {key}")
        after = steps(r["08-etapes-apres"])[0]
        if after[3] > 0.1 * after[-1]:
            problems.append(f"{version} : Clients pèse plus de 10 % du total après la correction")
    fees = pair(r14["03-sans-et-avec-profileur"], "total_fees")
    clients = pair(r14["03-sans-et-avec-profileur"], "count_clients")
    if fees and not 2.5 <= fees[1] / fees[0] <= 3.5:
        problems.append(f"3.14 : total_fees x{fees[1] / fees[0]:.1f}, la leçon dit « environ trois fois »")
    if clients and clients[1] / clients[0] > 1.5:
        problems.append(f"3.14 : count_clients x{clients[1] / clients[0]:.1f}, la leçon dit « bien moins »")
    return problems


def update(text, r14, r12):
    """Remplace dans la leçon chaque extrait et chaque durée."""
    def block(marker, new):
        nonlocal text
        hits = [m for m in re.finditer(r"```text\n(.*?)```", text, re.S) if marker in m[1]]
        assert len(hits) == 1, (marker, len(hits))
        text = text[:hits[0].start(1)] + new + "\n" + text[hits[0].end(1):]

    def sub(pattern, new):
        nonlocal text
        text, n = re.subn(pattern, lambda _: new, text)
        assert n == 1, (pattern, n)

    best = {k: min(r14[k], key=total_of) for k in ("01-cumtime", "02-pstats", "11-exercice-1", "12-exercice-2")}
    block("Ordered by: cumulative time", extract(best["01-cumtime"], [
        "Clients diff", "function calls", "Ordered", HEAD, "(<module>)", "(main)", "count_clients",
        "read_transfers", "csv.py:173(__next__)", "count_bad_ids", "total_fees", "compute_fee"], lead=True))
    stats = best["02-pstats"]
    block("List reduced", stats[stats.index("   Ordered by"):].rstrip())
    sub(r"Six lignes au lieu de \d+", f"Six lignes au lieu de {re.search(r'from (\d+) to 6', stats)[1]}")
    block("(mask_phone)", extract(best["11-exercice-1"], [
        HEAD, "mask_phone", "builtins.len", "format_receipt", "build_receipts"]))
    block("(day_total)", extract(best["12-exercice-2"], [HEAD, "day_total", "compute_shares"]))
    before, _ = steps(r14["05-etapes-avant"])
    after, _ = steps(r14["08-etapes-apres"])
    for label, a, b in zip(["Lecture", "Identifiants", "Frais", "Clients", r"\*\*Total\*\*"], before, after):
        sub(rf"\| {label} \| .*\|", f"| {label.replace(chr(92), '')} | {fr(a)} s | {fr(b)} s |")
    a12, b12 = steps(r12["05-etapes-avant"])[0][-1], steps(r12["08-etapes-apres"])[0][-1]
    sub(r"le total passe de \S+ s à \S+ s", f"le total passe de {fr(a12)} s à {fr(b12)} s")
    for name, start in (("total_fees", r"\| `total_fees` \| 10 000 fois `compute_fee` \|"),
                        ("count_clients", r"\| `count_clients`, avec la liste \| moins de 4 000 \|")):
        a, b = pair(r14["03-sans-et-avec-profileur"], name)
        sub(start + ".*", start.replace("\\", "") + f" {fr(a)} s | {fr(b)} s |")
    return text


def main():
    write = "--ecrire" in sys.argv
    text = LESSON.read_text(encoding="utf-8")
    files, fixes = files_of(text)
    line, problems = machine_state("début")
    lines = [line]
    if write and problems:
        refuse(problems)
    begin = time.perf_counter()
    with tempfile.TemporaryDirectory() as tmp:
        r14 = survey(sys.argv[1], Path(tmp) / "releves", files, fixes)
        line, more = machine_state("milieu")
        lines.append(line)
        problems += more
        r12 = survey(sys.argv[2], Path(tmp) / "releves-3.12", files, fixes)
        line, more = machine_state("fin")
        lines.append(line)
        problems += more
        for name, r in (("3.14", r14), ("3.12", r12)):
            for key in ("05-etapes-avant", "08-etapes-apres"):
                print(name, key, "totaux :", steps(r[key])[1])
            for function in ("total_fees", "count_clients"):
                print(name, function, "sans et avec le profileur :", pair(r["03-sans-et-avec-profileur"], function))
        print(f"Durée des relevés : {time.perf_counter() - begin:.0f} s")
        problems += incoherences(r14, r12)
        if problems and write:
            refuse(problems)
        if problems:
            print("Essai seulement. Avec --ecrire, ce relevé serait refusé :")
            print("\n".join(" - " + problem for problem in problems))
            return
        new = update(text, r14, r12)
        if not write:
            print("Relevé utilisable ; ajoute --ecrire pour mettre à jour lecon.mdx et audits/")
            return
        for folder in ("releves", "releves-3.12"):
            (Path(tmp) / folder / "00-machine.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
            shutil.copytree(Path(tmp) / folder, HERE.parent / folder, dirs_exist_ok=True)
        LESSON.write_text(new, encoding="utf-8")
        print("lecon.mdx et audits/ mis à jour")


if __name__ == "__main__":
    main()
