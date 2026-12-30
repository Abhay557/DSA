# To Impleament and analyse time complexity  of searching & sorting algorithms (Binary Search & Merge Sort)
# Abhay Mourya , AI-A-20

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    print("Merging left:", left, "and right:", right)
    
    sorted_arr = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_arr.append(left[i])
            i += 1
        else:
            sorted_arr.append(right[j])
            j += 1

    sorted_arr.extend(left[i:])
    sorted_arr.extend(right[j:])
    print("Merged array:", sorted_arr)
    return sorted_arr

merge_sort([38, 27, 43, 3, 9, 82, 10])