"""Lance le code de l'apprenante dans un Python à part et note ses messages de log.

Usage : python observer.py <function|program> <dossier de travail> <fichier de sortie>
Un Python à part : le réglage de logging ne passe jamais d'un contrôle à l'autre.
"""

import json
import logging
import runpy
import sys
from pathlib import Path

mode, work_dir, report = sys.argv[1:]
# Le dossier de l'apprenante d'abord, comme si elle lançait son programme.
sys.path[0] = work_dir
sys.argv = ["night_run.py"]

records = []
notes = {"config_calls": 0, "module_configures": False, "crash": None, "total": None}
make_record = logging.getLogRecordFactory()
real_config = logging.basicConfig


def spy_record(*args, **kwargs):
    """Garde chaque message accepté par le seuil."""
    record = make_record(*args, **kwargs)
    records.append(record)
    return record


def spy_config(*args, **kwargs):
    """Compte les réglages, demandés par le programme ou par logging.info(…)."""
    notes["config_calls"] += 1
    return real_config(*args, **kwargs)


def has_handlers():
    """Dit si une sortie est déjà réglée, sur n'importe quel logger."""
    loggers = [logging.getLogger(), *logging.Logger.manager.loggerDict.values()]
    return any(getattr(logger, "handlers", None) for logger in loggers)


def describe(record):
    """Résume un message, sans garder l'objet de logging."""
    try:
        message, broken = record.getMessage(), False
    except (TypeError, ValueError, KeyError):
        message, broken = str(record.msg), True
    error = record.exc_info[1] if record.exc_info else None
    return {
        "level": record.levelname,
        "name": record.name,
        "message": message,
        "broken": broken,
        "traceback": error is not None or "Traceback (most recent" in message,
        "error": "" if error is None else str(error),
    }


logging.setLogRecordFactory(spy_record)
logging.basicConfig = spy_config
try:
    if mode == "function":
        import pumping

        readings = pumping.read_readings("readings.csv")
        # Seuil au plus bas : tous les niveaux sont observés.
        logging.getLogger().setLevel(logging.DEBUG)
        notes["total"] = pumping.plan_pumping(readings)
    else:
        runpy.run_path("night_run.py", run_name="__main__")
except SystemExit:
    pass
except BaseException as error:  # noqa: BLE001 - toute erreur est rapportée
    notes["crash"] = f"{type(error).__name__}: {error}"
    notes["crash_type"] = type(error).__name__
if mode == "function":
    notes["module_configures"] = notes["config_calls"] > 0 or has_handlers()
notes["records"] = [describe(record) for record in records]
Path(report).write_text(json.dumps(notes), encoding="utf-8")
