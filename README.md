# 8-Puzzle with A*

An A* search solver for the 8-puzzle, written in Python for an Artificial Intelligence course project (2-person team). The centre of the project is the search module in `eight_puzzle.py`.

## What it is

The 8-puzzle is a 3x3 board with tiles numbered 1 to 8 and one empty square. A move slides a tile adjacent to the empty square into it, and the goal is a fixed tile arrangement. The board looks trivial and is not: a brute-force search over reachable states is far too slow for anything but the easiest starting positions, so the whole problem is choosing a search that reaches the goal without exploring the space.

## The search core

`eight_puzzle.py` holds the part that matters: the A* loop and the pieces it needs.

**The priority queue.** States go into a heap keyed by `f(n) = g(n) + h(n)`. `g(n)` is the number of moves made so far and `h(n)` is the heuristic estimate of what is left. The loop pops the lowest `f(n)`, and when that state is the goal it stops and reconstructs the path. Two dictionaries keep it honest: `best_cost` holds the cheapest known cost for each state, so a state reached again by a longer path is skipped (`if cost != best_cost[state]: continue`) and a neighbour only enters the queue when it improves on the best cost already seen; `came_from` records the state a position came from and the move that produced it, which is what makes the final move list possible.

**The heuristic: Manhattan distance.** For each tile, `manhattan_distance` adds the number of rows plus the number of columns it still has to travel to reach its goal square. It is admissible, which is what makes the result optimal: no single move can reduce a tile's Manhattan distance by more than one, so the sum can never overestimate the true number of moves remaining. Because it never overestimates, A* never rules out a path that could still be the shortest one. It is also cheap to compute and much sharper than counting misplaced tiles, which ignores how far each tile actually is.

**The solvability check.** Half of all arrangements cannot be reached from the goal. `inversion_count` counts pairs of tiles that appear in the wrong order relative to each other; `is_solvable` compares that count's parity with the goal state's parity and rejects the board before any search starts. `solve_a_star` validates the input as well: the state has to contain the numbers 0 through 8 exactly once, or it raises.

**Neighbour generation.** `neighbors` finds the blank, works out its row and column, and yields each legal move - up, down, left, right - with the board that results and the move's name, skipping directions that would run off the edge. Each neighbour is a new tuple, so states stay hashable for the cost and path maps.

**Path reconstruction.** When the goal is popped, `reconstruct_path` walks `came_from` backwards to the start, collecting the moves on the way, and returns both the board sequence and the move list in the right order.

**The metrics.** The search counts `expanded_nodes` - how many states it actually pulled apart - and tracks `max_frontier_size`, the largest the queue ever grew. Those two numbers are what make different starting positions comparable: they say how much work the heuristic saved and how much memory the search needed at its worst.

**Random start states.** `random_solvable_state` produces a board by applying legal moves away from the goal, so anything it generates is solvable by construction.

## Tech

Python 3, standard library only: `heapq` for the priority queue and `random` for the state generator.

## Files

```
eight_puzzle.py                     The A* search core: Manhattan heuristic, inversion-parity solvability check, neighbour generation, path reconstruction, the search loop and the metrics
docs/eight-puzzle-AI-report.docx    Project report
```

`eight_puzzle.py` is the search core exactly as it was written for the project. It starts after the definitions it depends on: the imports, the `State` type, `GOAL_STATE`, `GOAL_POSITIONS` and the `SearchResult` result type, plus the main/UI entry point, are not in the file yet and will be added when they arrive.

## How to run it

Once the missing top-of-file definitions and the entry point are in place:

```
python3 eight_puzzle.py
```

`solve_a_star(state)` takes a 9-element tuple and returns a `SearchResult` with the path, the moves, the expanded-node count and the peak frontier size; `random_solvable_state()` produces a start position to hand it.

## Result

On every solvable board it was run against, the solver returned a correct and shortest solution. Easy boards resolve almost instantly; harder boards take noticeably more time and memory as the frontier grows, which the expanded-node and frontier numbers show directly. The limitations are the usual ones for A*: memory use climbs with the difficulty of the start state, and unsolvable boards have to be rejected up front rather than searched.

## Status

Coursework from an Artificial Intelligence course, a team project of 2 members.
