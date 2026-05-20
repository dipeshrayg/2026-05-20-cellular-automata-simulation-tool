import matplotlib.pyplot as plt
import numpy as np

# Global variables for visualization
fig, ax = None, None
grid_image = None

def setup_visualization(grid_size):
    """
    Initializes the matplotlib figure and axes for the grid visualization.

    Parameters:
        grid_size (int): Size of the cellular automata grid.
    """
    global fig, ax, grid_image

    fig, ax = plt.subplots()
    fig.canvas.set_window_title("Cellular Automata Simulation")

    # Set up the axes and grid display
    ax.set_xlim(0, grid_size)
    ax.set_ylim(0, grid_size)
    ax.set_xticks(range(grid_size))
    ax.set_yticks(range(grid_size))
    ax.grid(color="gray", linestyle="--", linewidth=0.5)
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.set_aspect("equal")

    # Initialize the grid image
    grid_image = ax.imshow(np.zeros((grid_size, grid_size)), cmap="binary", origin="upper", interpolation="none")
    plt.pause(0.1)  # Small pause to ensure UI responsiveness

def refresh_grid(grid):
    """
    Updates the grid visualization with the current state of the cellular automata.

    Parameters:
        grid (numpy.ndarray): The current state of the cellular automata grid.
    """
    global grid_image

    if grid_image is not None:
        grid_image.set_data(grid)
        plt.draw()
        plt.pause(0.1)  # Small pause for real-time updates

def show_visualization():
    """
    Displays the matplotlib visualization window.
    """
    plt.show()

def close_visualization():
    """
    Closes the matplotlib visualization window.
    """
    global fig

    if fig:
        plt.close(fig)
        fig = None

# Example usage (to be removed in production):
if __name__ == "__main__":
    # Example for testing visualization
    test_grid_size = 10
    setup_visualization(test_grid_size)
    grid = np.random.choice([0, 1], (test_grid_size, test_grid_size))
    
    for _ in range(5):
        refresh_grid(grid)
        grid = np.random.choice([0, 1], (test_grid_size, test_grid_size))
    
    show_visualization()