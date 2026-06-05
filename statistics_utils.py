"""
Statistics collection and CSV output for the Baldwin Effect simulation.
"""

from __future__ import annotations

import csv
from typing import List

from config import GENOME_LENGTH, POPULATION_SIZE
from models import Individual
from population import genome_to_string


def percent_correct(individual: Individual, target: List[str]) -> float:
    """Percentage of fixed positions that match the target."""
    correct = 0

    for gene, target_bit in zip(individual.genome, target):
        if gene == target_bit:
            correct += 1

    return 100.0 * correct / GENOME_LENGTH


def percent_incorrect(individual: Individual, target: List[str]) -> float:
    """Percentage of fixed positions that are incorrect."""
    incorrect = 0

    for gene, target_bit in zip(individual.genome, target):
        if gene != "?" and gene != target_bit:
            incorrect += 1

    return 100.0 * incorrect / GENOME_LENGTH


def percent_learned_bits(individual: Individual) -> float:
    """
    Percentage of learnable positions.

    In this experiment, '?' positions are considered the positions that can be
    learned during the individual's lifetime.
    """
    return 100.0 * individual.genome.count("?") / GENOME_LENGTH


def collect_statistics(
    generation: int,
    population: List[Individual],
    target: List[str],
) -> dict:
    """
    Collect the required statistics for one generation.

    Required for the graph:
    - average positions incorrect
    - average positions correct
    - average learned bits
    """
    avg_correct = sum(percent_correct(ind, target) for ind in population) / POPULATION_SIZE
    avg_incorrect = sum(percent_incorrect(ind, target) for ind in population) / POPULATION_SIZE
    avg_learned = sum(percent_learned_bits(ind) for ind in population) / POPULATION_SIZE

    avg_fitness = sum(ind.fitness for ind in population) / POPULATION_SIZE
    best_fitness = max(ind.fitness for ind in population)

    learning_success_rate = (
        sum(1 for ind in population if ind.learned_success)
        / POPULATION_SIZE
        * 100.0
    )

    best_individual = max(population, key=lambda ind: ind.fitness)

    return {
        "generation": generation,
        "avg_correct_percent": avg_correct,
        "avg_incorrect_percent": avg_incorrect,
        "avg_learned_bits_percent": avg_learned,
        "avg_fitness": avg_fitness,
        "best_fitness": best_fitness,
        "learning_success_rate": learning_success_rate,
        "best_genome": genome_to_string(best_individual.genome),
    }


def save_history_csv(history: List[dict], filename: str) -> None:
    """Save experiment statistics to a CSV file."""
    fieldnames = [
        "generation",
        "avg_correct_percent",
        "avg_incorrect_percent",
        "avg_learned_bits_percent",
        "avg_fitness",
        "best_fitness",
        "learning_success_rate",
        "best_genome",
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(history)
