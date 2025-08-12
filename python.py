# 1. Creating an empty list called my_list.
my_list = []

# 2. Appending elements to my_list: 10, 20, 30, 40.
my_list.extend([10, 20, 30, 40])
print(f"After appending: {my_list}")

# 3. Inserting the value 15 at the second position in the list.
my_list.insert(1, 15)
print(f"After inserting 15: {my_list}")

# 4. Extending my_list with another list: [50, 60, 70].
my_list.extend([50, 60, 70])
print(f"After extending: {my_list}")

# 5. Removing the last element from my_list.
my_list.pop()
print(f"After removing the last element: {my_list}")

# 6. Sorting my_list in ascending order.
my_list.sort()
print(f"After sorting: {my_list}")

# 7. Finding and printing the index of the value 30 in my_list.
try:
    index_of_30 = my_list.index(30)
    print(f"The index of 30 is: {index_of_30}")
except ValueError:
    print("The value 30 is not in the list.")

