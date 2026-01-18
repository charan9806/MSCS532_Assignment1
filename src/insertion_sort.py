def insertion_sort_descending(arr):

    # Copying the input 
    A = arr.copy()
    
    # Outer loop starts at index 1 since a single element is already 'sorted'
    for j in range(1, len(A)):
        key = A[j]
        
        i = j - 1
        
        # Compare key with previous elements and shift them right 
        # if they are smaller (for descending order)
        while i >= 0 and A[i] < key:
            A[i + 1] = A[i]
            i = i - 1
        # Drop the key into its correct sorted position
        A[i + 1] = key
    
    return A


if __name__ == "__main__":
    
    print("Insertion Sort - Decreasing Order")
    print("-" * 40)
    
    # Standard test cases
    test1 = [5, 2, 4, 6, 1, 3]
    print(f"Input:  {test1}")
    print(f"Output: {insertion_sort_descending(test1)}")
    print()
    
    test2 = [31, 41, 59, 26, 41, 58]
    print(f"Input:  {test2}")
    print(f"Output: {insertion_sort_descending(test2)}")
    print()
    
    # Edge case validation
    print("Edge cases:")
    print(f"Empty array: {insertion_sort_descending([])}")
    print(f"Single element: {insertion_sort_descending([42])}")
    print(f"Already sorted (desc): {insertion_sort_descending([5, 4, 3, 2, 1])}")
    print(f"Reverse sorted (asc): {insertion_sort_descending([1, 2, 3, 4, 5])}")
    print(f"With negatives: {insertion_sort_descending([-3, 5, -1, 8, 0])}")
