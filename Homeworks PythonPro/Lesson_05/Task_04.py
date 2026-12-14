import multiprocessing
import time
number = 500


def multiply_range(numbers_range):
    start, end = numbers_range

    result = 1

    for i in range(start, end + 1):
        result = result * i

    return result


if __name__ == "__main__":

    
    start_time = time.perf_counter()

    factorial = 1

    for i in range(1, number + 1):
        factorial = factorial * i

    sequential_time = time.perf_counter() - start_time

    print("= Sequential calc =")
    print(f"Factorial of {number}:")
    print(f"Number of digits: {len(str(factorial))}")
    print(f"Execution time: {sequential_time:.4f} seconds")


    
    start_time = time.perf_counter()

    num_processes = min(multiprocessing.cpu_count(), number)

    ranges = []

    for i in range(num_processes):
        start = i * number // num_processes + 1
        end = (i + 1) * number // num_processes

        ranges.append((start, end))

    with multiprocessing.Pool(processes=num_processes) as pool:
        partial_results = pool.map(multiply_range, ranges)

    parallel_factorial = 1

    for result in partial_results:
        parallel_factorial *= result

    parallel_time = time.perf_counter() - start_time

    print("= Multiprocessing calc =")
    print(f"Factorial of {number}:")
    print(f"Number of digits: {len(str(parallel_factorial))}")
    print(f"Execution time: {parallel_time:.4f} seconds")
