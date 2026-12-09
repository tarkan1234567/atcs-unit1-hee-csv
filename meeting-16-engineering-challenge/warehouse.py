"""Multi-goal warehouse search. Run: python warehouse.py <maze> [DFS|BFS|A*|all]"""
from collections import deque
from dataclasses import dataclass
from heapq import heappush, heappop
from itertools import count
from pathlib import Path
import argparse
import csv
import time

DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]


@dataclass
class Result:
    path: list | None
    nodes_processed: int
    max_to_explore: int

    @property
    def moves(self):
        return None if self.path is None else len(self.path) - 1


def read_maze(filename):
    grid = Path(filename).read_text().splitlines()
    if not grid or not grid[0] or any(len(row) != len(grid[0]) for row in grid):
        raise ValueError("Maze must be a nonempty rectangle")
    if any(cell not in "SO.#" for row in grid for cell in row):
        raise ValueError("Unknown maze symbol")
    starts = [(r, c) for r, row in enumerate(grid)
              for c, cell in enumerate(row) if cell == "S"]
    goals = {(r, c) for r, row in enumerate(grid)
             for c, cell in enumerate(row) if cell == "O"}
    if len(starts) != 1:
        raise ValueError("Maze must contain exactly one S")
    return grid, starts[0], goals


def neighbors(grid, cell):
    r, c = cell
    for dr, dc in DIRECTIONS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            if grid[nr][nc] != "#":
                yield (nr, nc)


def reconstruct(parents, goal):
    path = []
    while goal is not None:
        path.append(goal)
        goal = parents[goal]
    return path[::-1]


def dfs(grid, start, goals):
    if not goals:
        return Result(None, 0, 0)
    stack = [start]
    parents = {start: None}
    processed = 0
    peak = 1
    while stack:
        current = stack.pop()
        processed += 1
        if current in goals:
            return Result(reconstruct(parents, current), processed, peak)
        # Reverse insertion so the stack visits up/right/down/left first.
        for nxt in reversed(list(neighbors(grid, current))):
            if nxt not in parents:
                parents[nxt] = current
                stack.append(nxt)
        peak = max(peak, len(stack))
    return Result(None, processed, peak)


def bfs(grid, start, goals):
    if not goals:
        return Result(None, 0, 0)
    queue = deque([start])
    parents = {start: None}
    processed = 0
    peak = 1
    while queue:
        current = queue.popleft()
        processed += 1
        if current in goals:
            return Result(reconstruct(parents, current), processed, peak)
        for nxt in neighbors(grid, current):
            if nxt not in parents:
                parents[nxt] = current
                queue.append(nxt)
        peak = max(peak, len(queue))
    return Result(None, processed, peak)


def heuristic(cell, goals):
    r, c = cell
    return min(abs(r - gr) + abs(c - gc) for gr, gc in goals)


def astar(grid, start, goals):
    if not goals:
        return Result(None, 0, 0)
    order = count()
    heap = [(heuristic(start, goals), next(order), 0, start)]
    parents = {start: None}
    costs = {start: 0}
    processed = set()
    peak = 1
    while heap:
        _, _, g, current = heappop(heap)
        # Ignore obsolete heap entries.
        if g != costs[current] or current in processed:
            continue
        processed.add(current)
        if current in goals:
            return Result(reconstruct(parents, current), len(processed), peak)
        for nxt in neighbors(grid, current):
            new_g = g + 1
            if new_g < costs.get(nxt, float("inf")):
                costs[nxt] = new_g
                parents[nxt] = current
                f = new_g + heuristic(nxt, goals)
                heappush(heap, (f, next(order), new_g, nxt))
        peak = max(peak, len(heap))
    return Result(None, len(processed), peak)


ALGORITHMS = {"DFS": dfs, "BFS": bfs, "A*": astar}


def display_route(grid, path):
    display = [list(row) for row in grid]
    for r, c in path or []:
        if display[r][c] == ".":
            display[r][c] = "*"
    return "\n".join("".join(row) for row in display)


def run_experiments(directory, output):
    fields = ["maze", "algorithm", "destination", "found", "moves",
              "nodes_processed", "max_to_explore", "runtime_ms", "notes"]
    with open(output, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for maze in sorted(Path(directory).glob("warehouse_*.txt")):
            grid, start, goals = read_maze(maze)
            for name, search in ALGORITHMS.items():
                # Average 100 runs to reduce timer noise.
                before = time.perf_counter()
                for _ in range(100):
                    result = search(grid, start, goals)
                ms = (time.perf_counter() - before) * 1000 / 100
                writer.writerow({
                    "maze": maze.name, "algorithm": name,
                    "destination": result.path[-1] if result.path else "",
                    "found": result.path is not None,
                    "moves": result.moves,
                    "nodes_processed": result.nodes_processed,
                    "max_to_explore": result.max_to_explore,
                    "runtime_ms": f"{ms:.4f}",
                    "notes": ("Route found" if result.path else
                              "No goals" if not goals else "No reachable goal")
                })


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("maze", nargs="?")
    parser.add_argument("algorithm", nargs="?", default="all",
                        choices=["DFS", "BFS", "A*", "all"])
    parser.add_argument("--experiments", action="store_true")
    args = parser.parse_args()
    folder = Path(__file__).resolve().parent
    if args.experiments:
        run_experiments(folder / "warehouse_mazes",
                        folder / "experiment_results.csv")
        print("Wrote experiment_results.csv")
    elif args.maze:
        grid, start, goals = read_maze(args.maze)
        names = ALGORITHMS if args.algorithm == "all" else [args.algorithm]
        for name in names:
            result = ALGORITHMS[name](grid, start, goals)
            print(f"{name}: moves={result.moves}, nodes={result.nodes_processed}, "
                  f"peak frontier={result.max_to_explore}")
            if result.path:
                print("Destination:", result.path[-1])
                print(display_route(grid, result.path))
            else:
                print("No route")
    else:
        parser.error("Provide a maze or --experiments")
