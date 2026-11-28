text = "DATA SCIENCE"
cnt=0
for i in text:
  if i in 'aeiouAEIOU':
    cnt=cnt+1
print(cnt)
