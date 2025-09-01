# Project M3 — Galton Machine Simulation
# Author: Ailton Peralta Marquez
# Description: Stochastic simulation of 3000 balls in a 12-level Galton machine,
#              with graphical visualization and modular validation.

import random
import matplotlib.pyplot as plt

def simulate_ball():
    """
    Simulates the trajectory of a ball in a 12-level Galton machine.
    Instead of summing ±1, it counts how many times the ball turns right (+1),
    ensuring a final result between 0 and 12.

    This logic avoids out-of-range results, correcting the previous +6 offset
    that could produce negative or overflow values.
    """
    right_turns = 0
    for _ in range(12):
        if random.choice([True, False]):  # Turns right
            right_turns += 1
    return right_turns  # Final container index between 0 and 12

def plot_histogram(data):
    """
    Plots a histogram of ball distribution across containers.

    Includes labels, defined colors, and reproducible style,
    following the visual approach from Project M2.
    """
    containers = list(range(len(data)))
    plt.bar(containers, data, color='dodgerblue', edgecolor='black')
    plt.title("Ball Distribution in the Galton Machine")
    plt.xlabel("Container")
    plt.ylabel("Ball Count")
    plt.xticks(containers)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()

def main():
    """
    Main function orchestrating the full simulation.

    Prioritizes clean execution and intermediate validation,
    consistent with the IMC project philosophy.
    """
    containers = [0] * 13  # Containers from 0 to 12

    # Simulate 3000 balls
    for _ in range(3000):
        result = simulate_ball()
        containers[result] += 1  # No range validation needed: guaranteed by simulate_ball()

    # Display results per container
    for i, count in enumerate(containers):
        print(f"Container {i}: {count} balls")

    # Individual validation
    result = simulate_ball()
    print("Individual validation — Ball landed in container:", result)

    # Graphical visualization
    plot_histogram(containers)

if __name__ == "__main__":
    main()
