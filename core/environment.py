
from core.actions import Action
from core.state import State
from core.mission import Mission
from core.rules import Rules


class Environment:
    def __init__(self, grid, rules=None, mission=None):
        self.grid = grid
        self.rules = rules or Rules()
        self.mission = mission or Mission()

    def get_initial_state(self):
        return State(
            position=self.grid.start,
            energy=self.rules.initial_energy,
            collected_orbs=frozenset()
        )

    def get_valid_actions(self, state):
        if not self.rules.can_move(state):
            return []

        valid_actions = []

        for action in Action:
            new_position = action.apply(state.position)

            if self.grid.is_walkable(new_position):
                valid_actions.append(action)

        return valid_actions

    def get_successor(self, state, action):
        if action not in self.get_valid_actions(state):
            return None

        new_position = action.apply(state.position)

        new_energy = self.rules.calculate_energy(state.energy)

        collected_orbs = state.collected_orbs

        if (
            new_position in self.grid.orbs
            and new_position not in collected_orbs
        ):
            new_energy = self.rules.collect_orb(new_energy)
            collected_orbs = collected_orbs | {new_position}

        return State(
            position=new_position,
            energy=new_energy,
            collected_orbs=collected_orbs
        )

    def get_successors(self, state):
        successors = []

        for action in self.get_valid_actions(state):
            next_state = self.get_successor(state, action)

            if next_state is not None:
                successors.append((action, next_state))

        return successors

    def is_goal(self, state):
        return self.mission.is_completed(state, self.grid)
