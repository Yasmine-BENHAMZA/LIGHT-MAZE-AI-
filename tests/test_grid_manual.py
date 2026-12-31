from core.grid import Grid

cells = [
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 1],
    [1, 0, 0, 0, 0],
    [0, 1, 1, 0, 1],
    [0, 0, 0, 0, 0]
]

grid = Grid(
    cells=cells,
    start=(0, 0),
    exit=(4, 4),
    orbs=[(2, 2)]
)

print(grid)
print("Départ accessible :", grid.is_walkable((0, 0)))
print("Mur :", grid.is_wall((0, 2)))
print("Voisins du départ :", grid.get_neighbors((0, 0)))
print("Position hors grille :", grid.in_bounds((5, 5)))