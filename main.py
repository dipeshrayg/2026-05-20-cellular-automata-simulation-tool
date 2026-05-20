import numpy as np
import matplotlib.pyplot as plt
from visualization import refresh_grid
from rules import apply_rule

# Constants
def DEFAULT_GRID_SIZE(): return 50
def DEFAULT_RULE(): return "Conway"
def DEFAULT_NEIGHBORHOOD(): return "Moore"
def INITIAL_STATE(): return "Random"

# Global State
state = {
    "grid": None,
    "grid_size": DEFAULT_GRID_SIZE(),
    "rule": DEFAULT_RULE(),
    "neighborhood_type": DEFAULT_NEIGHBORHOOD(),
    "running": False
}

def initialize_grid(grid_size, initial_state):
    if initial_state == "Random":
        return np.random.choice([0, 1], (grid_size, grid_size))
    elif initial_state == "Empty":
        return np.zeros((grid_size, grid_size), dtype=int)
    else:
        return np.zeros((grid_size, grid_size), dtype=int)  # Default fallback

def simulate_step(grid, neighborhood_type):
    new_grid = np.copy(grid)
    directions = [
        (-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)
    ] if neighborhood_type == "Moore" else [
        (-1, 0), (0, -1), (0, 1), (1, 0)
    ]

    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            live_neighbors = sum(
                grid[(i + di) % grid.shape[0], (j + dj) % grid.shape[1]]
                for di, dj in directions
            )
            if grid[i, j] == 1 and (live_neighbors < 2 or live_neighbors > 3):
                new_grid[i, j] = 0
            elif grid[i, j] == 0 and live_neighbors == 3:
                new_grid[i, j] = 1
    return new_grid

def visualize_simulation(grid, title="Grid State"):
    plt.imshow(grid, cmap="Greys", interpolation="nearest")
    plt.title(title)
    plt.show()

def start_headless_simulation():
    print("Starting simulation in headless mode...")
    grid = initialize_grid(state["grid_size"], INITIAL_STATE())
    for step in range(10):
        print(f"Step {step + 1}")
        grid = simulate_step(grid, state["neighborhood_type"])
        visualize_simulation(grid, title=f"Step {step + 1}")

if __name__ == "__main__":
    try:
        import tkinter as tk
        root = tk.Tk()
        root.title("Cellular Automata Simulation Tool")
        state["root"] = root
        root.mainloop()
    except ImportError:
        print("Running in headless mode...")
        start_headless_simulation()
    except Exception as e:
        print(f"Error starting GUI: {e}")
        start_headless_simulation()