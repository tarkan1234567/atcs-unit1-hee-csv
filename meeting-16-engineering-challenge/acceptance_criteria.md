# Acceptance Criteria
- Exactly one S in each valid maze; zero or more O (zero O is a handled failure case).
- Movement only U/R/D/L; walls impassable; cost 1 per move.
- Each successful route starts at S and ends at one O; consecutive coordinates differ by Manhattan distance 1.
- DFS finds a valid route if any exists; BFS and A* find a minimum-move route.
- Missing or unreachable destinations return an explicit no-route result.
- BFS and A* agree on optimal move count for each solvable test maze.
- Six automated tests: >=2 normal, >=2 edge, >=2 failure.
