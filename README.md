This repository contains my implementation of the Insertion Sort algorithm as described in Chapter 2 of Introduction to Algorithms (CLRS).

For this assignment, I modified the standard algorithm to sort arrays in monotonically decreasing order (largest to smallest) rather than the standard increasing order.

Logic :
To flip the sorting order, I adjusted the comparison operator in the while loop. Instead of shifting elements that are larger than the current key, the algorithm now shifts elements that are smaller than the key to the right.

Project Files
insertion_sort.py: The core algorithm implementation and a main block for quick debugging and testing.

test_sort.py: A separate script using assert statements to verify the logic across different scenarios (negatives, empty lists, etc.).

How to Run:
You can run the main script to see the sample output:
python insertion_sort.py

Or run the tests to verify everything is working correctly:
python test_sort.py

Complexity Notes
Worst Case: O(n^2) when the array is in increasing order.
Best Case: O(n) when the array is already sorted in decreasing order.
Space: O(1) since it sorts in-place.