
from dataclasses import dataclass


@dataclass(frozen=True)
class Rules:
    initial_energy: int = 30
    move_cost: int = 1
    orb_energy: int = 10
    max_energy: int = 30

    def __post_init__(self):
        if self.initial_energy < 0:
            raise ValueError("L'énergie initiale ne peut pas être négative.")

        if self.move_cost < 0:
            raise ValueError("Le coût d'un déplacement ne peut pas être négatif.")

        if self.orb_energy < 0:
            raise ValueError("La recharge d'un orbe ne peut pas être négative.")

        if self.max_energy < 0:
            raise ValueError("L'énergie maximale ne peut pas être négative.")

        if self.initial_energy > self.max_energy:
            raise ValueError("L'énergie initiale dépasse l'énergie maximale.")

    def can_move(self, state):
        return state.energy >= self.move_cost

    def calculate_energy(self, energy):
        return max(0, energy - self.move_cost)

    def collect_orb(self, energy):
        return min(self.max_energy, energy + self.orb_energy)
