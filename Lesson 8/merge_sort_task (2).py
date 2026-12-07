# I chose Divide and Conquer because it breaks a sorting
# problem into smaller parts that are easier to solve.

def merge_sort(numbers):
    # A list with zero or one number is already sorted.
    if len(numbers) <= 1:
        return numbers

    # Divide the list into two halves.
    middle = len(numbers) // 2
    left = numbers[:middle]
    right = numbers[middle:]

    # Sort both halves by calling the function again.
    left = merge_sort(left)
    right = merge_sort(right)

    result = []
    i = 0
    j = 0

    # Compare the numbers and add the smaller one first.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add any numbers left in either half.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Merge sort takes O(n log n) time.
# Dividing and merging is efficient for large lists.
# It needs O(n) extra memory to store temporary results.

numbers = [38, 12, 7, 25, 3, 19]

print("Original list:", numbers)
print("Sorted list:", merge_sort(numbers))
