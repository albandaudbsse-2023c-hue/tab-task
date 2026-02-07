# Program to remove elements from a list
animals = ["Lion", "Tiger", "Elephant", "Giraffe", "Zebra"]
print("Original list:", animals)
# Using remove() to delete by value
animals.remove("Tiger")
print("After remove('Tiger'):", animals)
# Using pop() to delete by index
# If no index is provided, pop() removes the last item
removed_animal = animals.pop(2) 
print(f"After pop(2), the animal '{removed_animal}' was removed.")
print("Final list:", animals)