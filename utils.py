import numpy as np

def validate_grid_size(size):
    """
    Validates the grid size input.

    Parameters:
        size (str): User input for grid size.

    Returns:
        int: Validated grid size as an integer.

    Raises:
        ValueError: If the size is invalid.
    """
    try:
        size = int(size)
        if size <= 0:
            raise ValueError("Grid size must be a positive integer greater than zero.")
        return size
    except ValueError:
        raise ValueError("Invalid grid size. Please provide a positive integer.")

def validate_rule(rule, valid_rules):
    """
    Validates the selected rule.

    Parameters:
        rule (str): User input for rule name.
        valid_rules (list): List of valid rule names.

    Returns:
        str: Validated rule name.

    Raises:
        ValueError: If the rule is invalid.
    """
    if rule not in valid_rules:
        raise ValueError(f"Invalid rule: {rule}. Available rules are: {', '.join(valid_rules)}.")
    return rule

def validate_neighborhood(neighborhood, valid_neighborhoods):
    """
    Validates the selected neighborhood type.

    Parameters:
        neighborhood (str): User input for neighborhood type.
        valid_neighborhoods (list): List of valid neighborhood types.

    Returns:
        str: Validated neighborhood type.

    Raises:
        ValueError: If the neighborhood type is invalid.
    """
    if neighborhood not in valid_neighborhoods:
        raise ValueError(f"Invalid neighborhood type: {neighborhood}. Available types are: {', '.join(valid_neighborhoods)}.")
    return neighborhood

def create_empty_grid(size):
    """
    Creates an empty grid of the given size.

    Parameters:
        size (int): Size of the grid.

    Returns:
        numpy.ndarray: An empty grid filled with zeros.
    """
    return np.zeros((size, size), dtype=int)

def create_random_grid(size):
    """
    Creates a grid of the given size with random 0s and 1s.

    Parameters:
        size (int): Size of the grid.

    Returns:
        numpy.ndarray: A grid with random 0s and 1s.
    """
    return np.random.choice([0, 1], (size, size))

def normalize_grid(grid):
    """
    Ensures all values in the grid are either 0 or 1.

    Parameters:
        grid (numpy.ndarray): The grid to normalize.

    Returns:
        numpy.ndarray: The normalized grid.
    """
    return np.clip(grid, 0, 1)

def safe_grid_update(grid, x, y, value):
    """
    Updates a specific cell in the grid safely.

    Parameters:
        grid (numpy.ndarray): The grid.
        x (int): Row index of the cell to update.
        y (int): Column index of the cell to update.
        value (int): The new value for the cell (0 or 1).

    Returns:
        numpy.ndarray: The updated grid.

    Raises:
        ValueError: If the provided indices are out of bounds or value is invalid.
    """
    rows, cols = grid.shape
    if not (0 <= x < rows and 0 <= y < cols):
        raise ValueError(f"Cell coordinates ({x}, {y}) are out of bounds for grid size ({rows}, {cols}).")
    if value not in [0, 1]:
        raise ValueError("Cell value must be 0 or 1.")

    grid[x, y] = value
    return grid