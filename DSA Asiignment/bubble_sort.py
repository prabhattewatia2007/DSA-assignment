def bubble_sort(arr):
    n = len(arr)
    
    for i in range(n):
        # Last i elements are already sorted
        for j in range(0, n - i - 1):
            
            if arr[j] > arr[j + 1]:
                # Swap
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    
    return arr

# Example
data = [5, 3, 8, 4, 2]
print(bubble_sort(data))