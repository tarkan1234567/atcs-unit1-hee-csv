# ATCS Unit 1 — 20 × 20 Warehouse Delivery Mazes

These six files replace the small warehouse examples in the **Option A, Meeting 16–17** challenge. Every maze has exactly 20 rows and 20 columns. Coordinates use zero-based `(row, column)` indexing.

Legend: `S` = one start; `O` = delivery location (zero or more for failure testing); `.` = open; `#` = wall. Only up/right/down/left moves; cost 1 per move. Each run delivers to **one** reachable `O`.

| File | Intended test |
|---|---|
| `warehouse_01_multiple.txt` | Several reachable delivery locations; choose a minimum-move goal |
| `warehouse_02_adjacent.txt` | An `O` immediately next to `S`; optimal path is one move |
| `warehouse_03_blocked_goal.txt` | One isolated `O`, others reachable; do not fail prematurely |
| `warehouse_04_unreachable.txt` | Goals exist but all are unreachable |
| `warehouse_05_no_goals.txt` | No `O` cells; handle gracefully |
| `warehouse_06_detour.txt` | Manhattan-nearest goal requires a detour; actual shortest-path goal differs |

For student distribution, upload only the six `.txt` maze files and this README. Keep `INSTRUCTOR_EXPECTED_RESULTS.csv` private as a grading reference.

## Automated test expectations
- DFS may return any valid reachable `O`; it need not be optimal.
- BFS and A* must return a valid route of minimum length to **any** reachable `O`.
- The route length in moves is `len(path) - 1`.
- For unreachable goals or no goals, return a documented failure result (e.g., `None`) without hanging.
- A* heuristic: minimum Manhattan distance to any goal, using `h(n) = min(|r-rg| + |c-cg|)`.
- A* and BFS should agree on minimum path length; ties between equally near destinations are acceptable.
