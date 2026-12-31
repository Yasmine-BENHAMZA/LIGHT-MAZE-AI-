from dataclasses import dataclass


@dataclass(frozen=True)
class Rules:

    initial_energy: int = 30
    move_cost: int = 1
    orb_energy: int = 10
    max_energy: int = 30

    def __post_init__(self):

        values = [
            self.initial_energy,
            self.move_cost,
            self.orb_energy,
            self.max_energy
        ]

        if any(value < 0 for value in values):
            raise ValueError("Les valeurs d'énergie doivent être positives ou nulles.")

        if self.initial_energy > self.max_energy:
            raise ValueError("L'énergie initiale dépasse l'énergie maximale.")

    def can_move(self, state):

        return state.energy >= self.move_cost

    def calculate_energy(self, energy):

        return energy - self.move_cost

    def collect_orb(self, energy):

        return min(
            self.max_energy,
            energy + self.orb_energy
        )