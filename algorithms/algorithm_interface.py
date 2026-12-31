from dataclasses import dataclass, field
from typing import Optional

from core.state import State
from core.actions import Action


@dataclass
class SearchResult:

    found: bool

    path: list[State] = field(default_factory=list)

    actions: list[Action] = field(default_factory=list)

    expanded: int = 0

    generated: int = 0

    elapsed_seconds: float = 0.0

    final_state: Optional[State] = None

    message: str = ""

    algorithm: str = ""


def reconstruct_path(parent, end):

    states = [end]
    actions = []

    current = end

    while parent[current] is not None:

        previous, action = parent[current]

        states.append(previous)
        actions.append(action)

        current = previous

    states.reverse()
    actions.reverse()

    return states, actions