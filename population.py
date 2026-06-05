"""
Target creation and initial population generation.
"""

from __future__ import annotations

import random
from typing import List

from config import GENOME_LENGTH, POPULATION_SIZE
from models import Individual


def opposite_bit(bit: str) -> str:
    """Return the opposite binary value."""
    return "1" if bit == "0" else "0"


def make_target(rng: random.Random) -> List[str]:
    """
    Create a random target creature of length 20 over {0, 1}.

    This target is the hidden solution that evolution should gradually reach.
    """
    return [rng.choice(("0", "1")) for _ in range(GENOME_LENGTH)]


def genome_to_string(genome: List[str]) -> str:
    """Convert a genome list into a readable string."""
    return "".join(genome)


def create_random_individual(target: List[str], rng: random.Random) -> Individual:
    """
    Create one individual according to the assignment distribution.

    For each position:
    - 50% probability: '?', meaning this position can be learned.
    - 25% probability: correct fixed bit.
    - 25% probability: incorrect fixed bit.

    Correctness is defined relative to the target string.
    """
    genome: List[str] = []

    for target_bit in target:
        r = rng.random()

        if r < 0.50:
            genome.append("?")
        elif r < 0.75:
            genome.append(target_bit)
        else:
            genome.append(opposite_bit(target_bit))

    return Individual(genome)


def create_initial_population(target: List[str], rng: random.Random) -> List[Individual]:
    """Create the full initial population."""
    return [
        create_random_individual(target, rng)
        for _ in range(POPULATION_SIZE)
    ]
