"""
Main file for Part 3: Baldwin Effect simulation.

Run:
    python main.py

Output:
    baldwin_effect_history.csv
    baldwin_effect_graph.png
"""

from __future__ import annotations

import random
from typing import List

from config import (
    GENERATIONS,
    GENOME_LENGTH,
    LEARNING_TRIALS,
    POPULATION_SIZE,
    RANDOM_SEED,
)
from ga_operators import create_next_generation
from learning import evaluate_population
from plotting import plot_history
from population import create_initial_population, genome_to_string, make_target
from statistics_utils import collect_statistics, save_history_csv


def run_experiment() -> None:
    """Run the complete Baldwin Effect simulation."""
    rng = random.Random(RANDOM_SEED)

    target = make_target(rng)
    population = create_initial_population(target, rng)

    history: List[dict] = []

    print("=" * 60)
    print("Part 3 - Baldwin Effect Simulation")
    print("=" * 60)
    print(f"Target genome: {genome_to_string(target)}")
    print(f"Population size: {POPULATION_SIZE}")
    print(f"Genome length: {GENOME_LENGTH}")
    print(f"Learning trials per individual: {LEARNING_TRIALS}")
    print(f"Generations: {GENERATIONS}")
    print("=" * 60)

    for generation in range(GENERATIONS + 1):
        # Each generation is first evaluated using lifetime learning.
        evaluate_population(population, target, rng)

        # Record statistics for the report and graph.
        stats = collect_statistics(generation, population, target)
        history.append(stats)

        # Print progress every 10 generations.
        if generation % 10 == 0 or generation == GENERATIONS:
            print(
                f"Generation {generation:3d} | "
                f"correct={stats['avg_correct_percent']:6.2f}% | "
                f"incorrect={stats['avg_incorrect_percent']:6.2f}% | "
                f"learned={stats['avg_learned_bits_percent']:6.2f}% | "
                f"avg_fitness={stats['avg_fitness']:6.2f} | "
                f"best_fitness={stats['best_fitness']:6.2f}"
            )

        # Do not create a new generation after the final evaluation.
        if generation < GENERATIONS:
            population = create_next_generation(population, rng)

    save_history_csv(history, "baldwin_effect_history.csv")
    plot_history(history, "baldwin_effect_graph.png")

    print("=" * 60)
    print("Saved output files:")
    print("baldwin_effect_history.csv")
    print("baldwin_effect_graph.png")
    print("=" * 60)


if __name__ == "__main__":
    run_experiment()
