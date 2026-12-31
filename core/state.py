
from dataclasses import dataclass


@dataclass(frozen=True)
class State:
    position: tuple
    energy: int
    collected_orbs: frozenset = frozenset()

    def __post_init__(self):
        if len(self.position) != 2:
            raise ValueError("La position doit contenir une ligne et une colonne.")

        if self.energy < 0:
            raise ValueError("L'énergie ne peut pas être négative.")

        object.__setattr__(self, "position", tuple(self.position))
        object.__setattr__(
            self,
            "collected_orbs",
            frozenset(tuple(orb) for orb in self.collected_orbs)
        )

    def __str__(self):
        return (
            f"State(position={self.position}, "
            f"energy={self.energy}, "
            f"collected_orbs={self.collected_orbs})"
        )
