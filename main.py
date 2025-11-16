import random
import time


def insertion_sort(arr):
    n = len(arr)
    comparisons = 0
    assignments = 0

    for j in range(1, n):
        key = arr[j]
        assignments += 1
        i = j - 1
        assignments += 1

        while i >= 0:
            comparisons += 1
            if arr[i] > key:
                arr[i + 1] = arr[i]
                assignments += 1
                i -= 1
                assignments += 1
            else:
                break

        arr[i + 1] = key
        assignments += 1

    return comparisons, assignments


def generate_array(n, mode):
    if mode == "random":
        return [random.randint(0, 100000) for _ in range(n)]
    elif mode == "ascending":
        return list(range(n))
    elif mode == "descending":
        return list(range(n, 0, -1))
    else:
        return []


def main():
    sizes = [10, 100, 1000, 5000, 10000]
    modes = ["random", "ascending", "descending"]

    results = []

    for n in sizes:
        for mode in modes:
            arr = generate_array(n, mode)
            data = arr[:]

            start_time = time.perf_counter()
            cmp_count, asg_count = insertion_sort(data)
            end_time = time.perf_counter()

            elapsed = end_time - start_time

            results.append({
                "n": n,
                "mode": mode,
                "time": elapsed,
                "cmp": cmp_count,
                "asg": asg_count
            })

    print("РЕЗУЛЬТАТИ ДОСЛІДЖЕННЯ АЛГОРИТМУ СОРТУВАННЯ ВСТАВКАМИ\n")
    print(f"{'n':>7} {'тип послідовності':>20} {'час, с':>12} {'порівняння':>15} {'присвоєння':>15}")
    print("-" * 75)

    for res in results:
        mode_name = {
            "random": "випадкова",
            "ascending": "зростаюча",
            "descending": "спадна"
        }[res["mode"]]

        print(f"{res['n']:7d} {mode_name:>20} {res['time']:12.6f} {res['cmp']:15d} {res['asg']:15d}")


if __name__ == "__main__":
    main()