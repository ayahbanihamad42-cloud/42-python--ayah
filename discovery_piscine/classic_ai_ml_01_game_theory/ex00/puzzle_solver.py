
import random
import sys


GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def print_puzzle(state):
    """Display the puzzle as a 3x3 grid."""
    for i in range(0, 9, 3):
        print(*state[i:i + 3])


def is_solvable(state):
    """Check if the 8-puzzle can be solved."""
    numbers = [n for n in state if n != 0]

    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


def get_neighbors(state):
    """Generate all valid states after moving the empty tile."""
    zero_index = state.index(0)
    row, col = divmod(zero_index, 3)

    possible_moves = []

    if row > 0:
        possible_moves.append(zero_index - 3)

    if row < 2:
        possible_moves.append(zero_index + 3)

    if col > 0:
        possible_moves.append(zero_index - 1)

    if col < 2:
        possible_moves.append(zero_index + 1)

    neighbors = []

    for move in possible_moves:
        new_state = list(state)

        new_state[zero_index], new_state[move] = (
            new_state[move],
            new_state[zero_index]
        )

        neighbors.append(tuple(new_state))

    return neighbors


def generate_puzzle():
    """Generate a random solvable puzzle using legal moves."""
    state = list(GOAL_STATE)

    for _ in range(random.randint(15, 25)):
        neighbors = get_neighbors(tuple(state))
        state = list(random.choice(neighbors))

    return tuple(state)

def manhattan_distance(state):
    """Calculate the total Manhattan distance from the goal."""
    distance = 0

    for index, number in enumerate(state):
        if number == 0:
            continue

        goal_index = number - 1

        current_row, current_col = divmod(index, 3)
        goal_row, goal_col = divmod(goal_index, 3)

        distance += (
            abs(current_row - goal_row)
            + abs(current_col - goal_col)
        )

    return distance

def solve_puzzle(initial_state):
    """Find the first solution using heuristic-guided DFS."""
    stack = [initial_state]
    visited = {initial_state}
    parent = {initial_state: None}

    while stack:
        current_state = stack.pop()

        if current_state == GOAL_STATE:
            path = []
            state = current_state

            while state is not None:
                path.append(state)
                state = parent[state]

            return list(reversed(path))

        neighbors = get_neighbors(current_state)

        neighbors.sort(
            key=manhattan_distance,
            reverse=True
        )

        for neighbor in neighbors:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current_state
                stack.append(neighbor)

    return None

def parse_initial_state(arguments):
    """Read an optional initial state from command-line arguments."""
    if len(arguments) == 1:
        return generate_puzzle()

    if len(arguments) != 10:
        raise ValueError(
            "Usage: python3 puzzle_solver.py "
            "[9 numbers separated by spaces]"
        )

    try:
        state = tuple(int(number) for number in arguments[1:])
    except ValueError:
        raise ValueError("All puzzle values must be integers.")

    if sorted(state) != list(range(9)):
        raise ValueError(
            "The puzzle must contain each number from 0 to 8 exactly once."
        )

    return state


def main():
    try:
        initial_state = parse_initial_state(sys.argv)

        print("Initial state of the puzzle:")
        print_puzzle(initial_state)

        print("\nSolving the puzzle...")

        if not is_solvable(initial_state):
            print("\nPuzzle is unsolvable!")
            return

        solution = solve_puzzle(initial_state)

        if solution is None:
            print("\nPuzzle is unsolvable!")
            return

        steps = len(solution) - 1

        print(f"\nSolution found in {steps} steps.")

        for step, state in enumerate(solution[1:], start=1):
            print(f"\nStep {step}:")
            print_puzzle(state)

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
