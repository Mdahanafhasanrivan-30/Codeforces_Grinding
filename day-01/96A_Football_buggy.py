#Football 96A -900 rating
inp=input()
count1=0
count2=0
if inp[1]=="1":
  count1+=1
else:
  count2+=1

for i in range(1,len(inp),1):
  if inp[i]=="1":
    count1+=1
    count2=0
  else:
    count2+=1
    count1=0

if count1>=7 or count2>=7:
  print("YES")
else:
  print("NO")
