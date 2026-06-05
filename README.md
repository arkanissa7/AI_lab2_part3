# AI Lab 2 — Part 3: Baldwin Effect Simulation

This project simulates the **Baldwin Effect** using a genetic algorithm. Each individual has a genome of length 20 containing:

- `0` or `1` — fixed genetic values.
- `?` — values that may be learned during the individual's lifetime.

A random binary target genome is generated at the beginning of the experiment. Individuals with incorrect fixed bits cannot reach the target through learning. The remaining individuals receive up to 1,000 random learning trials to guess their `?` positions. Faster learning produces a higher fitness score.

The learned values are **not inherited directly**. Only the genome is passed to the next generation, allowing the simulation to demonstrate how learning can guide evolution over time.

## Genetic Algorithm

Each new generation is created using:

- Tournament selection
- One-point crossover
- Mutation over the alphabet `{0, 1, ?}`
- Elitism

The default parameters are defined in `config.py`.

## Project Files

| File | Purpose |
|---|---|
| `main.py` | Runs the complete experiment. |
| `config.py` | Stores the simulation and GA parameters. |
| `models.py` | Defines the `Individual` data model. |
| `population.py` | Creates the target genome and initial population. |
| `learning.py` | Performs lifetime learning and fitness evaluation. |
| `ga_operators.py` | Implements selection, crossover, mutation, and elitism. |
| `statistics_utils.py` | Collects statistics and saves them to CSV. |
| `plotting.py` | Generates the final graph. |

## How to Run

Make sure Python is installed, then install Matplotlib if needed:

```bash
pip install matplotlib
```

Run the simulation from the Part 3 folder:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

## Output

The program prints progress every 10 generations and creates:

- `baldwin_effect_history.csv` — statistics for every generation.
- `baldwin_effect_graph.png` — graph showing the average percentages of correct, incorrect, and learnable (`?`) positions.

With the default random seed, the percentage of correct positions rises from about **25%** to about **99%**, while incorrect and learnable positions decrease to approximately **1% or less**.

![Baldwin Effect Simulation](baldwin_effect_graph.png)
