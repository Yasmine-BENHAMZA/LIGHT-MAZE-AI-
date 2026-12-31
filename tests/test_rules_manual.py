
from core.rules import Rules
from core.state import State

rules = Rules()

state = State(
    position=(2, 3),
    energy=15,
    collected_orbs=set()
)

print("Peut se déplacer :", rules.can_move(state))
print("Énergie après déplacement :", rules.calculate_energy(state.energy))
print("Énergie après récupération :", rules.collect_orb(state.energy))
print("Énergie maximale respectée :", rules.collect_orb(25) <= rules.max_energy)
print("Peut se déplacer sans énergie :", rules.can_move(
    State(position=(2, 3), energy=0)
))
