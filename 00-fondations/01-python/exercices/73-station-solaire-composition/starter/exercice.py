"""Exercice : station solaire et composition d'objets.

Complète les trois classes ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/73-station-solaire-composition
"""


class SolarPanel:
    """Panneau solaire photovoltaïque produisant de l'énergie en Wh."""

    def __init__(self, label: str, watt_peak: int) -> None:
        """Initialise le nom du panneau et sa puissance crête en watts."""
        raise NotImplementedError(
            "À toi de jouer : refuse watt_peak <= 0 avec ValueError, puis stocke label et watt_peak."
        )

    def produce_wh(self, sun_hours: float, efficiency: float = 0.8) -> float:
        """Calcule l'énergie produite en Wh sur la journée."""
        raise NotImplementedError(
            "À toi de jouer : valide sun_hours >= 0 et 0.0 < efficiency <= 1.0, puis renvoie round(watt_peak * sun_hours * efficiency, 2)."
        )


class Battery:
    """Batterie de stockage d'énergie solaire en Wh."""

    def __init__(self, capacity_wh: float, charge_wh: float = 0.0) -> None:
        """Initialise la capacité maximale et la charge initiale."""
        raise NotImplementedError(
            "À toi de jouer : valide capacity_wh > 0 et 0 <= charge_wh <= capacity_wh."
        )

    def charge(self, energy_wh: float) -> float:
        """Charge la batterie sans dépasser sa capacité et renvoie l'énergie stockée."""
        raise NotImplementedError(
            "À toi de jouer : refuse energy_wh < 0, plafonne à capacity_wh, mets à jour charge_wh et renvoie l'énergie stockée."
        )

    def consume(self, energy_wh: float) -> float:
        """Consomme de l'énergie si la charge suffit, et renvoie la charge restante."""
        raise NotImplementedError(
            "À toi de jouer : refuse energy_wh < 0 ou energy_wh > self.charge_wh, déduis et renvoie self.charge_wh."
        )

    @property
    def level_percent(self) -> float:
        """Pourcentage de charge actuel, arrondi à 1 décimale."""
        raise NotImplementedError(
            "À toi de jouer : renvoie round((self.charge_wh / self.capacity_wh) * 100, 1)."
        )


class SolarStation:
    """Station solaire assemblant des panneaux et une batterie par composition."""

    def __init__(self, name: str, battery: Battery) -> None:
        """Initialise la station avec sa batterie et une liste vide de panneaux."""
        raise NotImplementedError(
            "À toi de jouer : vérifie isinstance(battery, Battery) sinon TypeError, puis initialise name, battery et panels."
        )

    def add_panel(self, panel: SolarPanel) -> None:
        """Ajoute un panneau solaire à la station."""
        raise NotImplementedError(
            "À toi de jouer : vérifie isinstance(panel, SolarPanel) sinon TypeError, puis ajoute à self.panels."
        )

    def total_watt_peak(self) -> int:
        """Calcule la puissance crête totale des panneaux installés."""
        raise NotImplementedError(
            "À toi de jouer : additionne panel.watt_peak pour chaque panneau de self.panels."
        )

    def run_day(
        self, sun_hours: float, consumption_wh: float, efficiency: float = 0.8
    ) -> dict:
        """Simule une journée complète : production, charge puis consommation."""
        raise NotImplementedError(
            "À toi de jouer : somme produce_wh des panneaux, charge la batterie, consomme consumption_wh et renvoie le bilan."
        )
