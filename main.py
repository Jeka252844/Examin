import argparse
import time
import sys

def is_out_of_order(a, b, descending=False):
    """Проверяет, нарушен ли порядок (по возрастанию или убыванию)."""
    if descending:
        return a < b
    return a > b

def heap_sort(arr, descending=False):
    n = len(arr)

    # 1. Построение кучи (bottom-up)
    for start in range((n - 2) // 2, -1, -1):
        root, last = start, n - 1
        while 2 * root + 1 <= last:
            child = 2 * root + 1
            swap = root
            if is_out_of_order(arr[child], arr[swap], descending):
                swap = child
            if child + 1 <= last and is_out_of_order(arr[child + 1], arr[swap], descending):
                swap = child + 1
            if swap == root:
                break
            arr[root], arr[swap] = arr[swap], arr[root]
            root = swap

    # 2. Извлечение корня в конец
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        root, last = 0, end - 1
        while 2 * root + 1 <= last:
            child = 2 * root + 1
            swap = root
            if is_out_of_order(arr[child], arr[swap], descending):
                swap = child
            if child + 1 <= last and is_out_of_order(arr[child + 1], arr[swap], descending):
                swap = child + 1
            if swap == root:
                break
            arr[root], arr[swap] = arr[swap], arr[root]
            root = swap


def quick_sort(arr, descending=False):
    stack = [(0, len(arr) - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        pivot = arr[(lo + hi) // 2]
        i, j = lo, hi
        while i <= j:
            while is_out_of_order(pivot, arr[i], descending):
                i += 1
            while is_out_of_order(arr[j], pivot, descending):
                j -= 1
            if i <= j:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
                j -= 1
        if lo < j:
            stack.append((lo, j))
        if i < hi:
            stack.append((i, hi))


def validate(data):
    values = list(data.values)
    r = int(data.repeat)
    check = data.check
    
    if (len(values) == 0):
        raise ValueError("ОШИБКА: список пуст")
    
    if (r <= 0 or r > 30):
        raise ValueError("ОШИБКА: количество повторов должно быть положительным")
    return values, r, check


# def measure(fn, data, r: int):
#     results = []
#     for i in range(r):
#         arr = data.copy()
#         start = time.perf_counter()
#         fn(arr)
#         duration = time.perf_counter() - start
#         results.append(duration)
#         if arr != sorted(data):
#             raise ValueError(f"ОШИБКА: сортировка {fn.__name__} не работает корректно")
    
#     mid_duration = sum(results) / len(results)
#     return min(results), mid_duration


# 2
def measure(fn, data: list, r: int, check: bool):
    results = []
    for i in range(r):
        arr = data.copy()
        start = time.perf_counter()
        fn(arr)
        duration = time.perf_counter() - start
        results.append(duration)

        if (fn.__name__ == "quick_sort" and i == 2):
            arr.append(23)
            print(arr)

        if arr != sorted(data):
            if check:
                return [f"{fn.__name__}: ERROR {i}"]
            
    
    mid_duration = sum(results) / len(results)
    return [f"{fn.__name__}: ", f"{min(results):.6f}", f"{mid_duration:.6f}"]

# Пример вспомогательной функции для вашего test_main.py.
# Внутри метода теста создайте seen = [] и объявите функцию:
# def record(a):
#     seen.append(a[:])
#     a.sort()
# Затем передайте record в measure. В тесте разрешён list.sort().


def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()

# 1
# def main():
#     parser = argparse.ArgumentParser()
#     parser.add_argument('--values', type=int, nargs='+', required=True)
#     parser.add_argument('--repeat', type=int, required=True)
#     parser.add_argument('--check', action='store_true')
#     args, unknown = parser.parse_known_args()
#     if (len(unknown) > 0):
#         print("ОШИБКА: неизвестные аргументы:", unknown, file=sys.stderr)
#         sys.exit(1)
#     try:
#         values, r = validate(args)
#     except ValueError as e:
#         print(e, file=sys.stderr)
#         sys.exit(1)
    
#     min_quick, avg_quick = measure(quick_sort, values, r)
#     min_heap, avg_heap = measure(heap_sort, values, r)
#     print_list(sorted(values))
#     print(f"{min_quick:.6f}, {avg_quick:.6f}")
#     print(f"{min_heap:.6f}, {avg_heap:.6f}")
#     return sys.exit(0)


# 2
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--values', type=int, nargs='+', required=True)
    parser.add_argument('--repeat', type=int, required=True)
    parser.add_argument('--check', action='store_true')
    args, unknown = parser.parse_known_args()
    if (len(unknown) > 0):
        print("ОШИБКА: неизвестные аргументы:", unknown, file=sys.stderr)
        sys.exit(1)
    try:
        values, r, check = validate(args)
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
    
    quick_results = measure(quick_sort, values, r, check)
    heap_results = measure(heap_sort, values, r, check)
    print_list(sorted(values))
    print_list(quick_results)
    print_list(heap_results)
    return sys.exit(0)




if __name__ == "__main__":
    main()