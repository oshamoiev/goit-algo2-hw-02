from typing import List, Dict
from dataclasses import dataclass
from collections import deque


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


@dataclass
class Batch:
    count: int
    max_print_time: int
    volume: float


def optimize_printing(print_jobs: List[PrintJob], constraints: PrinterConstraints) -> Dict:
    print_order = []
    total_time = 0

    sorted_jobs = deque(sorted(print_jobs, key=lambda job: job.priority))

    while sorted_jobs:
        batch = Batch(0, 0, 0)

        while sorted_jobs:
            next_job = sorted_jobs[0]

            if next_job.volume > constraints.max_volume:
                sorted_jobs.popleft()
                continue

            if (batch.volume + next_job.volume <= constraints.max_volume) and (batch.count + 1 <= constraints.max_items):
                batch.count += 1
                batch.volume += next_job.volume
                batch.max_print_time = max(batch.max_print_time, next_job.print_time)
                print_order.append(next_job.id)
                sorted_jobs.popleft()
            else:
                break

        total_time += batch.max_print_time

    return {
        "print_order": print_order,
        "total_time": total_time
    }


def test_printing_optimization():
    test1_jobs = [
        PrintJob("M1", 100, 1, 120),
        PrintJob("M2", 150, 1, 90),
        PrintJob("M3", 120, 1, 150)
    ]

    test2_jobs = [
        PrintJob("M1", 100, 2, 120),
        PrintJob("M2", 150, 1, 90),
        PrintJob("M3", 120, 3, 150)
    ]

    test3_jobs = [
        PrintJob("M1", 250, 1, 180),
        PrintJob("M2", 200, 1, 150),
        PrintJob("M3", 180, 2, 120)
    ]

    constraints = PrinterConstraints(300, 2)

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")


if __name__ == "__main__":
    test_printing_optimization()
