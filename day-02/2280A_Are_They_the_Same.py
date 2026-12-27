#Are They The Same 2280A- 1000 rating approach 2(correct)

tc=int(input())
for _ in range(tc):
  inp_1=list(map(int,input().split()))
  arr_a=list(map(int,input().split()))
  arr_b=list(map(int,input().split()))
  n=inp_1[0]
  k=inp_1[1]
  f1=True
  f2=True
  f3=True


  arr_a.sort(key=lambda x: x%2)
  arr_b.sort(key=lambda x: x%2)

  for i in range(0,n,1):



    if (arr_a[i]%2==0 and arr_b[i]%2==0) or (arr_a[i]%2!=0 and arr_b[i]%2!=0):

      f1=True

    elif arr_a[i]%2==0 and arr_b[i]%2!=0:
      if k%2!=0:

        while True:
          arr_a[i]=2*arr_a[i]+k
          if arr_a[i]%2==arr_b[i]%2:
            f2=True
            break
          elif arr_a[i]>arr_b[i]:
            f2=False
            break
      else:
        f2=False

    elif arr_a[i]%2!=0 and arr_b[i]%2==0:

      if k%2==0:

        while True:
          arr_a[i]=2*arr_a[i]+k
          if arr_a[i]%2==arr_b[i]%2:
            f3=True
            break
          elif arr_a[i]>arr_b[i]:
            f3=False
            break
      else:
        f3=False

  if f1==True and f2==True and f3==True:
    print("YES")
  else:
    print("NO")
