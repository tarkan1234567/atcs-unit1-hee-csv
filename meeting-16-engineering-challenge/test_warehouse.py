"""Six automated maze tests. Run: python test_warehouse.py"""
from pathlib import Path
from warehouse import ALGORITHMS, read_maze, display_route, neighbors

FOLDER = Path(__file__).resolve().parent / "warehouse_mazes"


def check_case(filename, expected_moves):
    grid, start, goals = read_maze(FOLDER / filename)
    results = {name: search(grid, start, goals)
               for name, search in ALGORITHMS.items()}
    for result in results.values():
        if expected_moves is None:
            assert result.path is None
            assert result.moves is None
        else:
            path = result.path
            assert path is not None
            assert path[0] == start and path[-1] in goals
            assert not any(cell in goals for cell in path[:-1])
            assert len(set(path)) == len(path)
            assert all(b in neighbors(grid, a) for a, b in zip(path, path[1:]))
            assert result.moves == len(path) - 1
            assert result.moves >= expected_moves
            shown = display_route(grid, path).splitlines()
            for r, row in enumerate(grid):
                for c, cell in enumerate(row):
                    if cell in "SO#":
                        assert shown[r][c] == cell
        assert 0 <= result.nodes_processed <= sum(
            cell != "#" for row in grid for cell in row)
    assert results["BFS"].moves == results["A*"].moves == expected_moves
    return results


def test_multiple():
    check_case("warehouse_01_multiple.txt", 16)


def test_detour():
    results = check_case("warehouse_06_detour.txt", 8)
    assert results["BFS"].path[-1] == (2, 4)
    assert results["A*"].path[-1] == (2, 4)


def test_adjacent():
    check_case("warehouse_02_adjacent.txt", 1)


def test_blocked_goal():
    results = check_case("warehouse_03_blocked_goal.txt", 18)
    assert all(result.path[-1] != (10, 10) for result in results.values())


def test_unreachable():
    check_case("warehouse_04_unreachable.txt", None)


def test_no_goals():
    results = check_case("warehouse_05_no_goals.txt", None)
    assert all(result.nodes_processed == 0 for result in results.values())

def test_equal_distance():
    grid = ["O.S.O"]
    start = (0, 2)
    goals = {(0, 0), (0, 4)}

    for search in ALGORITHMS.values():
        result = search(grid, start, goals)
        assert result.path[0] == start
        assert result.path[-1] in goals
        assert result.moves == 2

if __name__ == "__main__":
    cases = [
        ("Normal: multiple goals", test_multiple),
        ("Normal: detour", test_detour),
        ("Edge: adjacent goal", test_adjacent),
        ("Edge: blocked goal", test_blocked_goal),
        ("Failure: unreachable goals", test_unreachable),
        ("Failure: no goals", test_no_goals),
        ("Edge: equal-distance goals", test_equal_distance),
    ]
    for name, test in cases:
        test()
        print("PASS:", name)
    print(f"{len(cases)}/{len(cases)} tests passed (all three algorithms checked).")
