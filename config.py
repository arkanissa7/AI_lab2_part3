"""
Configuration parameters for Part 3: Baldwin Effect simulation.
"""

# Genome and population parameters
GENOME_LENGTH = 20
POPULATION_SIZE = 1000
LEARNING_TRIALS = 1000
GENERATIONS = 100

# Genetic Algorithm parameters
TOURNAMENT_SIZE = 4
CROSSOVER_RATE = 0.80
MUTATION_RATE = 0.01
ELITE_SIZE = 10

# Reproducibility
RANDOM_SEED = 42

# Gene alphabet
GENES = ("0", "1", "?")
