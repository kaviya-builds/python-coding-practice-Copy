numbers = [10, -5, 20, -8, 0, 15, -2]
cnt_pos=0
cnt_neg=0
for i in numbers:
  if i >0:
    cnt_pos=1+cnt_pos
  elif i<0:
    cnt_neg = 1+cnt_neg

print("cnt_pos",cnt_pos)    
print("cnt_neg",cnt_neg)    
