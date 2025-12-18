def binary_search(search_list, value): # search_list is the list of elements the function will search within, and value is the target the function will try to find within the search_list.
    path_to_target = []
    low = 0
    high = len(search_list) - 1 # if you did this len([1, 2, 3]) it will give you 3 because there's 3 items in the list, but indexing will starts at 0 so you do -1 so it can be indexed properly

    while low <= high:
        mid = (low + high) // 2 # example (0 + 9) // 2 = 4 the middle is 4
        
        value_at_middle = search_list[mid] # checks the value of the middle and assigns it to value_at_middle variable
        path_to_target.append(value_at_middle) # includes value_at_middle in the path_to_target list to track the steps taken during the search, regardless of whether it's the target.
        
        if value == value_at_middle: # if the value was value_at_middle, it would return the path_to_target with the steps taken to get there using the .append() method from above
            return path_to_target, f'Value found at index {mid}'
        elif value > value_at_middle: # If value was bigger than the value_at_middle must be on the right side of list so mid + 1 checks the right side of the list.
            low = mid + 1 # This searches the next element in the list by updating th index by 1 and going up the list
        else:
            high = mid - 1 # goes down the list since the value was higher than the mid.
#        break # if you didn't have the else above, then you would need to add this break to your if condition. you have to add break at the end of the while loop because if the condition isn't met then the while loop can run forever
    return [], 'Value not found'



print(binary_search([1, 2, 3, 4, 5], 3))
print(binary_search([1, 2, 3, 4, 5, 9], 4))
print(binary_search([1, 3, 5, 9, 14, 22], 10))