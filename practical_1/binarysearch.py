# To Impleament and analyse time complexity  of searching & sorting algorithms (Binary Search & Merge Sort)
# Abhay Mourya , AI-A-20

def binary_search(arr, target):
    print("Input array:", arr)
    print("Target:", target)
    left, right = 0, len(arr) - 1
    print("Search range:", left, right)
    while left <= right:
        mid = left + (right - left) // 2
        print("Mid is", arr[mid], "at index", mid, "in range", left, right, "| now finding it in ->" ,left, right)
        # this is a case where if the target is present at mid
        if arr[mid] == target:
            return mid
            print("Target found at index", mid , "in range", left, right)
        # If target is greater , ignore left half 
        elif arr[mid] < target:
            print("Target is greater than mid, ignoring left half")
            print("New search range:", mid + 1, right)
            left = mid + 1
        # If target is smaller, ignore right half
        else:
            print("Target is smaller than mid, ignoring right half")
            print("New search range:", left, mid - 1)
            right = mid - 1    
    # Target was not found in the array
    print("Target not found in the array.")
    return -1
target = int(input("Enter the target element: "))
arr = list(map(int, input("Enter the array elements separated by spaces: ").split()))
## new edge case limit user input only 12 elements in the array
if len(arr) > 12:
    print("Error: The array can contain a maximum of 12 elements.")
    exit()

## new edge case if the user inputs a array is not sorted
def is_sorted(arr):
    """Return True when the array is in non-decreasing order."""
    return all(arr[index] <= arr[index + 1] for index in range(len(arr) - 1))
    ## it check by comparing each element with the next one in the array and returns True if all elements are in non-decreasing order, otherwise it returns False.

if not is_sorted(arr):
    print("The array is not sorted. Please provide a sorted array for binary search.")
    print("Exiting the program.")
    exit()
binary_search(arr, target)

# binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9], 5)