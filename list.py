"""

#list
#syntax of list :
#l= []
#rint(type(l))
l = [12,13,14,15,16,17]
print(l)
#superpowers of list
#Hetrogeneous nature
#A list can store anykind of data type at the same time 
#Ex:
a = [12,34.2,"hello", [1,2,3],true,(1,2,3),print("hello")]

#ordered

a = [10,20,30,40,50]
#print (a)
#Mutable 
#You can change any value of list.
a = [10,20,3,40,50]
a[2] = 30
print(a)

#Duplicates
#list can store duplicate items

#a = [12,12,12,12,12,12]

#list traversing
a = [10,20,30,40,50]

#method 1 -> Travering over elements 

for i in a:
    print(i)

#method 2 -> iterating over index
for i in range(5):
    print(f"{i} -> {a[i]}")

"""

"""
#Append function
#Append function is used for adding any value in list.

a = [10,20,30,40]
a.append(50)
print(a)

#2
a = [10,20,30,40,]
a.append('hello')
print(a)

#copy functiom
#In copy function you can create another space for copy data where your changes will not applied on original copy.

a = [10,20,30,40]

b=a.copy
b[0]=1000
print(a)

#count function
#count function is used to count for specific value also it will check interger valse.
a = [10,10,10,20,20,20,20,20,30,40]
print(a.count(10))


#Extend function
#Ittrable is a thing where we can run loop.
#Where any ittrable yor can use extend function for adding multiple values with range. 

a=[10,20,30,40]
a.(range(100,1001,10001))
a.extend("hello")
"""
"""
#Index function
a=[20,30,40,10]
print(a.index(10))

#Insert functiom
#insert function is used to add elements on specifics position.
a= [10,20,30,40]
a.insert(20)
print(a)

#Pop function 
#pop function is used to remove any element at the specific index or position.
a=[10,20,30,40]
a.pop(10)
print(a)

#Reverse function
#Reverse function is used to reverse all elements.
a=[10,20,30,40]
a.reverse()
print(a)

#Sort function
#sort function is used 

a.sort(reverse=True)

"""
#Questions

#(1) Print list elements in reverse order
#a=[10,18,30,40,52,45,33,15]  (a=list)

#for loop always work on values and values start for 0.
"""
a=[10,18,30,40,52,45,33,15]
for i in range(len(a)-1,-1,-1):
    print(a(i))
"""
"""
a =[10,18,30,40,52,45,33,15]
b =[]

for i in range(len(a)-1,-1,-1):
    b.append(a[i])

if a==b:
    print("Palindromic lists")

else:
    print("not a palindromic lists")

#(2)FIND IT IS PARENDROME OR NOT
#last of the element will always len(list)-1 and first will 0 where last element of this list is len(a)-1 = 10.
a = [10,20,30,30,20,10]
b = len(a)-1
for i in range(0,len(a)//2):
    if a[i] == a[b]:
        b=b-1
    else:
        print("Not a parindrome")
        break
else:
    print("Parindrome")
"""

"""
#Mean of list Elements
#calculating the average of all elements in a list.
#Examoles
#input: [10,20,30,40]
#Output: Mean = 25.0

list = [1,2,3,4,5]
n = len(list)
sum = 0

for element in list:
    sum+=element
print(f"mean is {sum/n}")


"""

"""
#write a python program to remove duplicate elements from a list while keeping original order.
#Input : [1,2,2,3,1,4]
#Output : [1,2,3,4]
#Condition :don not use set().

num = [1,3,4,5,3,4,5]
res = [] 
for n in num:
    if n not in res:
        res.append(n)
print(res)
"""

def show():
    print("hello")
x = show()
print(x)

