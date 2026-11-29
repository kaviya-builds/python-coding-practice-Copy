numbers = [0, 1, 0, 3, 12, 0, 5]
non_zero=[]
zero=[]
for i in numbers:
  if i !=0:
    non_zero.append(i)
  else:
    zero.append(i)
non_zero.extend(zero)
print(non_zero)
