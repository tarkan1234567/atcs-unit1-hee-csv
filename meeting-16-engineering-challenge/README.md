# ATCS Unit 1 — Final Challenge: Autonomous Warehouse Delivery (Option A)

One trip: from S to ONE reachable O with minimum movement cost. Compare DFS, BFS and A*. Four-direction moves only, each costing one. Walls #; open cells .; start S; destinations O.

## Required work
1. Adapt all three existing algorithms to accept a set of goals (O).
2. DFS finds any reachable O; BFS and A* must find minimum-move routes.
3. A* heuristic is minimum Manhattan distance to any O.
4. Handle missing O and unreachable O gracefully.
5. Record path length, distinct nodes processed, and algorithm selection rationale.
6. Write at least six automated tests: two normal, two edge, two failure.
7. Submit engineering report, test evidence, and a technical-defense PR.

Do not assume the geometrically closest O has the shortest navigable path. If two goals tie for minimum path length, either is valid.

## Git workflow
Issue: Adapt graph searches for multi-goal warehouse delivery
Branch: feature/warehouse-delivery
PR: Unit 1 warehouse delivery — multi-goal navigation
