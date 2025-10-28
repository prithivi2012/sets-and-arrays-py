my_set={1,2,5,1,3,4,2}
print(my_set)
my_set1={6,7,"hellow,3.3"}
print("value before pop: ",my_set1)
my_set1.pop()
print("value after pop: ",my_set1)

my_set2={5,6,4,2,3,48,54,8,7}
my_set3={6,54,65,5,1,9,8}
set=my_set2.union(my_set3)
print(set)
set1=my_set2.intersection(my_set3)
print(set1)

import array as arr
a=arr.array('i',[1,2,35,6,3,2,1,5,8,5,6,2,3])
print("orginal array is",a)
num_count=a.count(2)
print("number 2 occured",num_count,"times")
a.reverse()
print(a)
