numbers = [12, 45, 7, 89, 23, 56]

largest = float('-inf') #represents negative infinity, so even negative numbers can be compared correctly.
second_largest = float('-inf')

for i in numbers:
    if i > largest:
        second_largest = largest
        largest = i
    elif largest > i > second_largest:
        second_largest = i

print("Second largest number:", second_largest)
