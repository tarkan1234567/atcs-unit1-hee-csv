# Warehouse Delivery Engineering Report

## Requirements and assumptions
The warehouse robot starts at exactly one S and must deliver one package to one reachable O in the fewest moves. Each move costs one, and the robot can move up, right, down, or left. Walls (#) cannot be crossed. If no goal exists or none is reachable, the program returns a Result with path=None and moves=None. Ties between optimal goals are allowed. Coordinates are zero-based.

The supplied ZIP contains maze files and templates, not previous implementations. The three searches were implemented as standalone Python functions with a common interface.

## Algorithm design: DFS, BFS, A*
DFS uses a stack. It explores branches before returning to other options. It records parents when discovering cells to prevent revisits and stops at the first goal removed from the stack. It finds a valid route when one exists, but may miss a shorter route.

BFS uses a FIFO queue. It visits cells in order of distance from the start. Because each move costs one, the first goal removed from the queue is at minimum distance from S.

A* uses a min-heap priority queue ordered by f(n)=g(n)+h(n). g(n) is the shortest known distance from S. h(n) is the minimum Manhattan distance to any goal. The algorithm updates a cell's cost and parent when a cheaper path is discovered. Stale entries are ignored. It stops when a goal is removed from the heap, not when one is first discovered.

All three reconstruct routes using parent dictionaries and display the route using asterisks without replacing S, O, or walls.

## Multi-goal Manhattan heuristic derivation
For current position (r,c) and goal (rg,cg), at least |r-rg| vertical moves and |c-cg| horizontal moves are needed. Therefore:

h(n) = min(|r-rg| + |c-cg| for every goal)

The heuristic is admissible because obstacles can only increase the distance to a goal. It is consistent because moving one cell changes the Manhattan distance to any goal by at most one, and taking the minimum preserves that property. Thus h(n) <= 1 + h(neighbor), and h(goal)=0. With a consistent heuristic and unit move costs, A* can close a node when it is popped and the first goal popped is optimal.

In maze 06, S=(10,4). O=(10,8) has Manhattan distance 4, but a wall blocks the direct route. The goal at (2,4) has Manhattan distance 8 and is reached in eight moves. Choosing a goal based on its initial Manhattan distance would be incorrect.

## Acceptance criteria and tests
Six tests use Python assert statements and check all three algorithms. Successful routes must start at S, end at a goal, avoid walls, take only adjacent steps, and stop at their first goal. BFS and A* must match the expected minimum move counts.

| Category | Maze | Expected optimal moves | Result |
|---|---|---:|---|
| Normal | 01 multiple | 16 | PASS |
| Normal | 06 detour | 8 | PASS |
| Edge | 02 adjacent | 1 | PASS |
| Edge | 03 blocked goal | 18 | PASS |
| Failure | 04 unreachable | None | PASS |
| Failure | 05 no goals | None | PASS |

All six passed. See test_evidence.txt and test_warehouse.py.

## Experiment results (see experiment_results.csv)
The same six 20x20 mazes and neighbor order were used for each algorithm. Each row's runtime is the average of 100 searches, excluding file reading, route display, and CSV writing. Nodes processed counts distinct cells removed for processing, including a successful destination. Maximum frontier size counts queued entries (including stale heap entries for A*).

| Maze | DFS moves / nodes | BFS moves / nodes | A* moves / nodes |
|---|---:|---:|---:|
| 01 multiple | 24 / 30 | 16 / 137 | 16 / 41 |
| 02 adjacent | 29 / 32 | 1 / 3 | 1 / 2 |
| 03 blocked goal | 51 / 62 | 18 / 160 | 18 / 85 |
| 04 unreachable | N/A / 156 | N/A / 156 | N/A / 156 |
| 05 no goals | N/A / 0 | N/A / 0 | N/A / 0 |
| 06 detour | 8 / 9 | 8 / 69 | 8 / 20 |

For the four solvable mazes, BFS and A* both use 43 moves total; DFS uses 112. BFS processes 369 distinct nodes summed across those runs, while A* processes 148, a reduction of 59.9%. DFS processes 133, but fails the minimum-move requirement on three mazes.

## Engineering decision and supporting evidence
I recommend A* for the warehouse robot because the main requirement is to minimize movement. A* matches BFS on all four solvable mazes and processes fewer nodes in every one. For example, maze 01 requires 16 moves for both BFS and A*, but A* processes 41 nodes instead of 137. DFS processes only 30 nodes there but takes 24 moves, which is unacceptable when the shortest path is required.

A* is not automatically faster in elapsed time. The runtime column shows heap operations and repeated heuristic calculations can outweigh the savings in explored nodes on small grids. For these small mazes BFS is also a strong choice if simpler code and low computational overhead matter more. Both satisfy optimality; A* is preferred here for search efficiency, not a demonstrated universal runtime advantage.

## Complexity and limitations
Let V be the number of traversable cells, E the number of connections, and K the number of goals. In a four-neighbor grid E=O(V).

DFS and BFS use O(V+E) time and O(V) space. A* uses O((V+E) log(V+E) + (V+E)K) time with the heap and direct scanning of goals for each heuristic calculation. On this grid that simplifies to O(V log V + VK). A* uses O(V+E) space, or O(V) on the grid, including heap entries.

Only six small static grids were tested. Movement costs are uniform and obstacles are known. A* processes all 156 reachable nodes on the unreachable maze because no goal can be reached. Manhattan distance ignores walls, and A* may need more frontier memory than BFS. Future work should test larger mazes, varying wall densities and goal counts, repeated timing runs, and more memory measurements.

## Reflection questions
1. DFS may find a longer route than BFS because it explores a branch without comparing every shorter alternative. BFS explores by increasing distance from S.
2. Manhattan distance ignores obstacles, so the geometrically nearest destination may require a long detour.
3. A* matches BFS and the expected minimum move count on each solvable supplied maze. The consistent, admissible heuristic also establishes optimality beyond those tests under the stated assumptions.
4. A* uses the same 43 total moves as BFS on the four solvable mazes while processing 148 rather than 369 nodes. This supports recommending it for search efficiency, while the timing measurements show BFS may be faster on some small grids.
