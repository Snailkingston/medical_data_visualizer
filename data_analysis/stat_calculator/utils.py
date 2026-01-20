import numpy as np

def validate_input(data_str):
    """Validate and convert user input string into a numeric list."""
    try:
        numbers = [float(x.strip()) for x in data_str.split(",")]
        if len(numbers) < 2:
            return None, "Please enter at least two numbers."
        return numbers, None
    except ValueError:
        return None, "Invalid input: only numeric values separated by commas are allowed."

def calculate_stats(numbers):
    """Compute mean, variance, and standard deviation."""
    arr = np.array(numbers)
    mean = np.mean(arr)
    variance = np.var(arr)
    std_dev = np.std(arr)
    return mean, variance, std_dev
