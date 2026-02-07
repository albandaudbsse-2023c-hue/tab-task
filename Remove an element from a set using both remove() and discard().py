test_set = {10, 20, 30}
test_set.remove(10)   # Raises error if element is missing
test_set.discard(99)  # Does NOT raise error if element is missing
print("Set after removal:", test_set)