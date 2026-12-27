#Are They The Same 2280A- 1000 rating approach 1(buggy)
tc=int(input())
inp_1=list(map(int,input("Enter the value of n and k :").split()))
arr_a=list(map(int,input("Enter the value of array a :").split()))
arr_b=list(map(int,input("Enter the value of array b :").split()))
n=inp_1[0]
k=inp_1[1]
f1=False
f2=False
f3=False

print(n)
print(k)
print(arr_a)
print(arr_b)

for i in range(0,n,1):

  if arr_a[i] in arr_b:
    continue

  elif (arr_a[i]%2==0 and arr_b[i]%2==0) or (arr_a[i]%2!=0 and arr_b[i]%2!=0):

    f1=True


  elif arr_a[i]%2==0 and arr_b[i]%2!=0:
    if arr_a[i]<arr_b[i] and k%2!=0:

      while True:
        arr_a[i]=2*arr_a[i]+k
        if arr_a[i]==arr_b[i]:
          f2=True
          break
        elif arr_a[i]>arr_b[i]:
          f2=False
          break








  elif arr_a[i]%2!=0 and arr_b[i]%2==0:

    if arr_a[i]<arr_b[i] and k%2==0:

      while True:
        arr_a[i]=2*arr_a[i]+k
        if arr_a[i]==arr_b[i]:
          f3=True
          break
        elif arr_a[i]>arr_b[i]:
          f3=False
          break

if f1==True and f2==True and f3==True:
  print("YES")
else:
  print("NO")
