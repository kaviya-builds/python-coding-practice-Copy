numbers = [1, 2, 3, 4, 5]
new_list=[]
new_list.append(numbers[-1])
for i in numbers[:-1]:
  new_list.append(i)
print(new_list)  
