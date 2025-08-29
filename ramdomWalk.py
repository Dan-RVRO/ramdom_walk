import random
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

def generate_random_walk_4dirs(num_steps: int, step_length: float = 1.0):
    """
    Generate x and y coordinates for a 2D random walk restricted to the four cardinal directions.

    Args:
        num_steps (int): Number of steps in the random walk.
        step_length (float, optional): Length of each step. Defaults to 1.0.

    Returns:
        tuple[np.ndarray, np.ndarray]: Arrays of x and y coordinates for the walk.
    """
    direction_vectors = {
        "UP":    ( 0,  1),   # Move up: y increases by 1
        "DOWN":  ( 0, -1),   # Move down: y decreases by 1
        "LEFT":  (-1,  0),   # Move left: x decreases by 1
        "RIGHT": ( 1,  0),   # Move right: x increases by 1
    }

    current_x, current_y = 0.0, 0.0  # Start at the origin
    path_x_coords = [current_x]      # List to store x positions
    path_y_coords = [current_y]      # List to store y positions

    for _ in range(num_steps):
        dx, dy = random.choice(list(direction_vectors.values()))  # Randomly pick a direction
        current_x += dx * step_length    # Update x position
        current_y += dy * step_length    # Update y position
        path_x_coords.append(current_x)  # Store new x position
        path_y_coords.append(current_y)  # Store new y position

    return np.array(path_x_coords), np.array(path_y_coords)  # Return as numpy arrays

def plot_setup():
    """
    Set up the plot for the random walk animation.

    args:
        None

    Returns:
        tuple: Figure, axes, trail line artist, and walker marker artist.

    """
    fixed_half_span = 35     # View window half‐span around origin

    # Plot 
    figure, axes = plt.subplots(figsize=(7, 7))  # Create a square plot
    axes.set_title("4-Direction Random Walk", fontsize=14)
    axes.set_xlabel("X Position", fontsize=12)
    axes.set_ylabel("Y Position", fontsize=12)
    axes.grid(True)  
    
    # Create artists for the trail and the walker marker
    trail_line_artist, = axes.plot([], [], color='green', lw=2, label="Walk Trail")  # Line for the walk path
    walker_marker_artist, = axes.plot([], [], 'bo', ms=8, label="Current Position")  # Red dot for current position

    # Lock the camera: origin always centered in fixed window
    axes.set_xlim(-fixed_half_span, fixed_half_span)
    axes.set_ylim(-fixed_half_span, fixed_half_span)
    axes.set_aspect('equal', adjustable='box')
    
    return figure, axes, trail_line_artist, walker_marker_artist




def main():
    # ----- Configuration -----
    total_steps     = 1000    # Number of moves in the walk
    step_size       = 1.5    # Length of each step
    
    # Generate the random‐walk coordinates
    x_positions, y_positions = generate_random_walk_4dirs(total_steps, step_size)

  

    # ----- Animation Callbacks -----
    def initialize_animation_frame():
        """
        Clear the trail and the walker marker for a fresh start.
        """
        trail_line_artist.set_data([], [])         # Clear the trail line
        walker_marker_artist.set_data([], [])      # Clear the walker marker
        return trail_line_artist, walker_marker_artist

    def update_animation_frame(frame_index: int):
        """
        Draw the trail up to `frame_index` and place the marker
        at the most recent position.
        """
        trail_line_artist.set_data(
            x_positions[:frame_index],             # Trail up to current frame
            y_positions[:frame_index]
        )
        current_x = x_positions[frame_index - 1]   # Current x position
        current_y = y_positions[frame_index - 1]   # Current y position
        walker_marker_artist.set_data([current_x], [current_y])  # Move marker
        return trail_line_artist, walker_marker_artist

    # ----- Create and Run the Animation -----
    random_walk_animation = FuncAnimation(
        figure,
        update_animation_frame,                    # Function to update each frame
        frames=range(1, len(x_positions)),         # Number of frames
        init_func=initialize_animation_frame,      # Initialization function
        blit=True,                                # Only redraw changed parts
        interval=80,                              # Delay between frames (ms)
        repeat=False                              # Do not repeat animation
    )

    plt.legend(loc="upper left")                  
    plt.show()                                   

"""
Function main() will only run if you execute this file directly, not when imported.
"""
if __name__ == "__main__":
    main()

"""
Notes: 

For a real project, focus on modularity, configurability, error handling, documentation, 
and testing to make your code robust, maintainable, and user-friendly.
"""