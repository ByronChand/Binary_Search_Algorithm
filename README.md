# Binary Search Function

This Python function implements a **binary search** algorithm to locate a target value within a sorted list. It also tracks the sequence of elements checked during the search, which can help understand or debug the algorithm.

---

## Function Definition

```python
def binary_search(search_list, value):
    path_to_target = []
    low = 0
    high = len(search_list) - 1

    while low <= high:
        mid = (low + high) // 2
        value_at_middle = search_list[mid]
        path_to_target.append(value_at_middle)

        if value == value_at_middle:
            return path_to_target, f'Value found at index {mid}'
        elif value > value_at_middle:
            low = mid + 1
        else:
            high = mid - 1

    return [], 'Value not found'
```

---

## Parameters

* `search_list` (list): A **sorted list** in ascending order where the function will search for the target value.
* `value` (any comparable type): The target value you want to find in the list.

---

## Returns

A tuple `(path_to_target, result_message)`:

1. `path_to_target` (list): The sequence of values checked during the search.
2. `result_message` (str): A message indicating:

   * If the value was found, the index at which it was found.
   * If the value was not found, a message stating that.

---

## How It Works – Step by Step

1. **Initialize Pointers and Path:**

   * `low` = 0 → starting index of the list.
   * `high` = `len(search_list) - 1` → last index.
   * `path_to_target` = empty list to track checked values.

2. **Iterative Search:**

   * The `while low <= high` loop runs until the search space is exhausted.
   * Calculate the middle index:

     ```python
     mid = (low + high) // 2
     ```

     * Example: if `low = 0` and `high = 4`, `mid = (0 + 4)//2 = 2`.
   * Check the value at `mid`:

     ```python
     value_at_middle = search_list[mid]
     ```
   * Append it to `path_to_target`.

3. **Compare Middle Value to Target:**

   * **If equal:** return `path_to_target` and index of the value.
   * **If target is larger:** search the right half → `low = mid + 1`.
   * **If target is smaller:** search the left half → `high = mid - 1`.

4. **End Condition:**

   * If the loop exits without finding the target (`low > high`), return an empty path and `'Value not found'`.

---

## Example Usage

```python
print(binary_search([1, 2, 3, 4, 5], 3))
# Output: ([3], 'Value found at index 2')

print(binary_search([1, 2, 3, 4, 5, 9], 4))
# Output: ([3, 5, 4], 'Value found at index 3')

print(binary_search([1, 3, 5, 9, 14, 22], 10))
# Output: ([9, 14], 'Value not found')
```

---

## Important Notes & Clarifications

1. **List Must Be Sorted:**

   * Binary search only works on **sorted lists**. If the list is unsorted, the results will be incorrect.

2. **Path Tracking (`path_to_target`):**

   * Every value checked is stored, **even if it’s not the target**. This helps visualize how binary search narrows down the search space.

3. **Indexes vs. Values:**

   * `mid` gives the **index**, not the value.
   * `value_at_middle = search_list[mid]` gives the actual value at that index.

4. **Efficiency:**

   * Binary search is **O(log n)** → extremely efficient for large lists because it halves the search space at each step.

5. **Edge Cases:**

   * Empty list → returns `([], 'Value not found')`.
   * Target smaller than the smallest element or larger than the largest → returns `'Value not found'`.

---

## How the Search Narrows Down

Consider searching `4` in `[1, 2, 3, 4, 5, 9]`:

| Step | low | high | mid | value_at_middle | Comparison | New low/high |
| ---- | --- | ---- | --- | --------------- | ---------- | ------------ |
| 1    | 0   | 5    | 2   | 3               | 4 > 3      | low = 3      |
| 2    | 3   | 5    | 4   | 5               | 4 < 5      | high = 3     |
| 3    | 3   | 3    | 3   | 4               | 4 == 4     | FOUND        |

Path to target: `[3, 5, 4]`

This shows how binary search **skips unnecessary elements** and quickly hones in on the target.