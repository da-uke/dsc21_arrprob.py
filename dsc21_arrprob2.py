from array import array
a=array('i',[1,0,2,4,999,3,3,5,2,999,2,4,3,0,999,0,1,0,1])
n=len(a)
lt=array('i',[0]*n)
rt=array('i',[0]*n)
lt[0]=a[0]
rt[n-1]=a[n-1]
for i in range(1,n):
    lt[i]=max(lt[i-1],a[i])
for i in range(n-2,-1,-1):
    rt[i]=max(rt[i+1],a[i])
water=0
for i in range(n):
    water+=min(lt[i],rt[i])-a[i]
print(water)
arr=array('i',[555,222,666,666,555,777,0,888,999,0,1234567])
n=len(arr)
profit=0
for i in range(1,n):
    
    profit+=arr[i]-arr[i-1]
    print(profit)
    
