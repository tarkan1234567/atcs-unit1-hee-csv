# Running and submitting

Requires Python 3.10 or newer; no external packages.

From this folder:
```
python test_warehouse.py
python warehouse.py warehouse_mazes/warehouse_01_multiple.txt all
python warehouse.py --experiments
```
The last command regenerates the CSV, including machine-dependent timings.

## GitHub workflow (not performed)
Create an issue titled `Adapt graph searches for multi-goal warehouse delivery` in your class repository. On the repository's default branch, create the feature branch:
```
git switch -c feature/warehouse-delivery
```
Copy the implementation, tests, and documentation into that repository. Make logical commits such as:
```
git add warehouse.py
git commit -m "Implement multi-goal DFS BFS and A-star"
git add test_warehouse.py test_evidence.txt
git commit -m "Test normal edge and failure maze cases"
git add experiment_results.csv engineering_report.md technical_defense_notes.md RUN_PROJECT.md
git commit -m "Record experiments and engineering recommendation"
git push -u origin feature/warehouse-delivery
```
If your class repository does not already contain the provided maze files, add them in the first commit. Review the changes and open a pull request titled `Unit 1 warehouse delivery — multi-goal navigation` linking the issue.

Suggested PR description:
- Implements multi-goal DFS, BFS, and A* with route reconstruction and failure handling.
- Adds six automated tests; all pass.
- Records 18 measured experiment results and recommends A* based on optimal routes and fewer processed nodes.

The uploaded ZIP had no existing Python implementations or Git metadata. This standalone version may need integration into your earlier code or class repository to satisfy the requirement to reuse existing algorithms.
