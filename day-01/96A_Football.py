#Football 96A -900 rating approach 2

inp=input()
count=0
for i in range(0,len(inp)-1,1):
  if inp[i]==inp[i+1]:
    count+=1
  elif count<6:
    count=0
if count>=6:
  print("YES")
else:
  print("NO")
