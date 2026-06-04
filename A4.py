#tuple methods
tup=()
print(tup)

#using list
l1=[1,2,3,4,5,6]
print(tuple(l1))
tuple=(5,"welcome",6,7,"python")
print(tup)

#creating tuple with nested tuples
tup1=(0,1,2,3,4)
tup2=("ds","python")
tup3=(tup1,tup2)
print(tup3)

#creating tuple with reapition
tuple=('python')*3
print(tuple,)
n=5
for i in range(int(n)):
    tuple=(tuple,)
    print(tuple)