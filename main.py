
import logging
from time import perf_counter

# ========= Конфигурация =========

DATAFILE = "sorting_dataset_int_2000_seed42.txt"
CONSOLE_LEVEL = logging.INFO

# ========= Логгер =========

logging.basicConfig(
    level=CONSOLE_LEVEL,
    format="%(asctime)s %(levelname)s | %(message)s",
)

LOGGER = logging.getLogger("sorting")

# ========= Утилиты =========

def read_dataset(path):
    data = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                s = line.strip()
                if not s:
                    continue
                try:
                    val = int(s)
                except ValueError:
                    val = float(s)
                data.append(val)
    except FileNotFoundError:
        LOGGER.error(
            f"Не найден файл с данными: {path}\n"
            f"Положите его рядом со скриптом или укажите корректный путь в DATAFILE."
        )
        raise
    return data


# ========= Алгоритмы с инструментированием =========

def bubble_sort_instrumented(nums, logger):

    metrics = {
        "comparisons": 0,
        "swaps_or_shifts": 0,
        "passes": 0,
        "seconds": 0.0,
    }

    swapped = True
    start = perf_counter()
    pass_no = 0

    while swapped:
        swapped = False
        pass_no += 1
        for i in range(len(nums) - 1):
            metrics["comparisons"] += 1
            if nums[i] > nums[i + 1]:
                nums[i], nums[i + 1] = nums[i + 1], nums[i]
                metrics["swaps_or_shifts"] += 1
                swapped = True
                logger.debug(f"[bubble] swap i={i} <-> {i+1}; head={nums[:8]}")
    metrics["passes"] = pass_no
    metrics["seconds"] = perf_counter() - start
    return metrics


def selection_sort_instrumented(nums, logger):

    metrics = {
        "comparisons": 0,
        "swaps_or_shifts": 0,
        "passes": 0,
        "seconds": 0.0,
    }

    n = len(nums)
    start = perf_counter()

    for i in range(n):
        metrics["passes"] += 1
        lowest_value_index = i
        for j in range(i + 1, n):
            metrics["comparisons"] += 1
            if nums[j] < nums[lowest_value_index]:
                lowest_value_index = j
                logger.debug(f"[selection] new min at j={j} -> {nums[j]}")
        if lowest_value_index != i:
            nums[i], nums[lowest_value_index] = nums[lowest_value_index], nums[i]
            metrics["swaps_or_shifts"] += 1
            logger.debug(f"[selection] swap i={i} <-> {lowest_value_index}; head={nums[:8]}")

    metrics["seconds"] = perf_counter() - start
    return metrics


def insertion_sort_instrumented(nums, logger: logging.Logger):

    metrics = {
        "comparisons": 0,
        "swaps_or_shifts": 0,
        "passes": 0,
        "seconds": 0.0,
    }

    n = len(nums)
    start = perf_counter()

    for i in range(1, n):
        metrics["passes"] += 1
        item = nums[i]
        j = i - 1
        while True:
            metrics["comparisons"] += 1
            if not (j >= 0 and nums[j] > item):
                break
            nums[j + 1] = nums[j]
            metrics["swaps_or_shifts"] += 1
            j -= 1
        nums[j + 1] = item
        logger.debug(f"[insertion] placed at {j+1}; i={i}")

    metrics["seconds"] = perf_counter() - start
    return metrics


# ---- Heap Sort ----

def _heapify_instrumented(nums, heap_size, root_index, metrics, logger: logging.Logger):

    root = root_index
    while True:
        largest = root
        left = 2 * root + 1
        right = 2 * root + 2

        if left < heap_size:
            metrics["comparisons"] += 1
            if nums[left] > nums[largest]:
                largest = left

        if right < heap_size:
            metrics["comparisons"] += 1
            if nums[right] > nums[largest]:
                largest = right

        if largest != root:
            nums[root], nums[largest] = nums[largest], nums[root]
            metrics["swaps_or_shifts"] += 1
            logger.debug(f"[heapify] swap {root} <-> {largest}")
            root = largest
        else:
            break


def heap_sort_instrumented(nums, logger: logging.Logger):

    metrics = {
        "comparisons": 0,
        "swaps_or_shifts": 0,
        "passes": 0,
        "seconds": 0.0,
    }

    n = len(nums)
    start = perf_counter()

    for i in range(n, -1, -1):
        metrics["passes"] += 1
        _heapify_instrumented(nums, n, i, metrics, logger)

    for i in range(n - 1, 0, -1):
        nums[i], nums[0] = nums[0], nums[i]
        metrics["swaps_or_shifts"] += 1
        logger.debug(f"[heap] move max to end i={i}")
        metrics["passes"] += 1
        _heapify_instrumented(nums, i, 0, metrics, logger)

    metrics["seconds"] = perf_counter() - start
    return metrics



# =======================
# HEAP SORT (инструмент.)
# =======================

def _heapify_instrumented(nums, heap_size, root_index, metrics, logger: logging.Logger):

    root = root_index
    while True:
        largest = root
        left = 2 * root + 1
        right = 2 * root + 2

        if left < heap_size:
            metrics["comparisons"] += 1
            if nums[left] > nums[largest]:
                largest = left

        if right < heap_size:
            metrics["comparisons"] += 1
            if nums[right] > nums[largest]:
                largest = right

        if largest != root:
            nums[root], nums[largest] = nums[largest], nums[root]
            metrics["swaps_or_shifts"] += 1
            logger.debug(f"[heapify] swap {root} <-> {largest}")
            root = largest
        else:
            break


