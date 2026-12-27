"""Programme lancé chaque nuit à la station de pompage."""

import logging

from pumping import plan_pumping, read_readings

logger = logging.getLogger(__name__)

READINGS_FILE = "readings.csv"


def main():
    """Lit les relevés du soir et calcule l'eau à pomper."""
    logger.info("début du traitement")
    try:
        readings = read_readings(READINGS_FILE)
    except FileNotFoundError:
        logger.critical("%s est introuvable, arrêt", READINGS_FILE)
        return
    total = plan_pumping(readings)
    logger.info("fin : %s m3 à pomper", total)


if __name__ == "__main__":
    logging.basicConfig(
        filename="night.log",
        encoding="utf-8",
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s : %(message)s",
    )
    main()
