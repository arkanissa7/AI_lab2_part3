"""
Genetic Algorithm operators for Part 3.
"""

from __future__ import annotations

import random
from typing import List, Tuple

from config import (
    CROSSOVER_RATE,
    ELITE_SIZE,
    GENES,
    GENOME_LENGTH,
    MUTATION_RATE,
    POPULATION_SIZE,
    TOURNAMENT_SIZE,
)
from models import Individual


def tournament_selection(population: List[Individual], rng: random.Random) -> Individual:
    """
    Select one parent using tournament selection.

    A few individuals are sampled randomly, and the one with the highest
    fitness is selected.
    """
    competitors = rng.sample(population, TOURNAMENT_SIZE)
    return max(competitors, key=lambda ind: ind.fitness)


def one_point_crossover(
    parent1: Individual,
    parent2: Individual,
    rng: random.Random,
) -> Tuple[Individual, Individual]:
    """
    Apply one-point crossover.

    The children receive the prefix from one parent and the suffix from the
    other parent.
    """
    if rng.random() >= CROSSOVER_RATE:
        return parent1.copy_genome_only(), parent2.copy_genome_only()

    point = rng.randrange(1, GENOME_LENGTH)

    child1_genome = parent1.genome[:point] + parent2.genome[point:]
    child2_genome = parent2.genome[:point] + parent1.genome[point:]

    return Individual(child1_genome), Individual(child2_genome)


def mutate(individual: Individual, rng: random.Random) -> None:
    """
    Mutate an individual.

    Each gene has a small probability to change into one of the other possible
    symbols from {0, 1, ?}.
    """
    for i in range(GENOME_LENGTH):
        if rng.random() < MUTATION_RATE:
            current_gene = individual.genome[i]
            possible_new_values = [g for g in GENES if g != current_gene]
            individual.genome[i] = rng.choice(possible_new_values)


def create_next_generation(population: List[Individual], rng: random.Random) -> List[Individual]:
    """
    Create the next generation using:
    - elitism
    - tournament selection
    - one-point crossover
    - mutation

    The learning phase is not inherited directly. Only the genome is passed to
    the next generation.
    """
    sorted_population = sorted(population, key=lambda ind: ind.fitness, reverse=True)

    next_population: List[Individual] = [
        ind.copy_genome_only()
        for ind in sorted_population[:ELITE_SIZE]
    ]

    while len(next_population) < POPULATION_SIZE:
        parent1 = tournament_selection(population, rng)
        parent2 = tournament_selection(population, rng)

        child1, child2 = one_point_crossover(parent1, parent2, rng)

        mutate(child1, rng)
        mutate(child2, rng)

        next_population.append(child1)

        if len(next_population) < POPULATION_SIZE:
            next_population.append(child2)

    return next_population
