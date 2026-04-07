def is_safe(report):
    diffs = [report[i + 1] - report[i] for i in range(len(report) - 1)]

    # Must be all increasing or all decreasing
    all_increasing = all(1 <= d <= 3 for d in diffs)
    all_decreasing = all(-3 <= d <= -1 for d in diffs)

    return all_increasing or all_decreasing


def count_safe_reports(puzzle_input: str) -> int:
    reports = [
        list(map(int, line.split()))
        for line in puzzle_input.strip().splitlines()
        if line.strip()
    ]
    return sum(is_safe(report) for report in reports)


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        puzzle_input = f.read()

    print(count_safe_reports(puzzle_input))