from src.insertion_sort import insertion_sort_descending

print("Running tests...")


result = insertion_sort_descending([5, 2, 4, 6, 1, 3])
assert result == [6, 5, 4, 3, 2, 1], "Test 1 failed"
print("Test 1 passed: Basic array")


result = insertion_sort_descending([])
assert result == [], "Test 2 failed"
print("Test 2 passed: Empty array")


result = insertion_sort_descending([7])
assert result == [7], "Test 3 failed"
print("Test 3 passed: Single element")


result = insertion_sort_descending([9, 7, 5, 3, 1])
assert result == [9, 7, 5, 3, 1], "Test 4 failed"
print("Test 4 passed: Already sorted")


result = insertion_sort_descending([-2, 5, -8, 3])
assert result == [5, 3, -2, -8], "Test 5 failed"
print("Test 5 passed: Negative numbers")

print("\nAll tests passed!")

