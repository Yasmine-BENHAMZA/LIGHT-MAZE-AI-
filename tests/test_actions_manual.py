
from core.actions import Action

position = (2, 3)

for action in Action:
    print(action.name, ":", action.apply(position))
