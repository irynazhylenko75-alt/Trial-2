import random 
import time
import multiprocessing

N = 10_000_000
numbers = [random.randint(-100, 1000) for _ in range(N)]
print(f"Generated {len(numbers)} numbers")

def sum_even_positive(chunk):
    return sum(x for x in chunk if x > 0 and x % 2 == 0)

start_time = time.perf_counter()
sequential_result = sum_even_positive(numbers)
sequential_time = time.perf_counter() - start_time

print ("=Sequential=")
print(f"Result: {sequential_result}")
print(f"Performance time: {sequential_time:.2f} seconds")

number_processes = multiprocessing.cpu_count()
chunk_size = len(numbers) // number_processes

chunks = []

for i in range(number_processes):
    start_index = i * chunk_size
    if i == number_processes - 1:
        end_index = len(numbers)
    else:
        end_index = start_index + chunk_size
    chunks.append(numbers[start_index:end_index])

start_time = time.perf_counter()
with multiprocessing.Pool(processes=number_processes) as pool:
    partial_sums = pool.map(sum_even_positive, chunks)

multiprocessing_result=sum(partial_sums)
multiprocessing_time=time.perf_counter()-start_time

print("=Multiprocessed variant=")
print(f"Number of processes: {number_processes}")
print(f"Result: {multiprocessing_result}")
print(f"Performance time: {multiprocessing_time:.2f} seconds")
