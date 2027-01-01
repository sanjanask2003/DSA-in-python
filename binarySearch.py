def binary(a, low, high,t):
    mid = (high+low)//2
    if(a[mid]>t):
        return binary(a,low,mid-1,t)
    if(a[mid]<t):
        return binary(a,mid+1, high,t)
    if(a[mid]==t):
        return mid

ar = [10,20,30,40,50,52,55,56,57]
target = 40

result=binary(ar, 0,len(ar)-1, target)
print(result+1)
