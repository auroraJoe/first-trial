# Sum calculator: Use a for loop with range(1, 11) to compute the sum of numbers 1–10.

num_sum = 0     # If you define num_sum = 0 inside the loop, it will reset to zero on every iteration, so you won't accumulate the sum correctly.

for num in range(1, 11):
    num_sum += num
    
print(f"The sum of numbers from 1 to 10 is {num_sum}.")
