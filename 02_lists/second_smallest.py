numbers = [45, 12, 78, 5, 34, 9]

if numbers[0] < numbers[1]:
    small = numbers[0]
    sec_small = numbers[1]
else:
    small = numbers[1]
    sec_small = numbers[0]
for i in numbers[2:]:
    if i < small:
        sec_small = small
        small = i
    elif small < i < sec_small:
        sec_small = i
print(small)
print(sec_small)