def heap_sort_instrumented(nums, logger: logging.Logger):
    metrics = {
        "comparisons": 0,
        "swaps_or_shifts": 0,
        "passes": 0,
        "seconds": 0.0,
    }

    n = len(nums)
    start = perf_counter()


    for i in range(n, -1, -1):
        metrics["passes"] += 1
        _heapify_instrumented(nums, n, i, metrics, logger)


    for i in range(n - 1, 0, -1):
        nums[i], nums[0] = nums[0], nums[i]
        metrics["swaps_or_shifts"] += 1
        logger.debug(f"[heap] move max to end i={i}")
        metrics["passes"] += 1
        _heapify_instrumented(nums, i, 0, metrics, logger)

    metrics["seconds"] = perf_counter() - start
    return metrics


# =========================
# MERGE SORT (инструмент.)
# =========================

def merge_sort_instrumented(nums, logger: logging.Logger):

    metrics = {
        "comparisons": 0,
        "swaps_or_shifts": 0,
        "passes": 0,
        "seconds": 0.0,
    }

    n = len(nums)
    tmp = nums[:]
    start = perf_counter()

    def _merge(l: int, m: int, r: int):
        metrics["passes"] += 1
        i, j, k = l, m, l

        while i < m and j < r:
            metrics["comparisons"] += 1
            if nums[i] <= nums[j]:
                tmp[k] = nums[i]
                i += 1
            else:
                tmp[k] = nums[j]
                j += 1
            k += 1
            metrics["swaps_or_shifts"] += 1

        while i < m:
            tmp[k] = nums[i]
            i += 1
            k += 1
            metrics["swaps_or_shifts"] += 1

        while j < r:
            tmp[k] = nums[j]
            j += 1
            k += 1
            metrics["swaps_or_shifts"] += 1


        for t in range(l, r):
            nums[t] = tmp[t]
            metrics["swaps_or_shifts"] += 1

        logger.debug(f"[merge] merged [{l}:{m}) + [{m}:{r}) -> len={r-l}")

    def _ms(l: int, r: int):
        if r - l <= 1:
            return
        m = (l + r) // 2
        _ms(l, m)
        _ms(m, r)
        _merge(l, m, r)

    _ms(0, n)
    metrics["seconds"] = perf_counter() - start
    return metrics


# =========================
# QUICK SORT (инструмент.)
# =========================

def _partition_hoare_instrumented(nums, low, high, metrics, logger: logging.Logger):

    pivot = nums[(low + high) // 2]
    i = low - 1
    j = high + 1

    while True:
        while True:
            i += 1
            metrics["comparisons"] += 1
            if not (nums[i] < pivot):
                break

        while True:
            j -= 1
            metrics["comparisons"] += 1
            if not (nums[j] > pivot):
                break

        if i >= j:
            logger.debug(f"[quick] partition done: pivot={pivot}, split_index={j}")
            return j

        nums[i], nums[j] = nums[j], nums[i]
        metrics["swaps_or_shifts"] += 1
        logger.debug(f"[quick] swap i={i}, j={j}, pivot={pivot}")


def quick_sort_instrumented(nums, logger: logging.Logger):

    metrics = {
        "comparisons": 0,
        "swaps_or_shifts": 0,  # swaps
        "passes": 0,
        "seconds": 0.0,
    }

    start = perf_counter()

    def _qs(lo: int, hi: int):
        if lo < hi:
            metrics["passes"] += 1
            p = _partition_hoare_instrumented(nums, lo, hi, metrics, logger)
            _qs(lo, p)
            _qs(p + 1, hi)

    _qs(0, len(nums) - 1)
    metrics["seconds"] = perf_counter() - start
    return metrics




def run_algorithm(name, func, original):
    logger = LOGGER
    data = list(original)
    logger.info(f"▶ {name}: запуск на {len(data)} элементах")


    metrics = func(data, logger)

    ok = (data == sorted(original))
    if ok:
        logger.info(f"{name}: проверка корректности пройдена.")
    else:
        logger.error(f"{name}: ПРОВАЛ проверки корректности — результат отличается от sorted().")

    logger.info(
        f"◆ {name}: time={metrics['seconds']:.6f}s | "
        f"comparisons={metrics['comparisons']:,} | "
        f"swaps={metrics['swaps_or_shifts']:,} | "
        f"passes={metrics['passes']:,}"
    )
    print()


def main():
    LOGGER.info("========== СТАРТ ==========")
    LOGGER.info(f"Читаем данные из: {DATAFILE}")
    original = read_dataset(DATAFILE)

    run_algorithm("Bubble Sort", bubble_sort_instrumented, original)
    run_algorithm("Selection Sort", selection_sort_instrumented, original)
    run_algorithm("Insertion Sort", insertion_sort_instrumented, original)
    run_algorithm("Heap Sort", heap_sort_instrumented, original)
    run_algorithm("Merge Sort", merge_sort_instrumented, original)
    run_algorithm("Quick Sort (Hoare)", quick_sort_instrumented, original)

    LOGGER.info("========== ГОТОВО ==========")


if __name__ == "__main__":
    main()
