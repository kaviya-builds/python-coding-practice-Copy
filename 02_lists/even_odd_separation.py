numbers = [12, 7, 9, 4, 16, 3, 8]
even=[]
odd=[]
for i in numbers:
  if i%2==0:
    even.append(i)
  else:
    odd.append(i)  
print(even)
print(odd)
