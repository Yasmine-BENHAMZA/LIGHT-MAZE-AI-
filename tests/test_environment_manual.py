
from core.grid import Grid
from core.environment import Environment
from core.mission import Mission
from core.rules import Rules
from core.actions import Action


grid = Grid(
    cells=[
        [0, 0, 0],
        [0, 1, 0],
        [0, 0, 0]
    ],
    start=(0, 0),
    exit=(2, 2),
    orbs=[(0, 1)]
)

rules = Rules(
    initial_energy=10,
    move_cost=1,
    orb_energy=5,
    max_energy=10
)

environment = Environment(
    grid=grid,
    rules=rules,
    mission=Mission(require_all_orbs=True)
)

# 1. État initial
initial_state = environment.get_initial_state()

print("État initial :", initial_state)

# 2. Actions possibles
print("Actions possibles :", environment.get_valid_actions(initial_state))

# 3. Déplacement vers l'orbe
next_state = environment.get_successor(
    initial_state,
    Action.RIGHT
)

print("État suivant :", next_state)
print("Énergie après déplacement :", next_state.energy)
print("Orbes récupérés :", next_state.collected_orbs)
print("Mission terminée :", environment.is_goal(next_state))

# 4. Retour au départ
state_after_return = environment.get_successor(
    next_state,
    Action.LEFT
)

print("Après retour au départ :", state_after_return)

# 5. Deuxième passage sur l'orbe
state_after_second_visit = environment.get_successor(
    state_after_return,
    Action.RIGHT
)

print("Après un deuxième passage :", state_after_second_visit)
print("Orbes toujours récupérés :", state_after_second_visit.collected_orbs)
print("Énergie finale :", state_after_second_visit.energy)
