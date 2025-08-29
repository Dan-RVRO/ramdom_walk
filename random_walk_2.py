import  random
import  numpy                as np
import  matplotlib.pyplot    as plt
from    matplotlib.animation import FuncAnimation

def generate_random_walk_4dirs(num_steps: int, step_length: float = 1.0):
    """
    Generate x and y coordinates for a 2D random walk restricted to four cardinal directions.

    Args:
        num_steps (int): Number of steps in the random walk.
        step_length (float): Length of each step.

    Returns:
        tuple[np.ndarray, np.ndarray]: Arrays of x and y coordinates for the walk.
    """
    direction_vectors = {
        "UP":    ( 0,  1),
        "DOWN":  ( 0, -1),
        "LEFT":  (-1,  0),
        "RIGHT": ( 1,  0),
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

    #print("path_x_coords:", path_x_coords, "path_y_coords:", path_y_coords)  # Debug print

    return np.array(path_x_coords), np.array(path_y_coords)  # Return as numpy arrays

def plot_setup(fixed_half_span=35):
    """
    Set up the plot and return figure, axes, and artists.

    Args:
        fixed_half_span (int): Half the width/height of the plot window.

    Returns:
        tuple: figure, axes, trail_line_artist, walker_marker_artist
    """
    figure, axes = plt.subplots(figsize=(7, 7))  # Create a square plot
    axes.set_title("4-Direction Random Walk", fontsize=14)
    axes.set_xlabel("X Position", fontsize=12)
    axes.set_ylabel("Y Position", fontsize=12)
    axes.grid(True)

    # Create artists for the trail and the walker marker
    trail_line_artist, = axes.plot([], [], color='green', lw=2, label="Walk Trail")  # Path line
    walker_marker_artist, = axes.plot([], [], 'bo', ms=8, label="Current Position")  # Blue dot for current position
    
    # Lock the camera: origin always centered in fixed window
    axes.set_xlim(-fixed_half_span, fixed_half_span)
    axes.set_ylim(-fixed_half_span, fixed_half_span)
    axes.set_aspect('equal', adjustable='box')

    return figure, trail_line_artist, walker_marker_artist

def initialize_animation_frame(trail_line_artist, walker_marker_artist):
    """
    Clear the trail and the walker marker for a fresh start.

    Args:
        trail_line_artist: The Line2D artist for the trail.
        walker_marker_artist: The Line2D artist for the walker marker.

    Returns:
        tuple: The cleared artists.
    """
    trail_line_artist.set_data([], [])         # Clear the trail line
    walker_marker_artist.set_data([], [])      # Clear the walker marker

    return trail_line_artist, walker_marker_artist

def update_animation_frame(frame_index, x_positions, y_positions, trail_line_artist, walker_marker_artist):
    """
    Draw the trail up to `frame_index` and place the marker at the most recent position.

    Args:
        frame_index (int): The current frame index.
        x_positions (np.ndarray): Array of x positions.
        y_positions (np.ndarray): Array of y positions.
        trail_line_artist: The Line2D artist for the trail.
        walker_marker_artist: The Line2D artist for the walker marker.

    Returns:
        tuple: The updated artists.
    """
    # Update the trail line to show the path up to the current frame
    trail_line_artist.set_data(x_positions[:frame_index], y_positions[:frame_index])
    
    # Update the marker to the current position
    current_x = x_positions[frame_index - 1]
    current_y = y_positions[frame_index - 1]
    walker_marker_artist.set_data([current_x], [current_y])

    return trail_line_artist, walker_marker_artist

def run_animation(x_positions, y_positions, trail_line_artist, walker_marker_artist, figure):
    """
    Create and run the animation.

    Args:
        x_positions (np.ndarray): Array of x positions.
        y_positions (np.ndarray): Array of y positions.
        trail_line_artist: The Line2D artist for the trail.
        walker_marker_artist: The Line2D artist for the walker marker.
        figure: The matplotlib figure.

    Returns:
        FuncAnimation: The animation object.
    """
    anim = FuncAnimation(
        figure,
        lambda frame: update_animation_frame(frame, x_positions, y_positions, trail_line_artist, walker_marker_artist),
        frames=range(1, len(x_positions)),
        init_func=lambda: initialize_animation_frame(trail_line_artist, walker_marker_artist),
        blit=True,
        interval=80,
        repeat=False
    )

    return anim

def main():
    """
    Main function to coordinate the random walk generation, plotting, and animation.
    """
    # Configuration
    total_steps = 1000        # Number of moves in the walk
    step_size = 1.5           # Length of each step
    fixed_half_span = 35      # View window half-span around origin

    # Generate random walk data
    x_positions, y_positions = generate_random_walk_4dirs(total_steps, step_size)

    # Set up plot and artists
    figure, trail_line_artist, walker_marker_artist = plot_setup(fixed_half_span)

    # Run animation
    anim = run_animation(x_positions, y_positions, trail_line_artist, walker_marker_artist, figure)

    plt.legend(loc="upper left")  # Show legend
    plt.show()                    # Display the plot

if __name__ == "__main__":
    main()  # Only run main if this script is executed directly