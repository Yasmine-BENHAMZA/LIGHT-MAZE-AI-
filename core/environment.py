from core.actions import Action
from core.state import State
from core.rules import Rules
from core.mission import Mission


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

    def get_predecessors(self, state):
        """
        Recherche les états précédents possibles.

        Chaque candidat est vérifié en appliquant la transition normale.
        Cela évite de supposer que les transitions sont simplement réversibles.
        """

        positions = self.grid.get_neighbors(state.position)

        possible_collections = [state.collected_orbs]

        if (
            state.position in self.grid.orbs
            and state.position in state.collected_orbs
        ):
            possible_collections.append(
                state.collected_orbs - {state.position}
            )

        predecessors = set()

        for previous_position in positions:

            for previous_energy in range(self.rules.max_energy + 1):

                for previous_collected in possible_collections:

                    previous_state = State(
                        previous_position,
                        previous_energy,
                        previous_collected
                    )

                    for action in self.get_valid_actions(previous_state):

                        if action.apply(previous_position) != state.position:
                            continue

                        result = self.get_successor(previous_state, action)

                        if result == state:
                            predecessors.add((action, previous_state))

        return list(predecessors)

    def is_goal(self, state):

        return self.mission.is_completed(state, self.grid)