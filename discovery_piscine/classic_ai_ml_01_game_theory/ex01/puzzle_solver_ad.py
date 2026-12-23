import random
import sys
from collections import deque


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


def find_shortest_paths(initial_state):
    """Find all shortest solutions using Breadth First Search."""
    queue = deque([initial_state])

    distances = {initial_state: 0}
    parents = {initial_state: []}

    shortest_distance = None

    while queue:
        current_state = queue.popleft()
        current_distance = distances[current_state]

        if shortest_distance is not None:
            if current_distance >= shortest_distance:
                continue

        for neighbor in get_neighbors(current_state):
            new_distance = current_distance + 1

            if neighbor not in distances:
                distances[neighbor] = new_distance
                parents[neighbor] = [current_state]
                queue.append(neighbor)

                if neighbor == GOAL_STATE:
                    shortest_distance = new_distance

            elif distances[neighbor] == new_distance:
                parents[neighbor].append(current_state)

    if shortest_distance is None:
        return []

    def build_paths(state):
        """Reconstruct all shortest paths from the parent states."""
        if state == initial_state:
            return [[initial_state]]

        paths = []

        for parent in parents[state]:
            for path in build_paths(parent):
                paths.append(path + [state])

        return paths

    return build_paths(GOAL_STATE)


def parse_initial_state(arguments):
    """Read an optional initial state from command-line arguments."""
    if len(arguments) == 1:
        return generate_puzzle()

    if len(arguments) != 10:
        raise ValueError(
            "Usage: python3 puzzle_solver_ad.py "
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

        print("\nExploring possible paths...")

        if not is_solvable(initial_state):
            print("\nPuzzle is unsolvable!")
            return

        shortest_paths = find_shortest_paths(initial_state)

        if not shortest_paths:
            print("\nPuzzle is unsolvable!")
            return

        for path in shortest_paths:
            moves = len(path) - 1
            print(f"Solving in {moves} moves.")

        shortest_path = shortest_paths[0]
        shortest_moves = len(shortest_path) - 1

        print(f"\nShortest path found: {shortest_moves} moves.")

        for step, state in enumerate(shortest_path[1:], start=1):
            print(f"\nStep {step}:")
            print_puzzle(state)

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
