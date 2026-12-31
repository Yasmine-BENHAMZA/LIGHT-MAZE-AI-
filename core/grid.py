
class Grid:
    def __init__(self, cells, start, exit, orbs=None):
        if not cells or not cells[0]:
            raise ValueError("La grille ne peut pas être vide.")

        width = len(cells[0])

        if any(len(row) != width for row in cells):
            raise ValueError("Toutes les lignes doivent avoir la même longueur.")

        if any(cell not in (0, 1) for row in cells for cell in row):
            raise ValueError("Les cellules doivent contenir uniquement 0 ou 1.")

        self.cells = tuple(tuple(row) for row in cells)
        self.height = len(self.cells)
        self.width = width

        self.start = tuple(start)
        self.exit = tuple(exit)
        self.orbs = frozenset(tuple(orb) for orb in (orbs or []))

        if not self.is_walkable(self.start):
            raise ValueError("Le départ doit être sur une case libre.")

        if not self.is_walkable(self.exit):
            raise ValueError("La sortie doit être sur une case libre.")

        if self.start == self.exit:
            raise ValueError("Le départ et la sortie doivent être différents.")

        for orb in self.orbs:
            if not self.is_walkable(orb):
                raise ValueError(f"L'orbe {orb} doit être sur une case libre.")

            if orb == self.start or orb == self.exit:
                raise ValueError("Un orbe ne peut pas être placé au départ ou à la sortie.")

    def in_bounds(self, position):
        row, col = position

        return (
            0 <= row < self.height
            and 0 <= col < self.width
        )

    def is_wall(self, position):
        if not self.in_bounds(position):
            return True

        row, col = position
        return self.cells[row][col] == 1

    def is_walkable(self, position):
        return self.in_bounds(position) and not self.is_wall(position)

    def get_neighbors(self, position):
        if not self.is_walkable(position):
            return []

        row, col = position

        directions = [
            (-1, 0),  # Haut
            (1, 0),   # Bas
            (0, -1),  # Gauche
            (0, 1)    # Droite
        ]

        neighbors = []

        for dr, dc in directions:
            new_position = (row + dr, col + dc)

            if self.is_walkable(new_position):
                neighbors.append(new_position)

        return neighbors

    def __str__(self):
        return (
            f"Grid(width={self.width}, "
            f"height={self.height}, "
            f"start={self.start}, "
            f"exit={self.exit}, "
            f"orbs={len(self.orbs)})"
        )
