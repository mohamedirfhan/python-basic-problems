a=10
b=20
print("before swapping ",a,b)
tem=a
a=b
b=tem
print("after swapping",a,b)

#without temproray variable
a=a+b
b=a-b
a=a-b
print("before swapping",a,b)