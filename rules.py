import numpy as np

def apply_rule(grid, rule_name, neighborhood_type):
    """
    Applies the selected rule to the cellular automata grid.
    
    Parameters:
        grid (numpy.ndarray): The current state of the grid.
        rule_name (str): The name of the rule (e.g., "Conway", "HighLife", "Seeds").
        neighborhood_type (str): The neighborhood type (e.g., "Moore", "Von Neumann").

    Returns:
        numpy.ndarray: The updated grid after applying the rule.
    """
    if rule_name == "Conway":
        return conway_rule(grid, neighborhood_type)
    elif rule_name == "HighLife":
        return highlife_rule(grid, neighborhood_type)
    elif rule_name == "Seeds":
        return seeds_rule(grid, neighborhood_type)
    elif rule_name == "Custom":
        return custom_rule(grid, neighborhood_type)
    else:
        raise ValueError(f"Unknown rule: {rule_name}")

def get_neighbors(grid, x, y, neighborhood_type):
    """
    Computes the neighbors of the cell `(x, y)` based on the specified neighborhood type.
    
    Parameters:
        grid (numpy.ndarray): The grid representing the cellular automata.
        x (int): The row index of the cell.
        y (int): The column index of the cell.
        neighborhood_type (str): The type of neighborhood ("Moore" or "Von Neumann").

    Returns:
        list: The values of the neighboring cells.
    """
    neighbors = []
    rows, cols = grid.shape

    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue

            if neighborhood_type == "Von Neumann" and abs(dx) + abs(dy) > 1:
                continue

            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols:
                neighbors.append(grid[nx, ny])

    return neighbors

def conway_rule(grid, neighborhood_type):
    """
    Implements Conway's Game of Life rule.
    """
    rows, cols = grid.shape
    new_grid = np.zeros_like(grid)

    for x in range(rows):
        for y in range(cols):
            cell = grid[x, y]
            neighbors = get_neighbors(grid, x, y, neighborhood_type)
            alive_neighbors = sum(neighbors)

            if cell == 1 and alive_neighbors in [2, 3]:
                new_grid[x, y] = 1
            elif cell == 0 and alive_neighbors == 3:
                new_grid[x, y] = 1

    return new_grid

def highlife_rule(grid, neighborhood_type):
    """
    Implements the HighLife rule.
    """
    rows, cols = grid.shape
    new_grid = np.zeros_like(grid)

    for x in range(rows):
        for y in range(cols):
            cell = grid[x, y]
            neighbors = get_neighbors(grid, x, y, neighborhood_type)
            alive_neighbors = sum(neighbors)

            if cell == 1 and alive_neighbors in [2, 3]:
                new_grid[x, y] = 1
            elif cell == 0 and alive_neighbors in [3, 6]:
                new_grid[x, y] = 1

    return new_grid

def seeds_rule(grid, neighborhood_type):
    """
    Implements the Seeds rule.
    """
    rows, cols = grid.shape
    new_grid = np.zeros_like(grid)

    for x in range(rows):
        for y in range(cols):
            cell = grid[x, y]
            neighbors = get_neighbors(grid, x, y, neighborhood_type)
            alive_neighbors = sum(neighbors)

            if cell == 0 and alive_neighbors == 2:
                new_grid[x, y] = 1

    return new_grid

def custom_rule(grid, neighborhood_type):
    """
    Implements a custom rule. Users can define their own rules here.
    """
    rows, cols = grid.shape
    new_grid = np.zeros_like(grid)

    for x in range(rows):
        for y in range(cols):
            cell = grid[x, y]
            neighbors = get_neighbors(grid, x, y, neighborhood_type)
            alive_neighbors = sum(neighbors)

            # Example custom rule: If a cell is alive and has exactly 4 neighbors, it survives.
            if cell == 1 and alive_neighbors == 4:
                new_grid[x, y] = 1
            # If a cell is dead and has exactly 5 neighbors, it comes to life.
            elif cell == 0 and alive_neighbors == 5:
                new_grid[x, y] = 1

    return new_grid