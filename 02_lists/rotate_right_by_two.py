#using extend
numbers = [1, 2, 3, 4, 5]

new_list = []
new_list.extend(numbers[-2:])
new_list.extend(numbers[:-2])

print(new_list)

#using list concat

numbers = [1, 2, 3, 4, 5]

new_list = []
a=numbers[-2:]
b=numbers[:-2]
new_list=a+b
print(new_list)
