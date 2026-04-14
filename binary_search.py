def binary_search(arr, target):
  # initialize pointers for the search range
    low = 0
    high = len(arr) - 1
    # count search iterations
    iterations = 0

    # continue search while the range is valid
    while low <= high:
        iterations += 1
        # calculate the middle index
        mid = (low + high) // 2
        mid_value = arr[mid]

        # check if middle element is the target
        if mid_value == target:
            print(f"Found {target} at index {mid} in {iterations} iterations.")
            return mid
        # if target is greater search in the right half
        elif mid_value < target:
            low = mid + 1
        # if target is smaller search in the left half
        else:
            high = mid - 1

    # target not found
    print(f"Target {target} not found in {iterations} iterations.")
    return -1

# list of numbers from 1 to 100
numbers = list(range(1, 101))

# get user input for the number to search
user_input = input("Enter the number you want to search for (between 1 and 100): ")
try:
    search_number = int(user_input)
    if 1 <= search_number <= 100:
        print(f"\nSearching for {search_number}:")
        binary_search(numbers, search_number)
    else:
        print("Please enter a number between 1 and 100.")
except ValueError:
    print("Invalid input. Please enter a whole number.")
