numbers = [4, 7, 7, 2, 7, 4, 4, 4]
most_freq=numbers[0]
sec_freq=None
sec_cnt=0
for i in numbers:
    if i != most_freq:
      cnt=numbers.count(i)
      if cnt>sec_cnt:
        sec_freq=i
        sec_cnt=cnt
print("sec freq:",sec_freq)
print("sec_cnt:",sec_cnt)          
