
from core.grid import Grid
from core.state import State
from core.mission import Mission

grid = Grid(
    cells=[
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ],
    start=(0, 0),
    exit=(2, 2),
    orbs=[(1, 1), (1, 2)]
)

state_without_orbs = State(
    position=(2, 2),
    energy=10,
    collected_orbs=set()
)

state_with_orbs = State(
    position=(2, 2),
    energy=10,
    collected_orbs={(1, 1), (1, 2)}
)

simple_mission = Mission(require_all_orbs=False)
complete_mission = Mission(require_all_orbs=True)

print(
    "Mission simple :",
    simple_mission.is_completed(state_without_orbs, grid)
)

print(
    "Mission complète sans orbes :",
    complete_mission.is_completed(state_without_orbs, grid)
)

print(
    "Mission complète avec tous les orbes :",
    complete_mission.is_completed(state_with_orbs, grid)
)
