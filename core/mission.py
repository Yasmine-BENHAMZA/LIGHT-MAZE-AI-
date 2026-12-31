
from dataclasses import dataclass


@dataclass(frozen=True)
class Mission:
    require_all_orbs: bool = False

    def is_completed(self, state, grid):
        if state.position != grid.exit:
            return False

        if self.require_all_orbs:
            return state.collected_orbs == grid.orbs

        return True
