"""
Data models for the Baldwin Effect simulation.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import List

from config import LEARNING_TRIALS


@dataclass
class Individual:
    """
    One creature in the Baldwin Effect experiment.

    genome:
        A list of symbols from {0, 1, ?}.
        0/1 are fixed genetic values.
        '?' is a learnable value that can be guessed during lifetime.

    fitness:
        Fitness value after the learning phase.

    learned_success:
        True if the individual managed to learn the target during its lifetime.

    learning_trial_found:
        The trial number in which the target was found.
        If learning failed, this remains LEARNING_TRIALS.
    """

    genome: List[str]
    fitness: float = 0.0
    learned_success: bool = False
    learning_trial_found: int = LEARNING_TRIALS

    def copy_genome_only(self) -> "Individual":
        """
        Return a copy of the genome only.

        The learned result is not inherited. This is important for the
        Baldwin Effect: learning changes fitness, but learned values are not
        directly written back into the genome.
        """
        return Individual(self.genome[:])
