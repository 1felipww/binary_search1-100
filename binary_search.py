def binary_search(arr, target):
   
  # Initialize pointers for the search range
    low = 0
    high = len(arr) - 1
    # Count search iterations
    iterations = 0

    # Continue search while the range is valid
    while low <= high:
        iterations += 1
        # Calculate the middle index
        mid = (low + high) // 2
        mid_value = arr[mid]

        # Check if middle element is the target
        if mid_value == target:
            print(f"Found {target} at index {mid} in {iterations} iterations.")
            return mid
        # If target is greater search in the right half
        elif mid_value < target:
            low = mid + 1
        # If target is smaller search in the left half
        else:
            high = mid - 1

    # Target not found
    print(f"Target {target} not found in {iterations} iterations.")
    return -1

#  List of numbers
numbers = list(range(1, 101))

# Example 

print("Searching for 50:")
binary_search(numbers, 50)

print("\nSearching for 1:")
binary_search(numbers, 1)

print("\nSearching for 100:")
binary_search(numbers, 100)

print("\nSearching for 101 (not in list):")
binary_search(numbers, 101)

print("\nSearching for 7:")
binary_search(numbers, 7)
