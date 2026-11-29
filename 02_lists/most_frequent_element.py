numbers = [4, 7, 7, 2, 7, 4, 4, 4]
most_freq=numbers[0]
high_count=numbers.count(most_freq)
new_list=[]
for i in numbers:
  if i not in new_list:
    new_list.append(i)
    cnt=numbers.count(i)
    if cnt > high_count:
      most_freq=i
      high_count=cnt
print("Most freq:",most_freq)
print("high_count:",high_count)  
