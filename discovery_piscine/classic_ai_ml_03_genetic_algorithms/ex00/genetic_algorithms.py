
#!/usr/bin/env python3

"""
Classic AI & ML 03 - Genetic Algorithms

Optimize four antenna frequencies using a Genetic Algorithm.
The cellular_linux executable evaluates the five location
reliability indices.
"""

import argparse
import random
import re
import subprocess
from pathlib import Path


# ============================================================
# CONSTANTS
# ============================================================

MIN_FREQUENCY = 45.0
MAX_FREQUENCY = 50.0

NUMBER_OF_GENES = 4
DEFAULT_POPULATION_SIZE = 1000
DEFAULT_GENERATIONS = 100

LOCATION_NAMES = [
    "dorms",
    "kitchen",
    "showers",
    "cluster",
    "entrance",
]

BINARY_PATH = Path(__file__).resolve().parent / "cellular_linux"


# ============================================================
# 1. GENERATE INDIVIDUAL
# ============================================================

def generate_individual():
    """
    Generate one individual containing four random frequencies.
    Every frequency must be between 45.0 and 50.0.
    """

    return [
        round(random.uniform(MIN_FREQUENCY, MAX_FREQUENCY), 2)
        for _ in range(NUMBER_OF_GENES)
    ]


# ============================================================
# 2. GENERATE POPULATION
# ============================================================

def generate_population(population_size):
    """
    Generate the initial population.
    The population contains the requested number of individuals.
    """

    return [
        generate_individual()
        for _ in range(population_size)
    ]


# ============================================================
# 3. EVALUATE INDIVIDUAL
# ============================================================

def evaluate_individual(individual, cache):
    """
    Run cellular_linux with four frequencies.
    Extract the five reliability indices from its output.

    Cache previously evaluated individuals to avoid
    unnecessary calls to the executable.
    """

    if len(individual) != NUMBER_OF_GENES:
        raise ValueError("An individual must contain exactly four frequencies.")

    key = tuple(individual)

    if key in cache:
        return cache[key]

    if not BINARY_PATH.is_file():
        raise FileNotFoundError(
            f"Cellular binary not found: {BINARY_PATH}"
        )

    command = [
        str(BINARY_PATH),
        *[f"{frequency:.2f}" for frequency in individual],
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10,
            check=False,
        )
    except subprocess.TimeoutExpired as error:
        raise RuntimeError("Cellular evaluation timed out.") from error

    if result.returncode != 0:
        raise RuntimeError(
            f"Cellular execution failed: {result.stderr.strip()}"
        )

    output = result.stdout

    reliability = {}

    for location in LOCATION_NAMES:
        pattern = rf"\b{location}\s*:\s*([0-9]+(?:\.[0-9]+)?)"
        match = re.search(pattern, output, re.IGNORECASE)

        if not match:
            raise ValueError(
                f"Could not find reliability value for {location}."
            )

        reliability[location] = float(match.group(1))

    cache[key] = reliability

    return reliability


# ============================================================
# 4. CALCULATE FITNESS
# ============================================================

def calculate_fitness(reliability):
    """
    Calculate a balanced fitness score.

    Fitness = 50% average reliability
            + 50% minimum reliability
    """

    values = [
        reliability[location]
        for location in LOCATION_NAMES
    ]

    average = sum(values) / len(values)
    minimum = min(values)

    return (0.5 * average) + (0.5 * minimum)


# ============================================================
# 5. SELECTION
# ============================================================

def selection(ranked_population, tournament_size):
    """
    Select one parent using tournament selection.

    Random individuals compete, and the individual
    with the highest fitness wins.
    """

    contestants = random.sample(
        ranked_population,
        min(tournament_size, len(ranked_population)),
    )

    return max(
        contestants,
        key=lambda item: item[1],
    )[0]


# ============================================================
# 6. CROSSOVER
# ============================================================

def crossover(parent1, parent2):
    """
    Combine two parents using uniform crossover.

    Each gene is randomly inherited from either parent.
    """

    child = []

    for gene1, gene2 in zip(parent1, parent2):
        if random.random() < 0.5:
            child.append(gene1)
        else:
            child.append(gene2)

    return child


# ============================================================
# 7. MUTATION
# ============================================================

def mutation(individual, mutation_rate, mutation_strategy):
    """
    Mutate genes according to the selected strategy.

    gaussian:
        Add a small random change to a gene.

    random:
        Replace a gene with a completely new frequency.
    """

    mutated = individual.copy()

    for index in range(NUMBER_OF_GENES):

        if random.random() < mutation_rate:

            if mutation_strategy == "gaussian":

                change = random.gauss(0, 0.5)

                new_value = mutated[index] + change

            elif mutation_strategy == "random":

                new_value = random.uniform(
                    MIN_FREQUENCY,
                    MAX_FREQUENCY,
                )

            else:
                raise ValueError("Unknown mutation strategy.")

            new_value = max(
                MIN_FREQUENCY,
                min(MAX_FREQUENCY, new_value),
            )

            mutated[index] = round(new_value, 2)

    return mutated


# ============================================================
# 8. DISPLAY BEST INDIVIDUAL
# ============================================================

