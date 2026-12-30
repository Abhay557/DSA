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
    return -1
target = int(input("Enter the target element: "))
arr = list(map(int, input("Enter the array elements separated by spaces: ").split()))
binary_search(arr, target)

# binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9], 5)