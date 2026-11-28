list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 60, 70, 80]
new_list=[]
for i in list1:
  if i in list2:
    new_list.append(i)
print(new_list)

