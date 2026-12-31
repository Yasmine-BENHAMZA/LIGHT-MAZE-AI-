
from core.state import State

state1 = State(
    position=(2, 3),
    energy=15,
    collected_orbs={(1, 2), (3, 4)}
)

state2 = State(
    position=(2, 3),
    energy=15,
    collected_orbs={(1, 2), (3, 4)}
)

print(state1)
print("États identiques :", state1 == state2)
print("État utilisable dans un set :", state1 in {state2})
print("Nombre d'orbes récupérés :", len(state1.collected_orbs))