def display_best(generation, individual, fitness, reliability):

    print(f"\nGeneration {generation}")
    print("-" * 55)

    print("Best frequencies:")

    for index, frequency in enumerate(individual, start=1):
        print(f"  Antenna {index}: {frequency:.2f}")

    print(f"\nFitness: {fitness:.4f}")

    print("\nReliability indices:")

    for location in LOCATION_NAMES:
        print(
            f"  {location.capitalize():10}: "
            f"{reliability[location]:.3f}"
        )


# ============================================================
# 9. EVOLUTION
# ============================================================

def evolve(
    population,
    generations,
    mutation_rate,
    mutation_strategy,
    elite_size,
    tournament_size,
    cache,
):
    """
    Run the genetic algorithm for multiple generations.

    Preserve the population size and keep the best individuals
    using elitism.
    """

    population_size = len(population)

    global_best = None
    global_best_fitness = float("-inf")
    global_best_reliability = None

    for generation in range(1, generations + 1):

        ranked_population = []

        for individual in population:

            reliability = evaluate_individual(individual, cache)

            fitness = calculate_fitness(reliability)

            ranked_population.append(
                (individual, fitness, reliability)
            )

        ranked_population.sort(
            key=lambda item: item[1],
            reverse=True,
        )

        best_individual, best_fitness, best_reliability = (
            ranked_population[0]
        )

        if best_fitness > global_best_fitness:

            global_best = best_individual.copy()
            global_best_fitness = best_fitness
            global_best_reliability = best_reliability.copy()

        display_best(
            generation,
            best_individual,
            best_fitness,
            best_reliability,
        )

        if generation == generations:
            break

        # Preserve the best individuals.
        new_population = [
            individual.copy()
            for individual, fitness, reliability
            in ranked_population[:elite_size]
        ]

        # Generate new individuals until the population
        # reaches its original size.
        while len(new_population) < population_size:

            parent1 = selection(
                ranked_population,
                tournament_size,
            )

            parent2 = selection(
                ranked_population,
                tournament_size,
            )

            child = crossover(parent1, parent2)

            child = mutation(
                child,
                mutation_rate,
                mutation_strategy,
            )

            new_population.append(child)

        population = new_population

    print("\n" + "=" * 55)
    print("FINAL BEST SOLUTION")
    print("=" * 55)

    display_best(
        "Final",
        global_best,
        global_best_fitness,
        global_best_reliability,
    )

    return global_best, global_best_fitness


# ============================================================
# 10. MAIN
# ============================================================

def main():

    parser = argparse.ArgumentParser(
        description="Optimize antenna frequencies using Genetic Algorithms."
    )

    parser.add_argument(
        "--population-size",
        type=int,
        default=DEFAULT_POPULATION_SIZE,
        help="Number of individuals in each generation.",
    )

    parser.add_argument(
        "--generations",
        type=int,
        default=DEFAULT_GENERATIONS,
        help="Number of generations.",
    )

    parser.add_argument(
        "--mutation-rate",
        type=float,
        default=0.1,
        help="Probability of mutating each gene (0 to 1).",
    )

    parser.add_argument(
        "--mutation-strategy",
        choices=["gaussian", "random"],
        default="gaussian",
        help="Mutation strategy.",
    )

    parser.add_argument(
        "--elite-size",
        type=int,
        default=10,
        help="Number of best individuals preserved.",
    )

    parser.add_argument(
        "--tournament-size",
        type=int,
        default=5,
        help="Number of contestants in tournament selection.",
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Random seed for reproducible experiments.",
    )

    args = parser.parse_args()

    # Validate user parameters.
    if args.population_size < 2:
        parser.error("Population size must be at least 2.")

    if args.generations < 1:
        parser.error("Generations must be at least 1.")

    if not 0 <= args.mutation_rate <= 1:
        parser.error("Mutation rate must be between 0 and 1.")

    if not 1 <= args.elite_size < args.population_size:
        parser.error("Elite size must be at least 1 and smaller than population size.")

    if args.tournament_size < 1:
        parser.error("Tournament size must be at least 1.")

    if args.seed is not None:
        random.seed(args.seed)

    if not BINARY_PATH.is_file():
        parser.error(f"Missing executable: {BINARY_PATH}")

    if not BINARY_PATH.stat().st_mode & 0o111:
        parser.error("cellular_linux does not have execution permission.")

    print("=" * 55)
    print("CLASSIC AI & ML 03 - GENETIC ALGORITHMS")
    print("=" * 55)

    print(f"Population size : {args.population_size}")
    print(f"Generations     : {args.generations}")
    print(f"Mutation rate   : {args.mutation_rate}")
    print(f"Mutation method : {args.mutation_strategy}")
    print(f"Elite size      : {args.elite_size}")
    print(f"Tournament size : {args.tournament_size}")

    population = generate_population(args.population_size)

    cache = {}

    best_individual, best_fitness = evolve(
        population=population,
        generations=args.generations,
        mutation_rate=args.mutation_rate,
        mutation_strategy=args.mutation_strategy,
        elite_size=args.elite_size,
        tournament_size=args.tournament_size,
        cache=cache,
    )

    print("\nOptimization completed.")
    print(f"Unique evaluations: {len(cache)}")


if __name__ == "__main__":
    main()
