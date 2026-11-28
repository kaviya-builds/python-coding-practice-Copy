numbers = [10, 20, 30, 20, 40, 10, 50]
dups=[]
for i in numbers:
  if numbers.count(i)>1:    
    if i not in dups:
      dups.append(i)
print(dups)          
