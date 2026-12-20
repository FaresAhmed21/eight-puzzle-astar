# 8-Puzzle with A*

An A* search solver for the 8-puzzle, written in Python for an Artificial Intelligence course project (2-person team).

## The problem

The 8-puzzle is a 3x3 board with tiles numbered 1 to 8 and one empty square. A move slides a tile adjacent to the empty square into it. The goal is a fixed tile arrangement. The board looks trivial and is not: a brute-force search over reachable states is far too slow for anything but the easiest starting positions, so the interesting part is choosing a search that reaches the goal without exploring the whole space.

Two facts shaped the design. First, not every arrangement can be reached from the goal. A 3x3 puzzle is solvable only when its inversion count has the same parity as the goal state's, so the solver checks that before searching. Second, an uninformed search wastes its time on states that are obviously far from the goal, so the search needs a heuristic.

## The approach

A* with the Manhattan distance heuristic:

```
f(n) = g(n) + h(n)
```

`g(n)` is the number of moves made so far and `h(n)` is the sum, over all tiles, of the row and column distance each tile still has to travel to its goal position.

The search:

1. Push the start state onto a priority queue keyed by `f(n)`.
2. Pop the state with the lowest `f(n)`.
3. If it is the goal, reconstruct the path and stop.
4. Otherwise expand its legal neighbours (up, down, left, right, bounded by the board edges), record the move that produced each one, and push any neighbour that improves on the best cost already seen for that state.

Two bookkeeping details keep it efficient: a `best_cost` map so a state reached by a cheaper path replaces the queued copy, and a `came_from` map so the winning path can be walked back into a list of moves at the end. The solver also tracks how many nodes it expanded and how large the frontier grew, which is what makes the search measurable.

A small generator produces random start states by taking legal moves away from the goal, so any generated board is guaranteed solvable.

## What it produces

Given a start state, the solver returns the sequence of board positions from start to goal, the list of moves (`Up`, `Down`, `Left`, `Right`), the number of expanded nodes and the peak frontier size.

## Result

On every solvable board it was run against, the solver returned a correct and shortest solution; easy boards resolve almost instantly, while harder boards take noticeably more time and memory as the frontier grows. The limitations are the usual ones for A*: memory use climbs with the difficulty of the start state, and unsolvable boards have to be rejected up front rather than searched.

## Note

This repository documents the project; the Python source is not published here. The report it is based on includes the core functions (heuristic, solvability check, neighbour generation, the A* loop and path reconstruction).
