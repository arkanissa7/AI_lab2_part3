"""
Plotting functions for Part 3.
"""

from __future__ import annotations

from typing import List

import matplotlib.pyplot as plt


def plot_history(history: List[dict], filename: str) -> None:
    """Create the required graph and save it as an image."""
    generations = [row["generation"] for row in history]
    avg_correct = [row["avg_correct_percent"] for row in history]
    avg_incorrect = [row["avg_incorrect_percent"] for row in history]
    avg_learned = [row["avg_learned_bits_percent"] for row in history]

    plt.figure(figsize=(10, 6))

    plt.plot(generations, avg_incorrect, label="Positions incorrect")
    plt.plot(generations, avg_correct, label="Positions correct")
    plt.plot(generations, avg_learned, label="Learned bits (?)")

    plt.xlabel("Generation")
    plt.ylabel("Average percentage")
    plt.title("Baldwin Effect Simulation")
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(filename, dpi=200)
    plt.show()
