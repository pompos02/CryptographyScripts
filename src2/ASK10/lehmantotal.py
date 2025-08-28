
import random
import time
from lehman import lehman_method

def run_lehman_trials(num_trials, bit_size, time_per_trial):
    success_count = 0
    for _ in range(num_trials):
        n = random.getrandbits(bit_size)
        n|=1
        if lehman_method(n, time_per_trial):
            success_count += 1
    return success_count


num_trials = 1000
bit_size = 100
time_per_trial = 10  # seconds

start_time = time.time()
result = run_lehman_trials(num_trials, bit_size, time_per_trial)
end_time = time.time()

total_time = end_time - start_time
success_percentage = (result / num_trials) * 100

print(f"Number of successful factorizations: {result} out of {num_trials}")
print(f"Percentage of successful factorizations: {success_percentage:.2f}%")
print(f"Total time taken: {total_time:.2f} seconds")
