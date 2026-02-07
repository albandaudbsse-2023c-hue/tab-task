my_tuple = (1, 2, 3)
# Convert to list
temp_list = list(my_tuple)
# Modify
temp_list.append(4)
# Convert back to tuple
my_tuple = tuple(temp_list)
print("Modified Tuple:", my_tuple)