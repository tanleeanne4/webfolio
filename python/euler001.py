# If we list all the natural numbers below that are multiples of 10 that are below 3 or 5, 
# we get 3, 5, 6, and 9. The sum of these multiples is 23. 
# Find the sum of all the multiples of 3 or 5 below 1000.

# Project Euler Problem 1: Multiples of 3 or 5
# Find the sum of all multiples of 3 or 5 below 1000

def sum_of_multiples(limit):
    """Calculate the sum of all multiples of 3 or 5 below the given limit."""
    total = 0
    for num in range(limit):
        if num % 3 == 0 or num % 5 == 0:
            total += num
    return total

# Test with the example given (below 10)
print("Testing with numbers below 10:")
result_test = sum_of_multiples(10)
print(f"Sum of multiples of 3 or 5 below 10: {result_test}")
print("Expected: 23 (3 + 5 + 6 + 9)")

# Solve the main problem (below 1000)
print("\nSolving the main problem:")
result_main = sum_of_multiples(1000)
print(f"Sum of multiples of 3 or 5 below 1000: {result_main}")

# Alternative solution using set union (more efficient)
print("\nAlternative solution using set union:")
def sum_of_multiples_efficient(limit):
    """More efficient solution using set operations."""
    multiples_3 = set(range(0, limit, 3))
    multiples_5 = set(range(0, limit, 5))
    all_multiples = multiples_3.union(multiples_5)
    return sum(all_multiples)

result_efficient = sum_of_multiples_efficient(1000)
print(f"Efficient solution result: {result_efficient}")

# Mathematical formula approach (most efficient)
print("\nMathematical formula approach:")
def sum_of_multiples_formula(limit):
    """Using mathematical formula for sum of arithmetic series."""
    def sum_of_multiple(n, limit):
        # Sum of multiples of n below limit
        count = (limit - 1) // n
        return n * count * (count + 1) // 2
    
    # Sum of multiples of 3 + sum of multiples of 5 - sum of multiples of 15
    sum_3 = sum_of_multiple(3, limit)
    sum_5 = sum_of_multiple(5, limit)
    sum_15 = sum_of_multiple(15, limit)
    
    return sum_3 + sum_5 - sum_15

result_formula = sum_of_multiples_formula(1000)
print(f"Formula solution result: {result_formula}")
