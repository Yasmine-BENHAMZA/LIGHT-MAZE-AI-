
from enum import Enum


class Action(Enum):
    UP = (-1, 0)
    DOWN = (1, 0)
    LEFT = (0, -1)
    RIGHT = (0, 1)

    def apply(self, position):
        row, col = position
        dr, dc = self.value

        return (row + dr, col + dc)
