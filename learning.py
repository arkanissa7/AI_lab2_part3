"""
Lifetime learning and fitness evaluation.

This is the memetic / learning part of the Baldwin Effect experiment.
Each individual receives up to 1000 random trials to guess the '?' positions.
"""

from __future__ import annotations

import random
from typing import List

from config import LEARNING_TRIALS
from models import Individual


def has_incorrect_fixed_bit(individual: Individual, target: List[str]) -> bool:
    """
    Check whether the genome contains a fixed wrong bit.

    If a fixed 0/1 bit is wrong, learning cannot repair it, because learning
    is allowed only for '?' positions.
    """
    for gene, target_bit in zip(individual.genome, target):
        if gene != "?" and gene != target_bit:
            return True

    return False


def evaluate_individual(individual: Individual, target: List[str], rng: random.Random) -> None:
    """
    Evaluate one individual using lifetime learning.

    Learning process:
    1. If the individual has any fixed wrong bit, it cannot reach the target.
    2. Otherwise, the individual tries up to LEARNING_TRIALS random guesses.
    3. Each guess assigns random 0/1 values to all '?' positions.
    4. If the guessed complete string equals the target, learning succeeds.

    Fitness:
    - Failed learning or impossible learning receives low fitness.
    - Successful learning receives higher fitness.
    - Faster learning receives slightly better fitness.
    """
    if has_incorrect_fixed_bit(individual, target):
        individual.learned_success = False
        individual.learning_trial_found = LEARNING_TRIALS
        individual.fitness = 1.0
        return

    learnable_positions = [
        i for i, gene in enumerate(individual.genome)
        if gene == "?"
    ]

    # If there are no '?' positions and no fixed wrong bits,
    # the individual is genetically equal to the target.
    if not learnable_positions:
        individual.learned_success = True
        individual.learning_trial_found = 0
        individual.fitness = 20.0
        return

    # Try to learn the unknown '?' positions by random guesses.
    for trial in range(1, LEARNING_TRIALS + 1):
        guessed = individual.genome[:]

        for pos in learnable_positions:
            guessed[pos] = rng.choice(("0", "1"))

        if guessed == target:
            individual.learned_success = True
            individual.learning_trial_found = trial

            # Faster learning gives better fitness.
            # The value is between about 1 and 20.
            individual.fitness = (
                1.0
                + 19.0 * (LEARNING_TRIALS - trial + 1) / LEARNING_TRIALS
            )
            return

    individual.learned_success = False
    individual.learning_trial_found = LEARNING_TRIALS
    individual.fitness = 1.0


def evaluate_population(population: List[Individual], target: List[str], rng: random.Random) -> None:
    """Evaluate all individuals in the population."""
    for individual in population:
        evaluate_individual(individual, target, rng)
