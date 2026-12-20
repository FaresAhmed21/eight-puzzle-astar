def manhattan_distance(state: State) -> int:
    """h(n): Manhattan distance heuristic used by A*."""
    total = 0
    for index, tile in enumerate(state):
        if tile:
            row, col = divmod(index, 3)
            goal_row, goal_col = GOAL_POSITIONS[tile]
            total += abs(row - goal_row) + abs(col - goal_col)
    return total


def inversion_count(state: State) -> int:
    values = [tile for tile in state if tile]
    return sum(1 for i, first in enumerate(values) for second in values[i + 1 :] if first > second)


def is_solvable(state: State) -> bool:
    """A 3x3 puzzle is solvable when its inversion parity matches the goal."""
    return inversion_count(state) % 2 == inversion_count(GOAL_STATE) % 2


def neighbors(state: State) -> Iterable[Tuple[State, str]]:
    """Generate every board reachable in one legal blank-tile move."""
    blank = state.index(0)
    row, col = divmod(blank, 3)

    for offset, move_name, allowed in [
        (-3, "Up", row > 0),
        (3, "Down", row < 2),
        (-1, "Left", col > 0),
        (1, "Right", col < 2),
    ]:
        if not allowed:
            continue
        swap = blank + offset
        new_state = list(state)
        new_state[blank], new_state[swap] = new_state[swap], new_state[blank]
        yield tuple(new_state), move_name


def reconstruct_path(came_from, state: State) -> Tuple[List[State], List[str]]:
    path = [state]
    moves: List[str] = []

    while True:
        previous_state, move_name = came_from[state]
        if previous_state is None:
            break
        moves.append(move_name)
        state = previous_state
        path.append(state)

    return list(reversed(path)), list(reversed(moves))


def solve_a_star(initial_state: State) -> SearchResult:
    """Solve the puzzle using only A* search."""
    if len(initial_state) != 9 or set(initial_state) != set(range(9)):
        raise ValueError("State must contain the numbers 0 through 8 exactly once.")
    if not is_solvable(initial_state):
        raise ValueError("This puzzle is not solvable from the selected configuration.")

    frontier = []
    heapq.heappush(frontier, (manhattan_distance(initial_state), 0, initial_state))

    came_from = {initial_state: (None, "")}
    best_cost = {initial_state: 0}
    expanded_nodes = 0
    max_frontier_size = 1

    while frontier:
        _, cost, state = heapq.heappop(frontier)
        if cost != best_cost[state]:
            continue

        if state == GOAL_STATE:
            path, moves = reconstruct_path(came_from, state)
            return SearchResult(path, moves, expanded_nodes, max_frontier_size)

        expanded_nodes += 1
        for next_state, move_name in neighbors(state):
            next_cost = cost + 1
            if next_cost >= best_cost.get(next_state, 10**9):
                continue

            best_cost[next_state] = next_cost
            came_from[next_state] = (state, move_name)
            priority = next_cost + manhattan_distance(next_state)  # f(n) = g(n) + h(n)
            heapq.heappush(frontier, (priority, next_cost, next_state))

        max_frontier_size = max(max_frontier_size, len(frontier))

    raise RuntimeError("No solution was found.")


def random_solvable_state(shuffle_moves: int = 60) -> State:
    """Create a random solvable board by making legal moves from the goal."""
    state = GOAL_STATE
    previous: Optional[State] = None

    for _ in range(shuffle_moves):
        choices = [next_state for next_state, _ in neighbors(state) if next_state != previous]
        previous = state
        state = random.choice(choices)

    return state
