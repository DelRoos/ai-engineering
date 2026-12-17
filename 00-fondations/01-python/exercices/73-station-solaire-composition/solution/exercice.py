"""Solution de référence : station solaire par composition et conception de classes."""


class SolarPanel:
    """Panneau solaire photovoltaïque produisant de l'énergie en Wh."""

    def __init__(self, label: str, watt_peak: int) -> None:
        """Initialise le nom du panneau et sa puissance crête en watts."""
        if watt_peak <= 0:
            raise ValueError("La puissance crête doit être strictement positive.")
        self.label = label
        self.watt_peak = watt_peak

    def produce_wh(self, sun_hours: float, efficiency: float = 0.8) -> float:
        """Calcule l'énergie produite en Wh sur la journée."""
        if sun_hours < 0:
            raise ValueError("Le nombre d'heures d'ensoleillement doit être positif.")
        if not (0.0 < efficiency <= 1.0):
            raise ValueError("Le rendement doit être compris dans ]0.0, 1.0].")
        return round(self.watt_peak * sun_hours * efficiency, 2)


class Battery:
    """Batterie de stockage d'énergie solaire en Wh."""

    def __init__(self, capacity_wh: float, charge_wh: float = 0.0) -> None:
        """Initialise la capacité maximale et la charge initiale."""
        if capacity_wh <= 0:
            raise ValueError("La capacité de la batterie doit être strictement positive.")
        if not (0.0 <= charge_wh <= capacity_wh):
            raise ValueError(
                "La charge initiale doit être comprise entre 0 et la capacité."
            )
        self.capacity_wh = capacity_wh
        self.charge_wh = charge_wh

    def charge(self, energy_wh: float) -> float:
        """Charge la batterie sans dépasser sa capacité et renvoie l'énergie stockée."""
        if energy_wh < 0:
            raise ValueError("L'énergie à charger ne peut pas être négative.")
        available_space = self.capacity_wh - self.charge_wh
        stored = round(min(energy_wh, available_space), 2)
        self.charge_wh = round(self.charge_wh + stored, 2)
        return stored

    def consume(self, energy_wh: float) -> float:
        """Consomme de l'énergie si la charge suffit, et renvoie la charge restante."""
        if energy_wh < 0:
            raise ValueError("L'énergie consommée ne peut pas être négative.")
        if energy_wh > self.charge_wh:
            raise ValueError("Énergie insuffisante dans la batterie.")
        self.charge_wh = round(self.charge_wh - energy_wh, 2)
        return self.charge_wh

    @property
    def level_percent(self) -> float:
        """Pourcentage de charge actuel, arrondi à 1 décimale."""
        return round((self.charge_wh / self.capacity_wh) * 100, 1)


class SolarStation:
    """Station solaire assemblant des panneaux et une batterie par composition."""

    def __init__(self, name: str, battery: Battery) -> None:
        """Initialise la station avec sa batterie et une liste vide de panneaux."""
        if not isinstance(battery, Battery):
            raise TypeError("Une instance de Battery est attendue.")
        self.name = name
        self.battery = battery
        self.panels: list[SolarPanel] = []

    def add_panel(self, panel: SolarPanel) -> None:
        """Ajoute un panneau solaire à la station."""
        if not isinstance(panel, SolarPanel):
            raise TypeError("Une instance de SolarPanel est attendue.")
        self.panels.append(panel)

    def total_watt_peak(self) -> int:
        """Calcule la puissance crête totale des panneaux installés."""
        return sum(panel.watt_peak for panel in self.panels)

    def run_day(
        self, sun_hours: float, consumption_wh: float, efficiency: float = 0.8
    ) -> dict:
        """Simule une journée complète : production, charge puis consommation."""
        produced_wh = round(
            sum(panel.produce_wh(sun_hours, efficiency) for panel in self.panels), 2
        )
        stored_wh = self.battery.charge(produced_wh)
        self.battery.consume(consumption_wh)
        return {
            "produced_wh": produced_wh,
            "stored_wh": stored_wh,
            "battery_level_percent": self.battery.level_percent,
        }
