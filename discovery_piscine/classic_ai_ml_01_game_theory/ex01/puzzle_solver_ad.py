import random
import sys
from collections import deque


GOAL_STATE = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def print_puzzle(state):
    """Display the puzzle as a 3x3 grid."""
    for i in range(0, 9, 3):
        print(*state[i:i + 3])


def is_solvable(state):
    """Check if the puzzle is solvable using inversion parity."""
    numbers = [n for n in state if n != 0]
    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


def get_neighbors(state):
    """Generate all valid neighboring states."""
    zero_index = state.index(0)
    row, col = divmod(zero_index, 3)

    possible_moves = []

    if col > 0:
        possible_moves.append(zero_index - 1)

    if row > 0:
        possible_moves.append(zero_index - 3)

    if row < 2:
        possible_moves.append(zero_index + 3)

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


def manhattan_distance(state):
    """Calculate the Manhattan distance from the goal state."""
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


def generate_puzzle():
    """Generate a random solvable puzzle using legal moves."""
    state = list(GOAL_STATE)

    for _ in range(random.randint(15, 25)):
        neighbors = get_neighbors(tuple(state))
        state = list(random.choice(neighbors))

    return tuple(state)


def build_path(state, parents):
    """Reconstruct a path using the parent dictionary."""
    path = []

    while state is not None:
        path.append(state)
        state = parents[state]

    return path[::-1]


def find_first_solution(initial_state):
    """Find a first solution using DFS guided by Manhattan distance."""
    initial_distance = manhattan_distance(initial_state)

    max_cost = initial_distance + 8

    stack = [initial_state]
    depths = {initial_state: 0}
    parents = {initial_state: None}

    while stack:
        current_state = stack.pop()
        current_depth = depths[current_state]

        if current_state == GOAL_STATE:
            return build_path(current_state, parents)

        for neighbor in get_neighbors(current_state):
            new_depth = current_depth + 1

            estimated_cost = (
                new_depth + manhattan_distance(neighbor)
            )

            if estimated_cost > max_cost:
                continue

            if (
                neighbor not in depths
                or new_depth < depths[neighbor]
            ):
                depths[neighbor] = new_depth
                parents[neighbor] = current_state
                stack.append(neighbor)

    return None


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
        if state == initial_state:
            return [[initial_state]]

        paths = []

        for parent in parents[state]:
            for path in build_paths(parent):
                paths.append(path + [state])

        return paths

    return build_paths(GOAL_STATE)


def parse_initial_state(arguments):
    """Read an initial state or generate a random puzzle."""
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

        print("\nSolving the puzzle...")

        if not is_solvable(initial_state):
            print("\nPuzzle is unsolvable!")
            return

        first_path = find_first_solution(initial_state)

        if first_path is None:
            print("\nPuzzle is unsolvable!")
            return

        first_moves = len(first_path) - 1
        print(f"Solving in {first_moves} moves")

        shortest_paths = find_shortest_paths(initial_state)

        if not shortest_paths:
            print("\nPuzzle is unsolvable!")
            return

        shortest_path = shortest_paths[0]
        shortest_moves = len(shortest_path) - 1

        if shortest_moves != first_moves:
            print(f"Solving in {shortest_moves} moves")

        print(f"Shortest path found: {shortest_moves} moves")

        for step, state in enumerate(shortest_path[1:], start=1):
            print(f"\nStep {step}:")
            print_puzzle(state)

    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
