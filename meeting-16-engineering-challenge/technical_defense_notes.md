# Technical Defense (4–5 minutes)

## Requirements (40 seconds)
The robot starts at S and delivers to exactly one reachable O. Walls are blocked and each up/right/down/left move costs one. DFS only needs a valid route, but BFS and A* need the shortest route. Missing goals and unreachable goals must return no route.

## Demonstration (60 seconds)
Run:
```
python warehouse.py warehouse_mazes/warehouse_06_detour.txt all
```
Explain that the Manhattan-nearest goal is four cells away geometrically, but a wall blocks that route. The other goal is eight moves away and is the optimal destination. Show the asterisks on the displayed maze; S and O are preserved.

## Algorithm design and heuristic (60 seconds)
DFS uses a stack. BFS uses a queue and processes cells in increasing distance, guaranteeing optimality. A* uses a priority queue and prioritizes g+h, where g is moves taken and h is the minimum Manhattan distance over all goals. Manhattan distance ignores walls, so it cannot overestimate the shortest remaining route. It changes by at most one per step, so the heuristic is consistent.

## Test and experimental evidence (60 seconds)
Run `python test_warehouse.py`. Explain the two normal, two edge, and two failure cases. All six pass. In maze 01, DFS needs 24 moves, BFS and A* need 16. BFS processes 137 nodes, A* 41. Across solvable mazes A* and BFS both use 43 moves, but A* processes 148 versus 369 nodes.

## Recommendation and limitations (40 seconds)
Recommend A* because it guarantees minimum moves while exploring fewer nodes in the solvable tests. Its heuristic and heap have overhead, so BFS can be faster on small maps. Our tests use static 20x20 maps; future testing should include larger maps, more goals, and additional timing runs.
