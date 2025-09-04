# Demonstrating all methods of Python sets

# Create sets
myset = {1, 2, 3, 4, 4, 4, 4, 4}
print("Original set:", myset)

other_set = {3, 4, 5, 6}
print("Other set:", other_set)

# 1. add() - Adds an element to the set
myset.add(5)
print("After add(5):", myset)

# 2. remove() - Removes an element (raises KeyError if not found)
myset.remove(5)
print("After remove(5):", myset)

# 3. discard() - Removes an element if present (no error if not found)
myset.discard(10)  # 10 not in set, no error
print("After discard(10):", myset)

# 4. pop() - Removes and returns an arbitrary element
popped = myset.pop()
print("Popped element:", popped)
print("After pop():", myset)

# 5. clear() - Removes all elements
temp_set = myset.copy()
temp_set.clear()
print("After clear():", temp_set)

# 6. copy() - Returns a shallow copy
copied_set = myset.copy()
print("Copied set:", copied_set)

# 7. union() - Returns a new set with elements from both sets
union_set = myset.union(other_set)
print("Union:", union_set)

# 8. intersection() - Returns a new set with common elements
intersection_set = myset.intersection(other_set)
print("Intersection:", intersection_set)

# 9. difference() - Returns a new set with elements in first but not second
difference_set = myset.difference(other_set)
print("Difference (myset - other_set):", difference_set)

# 10. symmetric_difference() - Returns a new set with elements in either set but not both
sym_diff_set = myset.symmetric_difference(other_set)
print("Symmetric difference:", sym_diff_set)

# 11. update() - Updates the set with elements from another set
temp_set = myset.copy()
temp_set.update(other_set)
print("After update():", temp_set)

# 12. intersection_update() - Updates the set with intersection
temp_set = myset.copy()
temp_set.intersection_update(other_set)
print("After intersection_update():", temp_set)

# 13. difference_update() - Updates the set with difference
temp_set = myset.copy()
temp_set.difference_update(other_set)
print("After difference_update():", temp_set)

# 14. symmetric_difference_update() - Updates the set with symmetric difference
temp_set = myset.copy()
temp_set.symmetric_difference_update(other_set)
print("After symmetric_difference_update():", temp_set)

# 15. issubset() - Checks if set is subset of another
subset_check = myset.issubset(other_set)
print("Is myset subset of other_set?", subset_check)

# 16. issuperset() - Checks if set is superset of another
superset_check = myset.issuperset(other_set)
print("Is myset superset of other_set?", superset_check)

# 17. isdisjoint() - Checks if sets have no common elements
disjoint_check = myset.isdisjoint(other_set)
print("Are sets disjoint?", disjoint_check)

# Operators
print("\nUsing operators:")
print("Union (|):", myset | other_set)
print("Intersection (&):", myset & other_set)
print("Difference (-):", myset - other_set)
print("Symmetric difference (^):", myset ^ other_set)

# Membership
print("\nMembership:")
print("1 in myset:", 1 in myset)
print("10 in myset:", 10 in myset)

# Length
print("Length of myset:", len(myset))

# Iteration
print("Iterating over myset:")
for item in myset:
    print(item, end=" ")
print()
