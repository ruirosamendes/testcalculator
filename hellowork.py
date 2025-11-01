from concurrent.futures import ThreadPoolExecutor
import time


def calculate_multiply(numbers):
    """Calculate the product of a list of numbers."""
    product = 1
    for number in numbers:
        product *= number
    return product

def calculate_sum(numbers):
    """Calculate the sum of a list of numbers."""
    return sum(numbers)


def calculate_sum_with_label(data):
    """Calculate sum with a label for identification."""
    label, numbers = data
    result = sum(numbers)
    return label, result


def main():
    # Multiple lists to sum in parallel
    datasets = [
        ("Dataset 1", [10, 20, 30, 40, 50]),
        ("Dataset 2", [5, 15, 25, 35, 45]),
        ("Dataset 3", [100, 200, 300]),
        ("Dataset 4", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    ]
    
    print("Calculating sums in parallel...\n")
    start_time = time.time()
    
    # Execute calculations in parallel
    with ThreadPoolExecutor(max_workers=4) as executor:
        results = executor.map(calculate_sum_with_label, datasets)
    
    # Display results
    for label, result in results:
        print(f"{label}: Sum = {result}")
    
    end_time = time.time()
    print(f"\nCompleted in {end_time - start_time:.4f} seconds")
    
    # Example with user input
    print("\nEnter numbers to sum (separated by spaces, commas, or semicolons):")
    user_input = input()
    # Replace semicolons and commas with spaces and split
    user_input = user_input.replace(';', ' ').replace(',', ' ')
    user_numbers = [float(x) for x in user_input.split()]
    user_result = calculate_sum(user_numbers)
    print(f"Sum of your numbers = {user_result}")


if __name__ == "__main__":
    main()
