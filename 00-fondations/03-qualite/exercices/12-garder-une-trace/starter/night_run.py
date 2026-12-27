"""Programme lancé chaque nuit à la station de pompage."""

from pumping import plan_pumping, read_readings

READINGS_FILE = "readings.csv"


def main():
    """Lit les relevés du soir et calcule l'eau à pomper."""
    print("début")
    readings = read_readings(READINGS_FILE)
    total = plan_pumping(readings)
    print("fin :", total)


if __name__ == "__main__":
    main()
