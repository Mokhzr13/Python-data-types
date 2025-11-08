#================================================list==========================================================
#Elements maintain their order.You can modify, add, or remove items.Can contain different data types (numbers, strings, other lists, etc.).

my_list = [1,2,3,True,'c',False,'hello']

print(len(my_list))

print(my_list)

#================================================tuple=======================================================

#Ordered,Unchangeable,Allow Duplicates

my_tuple = (1,2,3,True,'c',False,'world')

print(my_tuple)

print(len(my_tuple))

#if you want to create a tuple with only one item you need to add a comma after the item
my_2nd_tuple = ('mohammad',)

print(my_2nd_tuple)

print(len(my_2nd_tuple))

print(type(my_2nd_tuple))

print(my_tuple[-1])  #Negative means start from the end 

print(my_tuple[1:4]) #You can specify a range of indexes by specifying where to start and where to end the range.

print(my_tuple[:4])  #when you don't enter the first of range it will start with first item 

print(my_tuple[0:])  #when you don't enter the end of range it will start with the begin of range till the last item

#Now let's see how to change tuple

y = list(my_tuple)

y.append('orange')

y.remove(3)

my_tuple = tuple(y);

print(my_tuple)

z=('Nigga',)

my_tuple += z

print(my_tuple)

del my_2nd_tuple  #del keyword will delete the tuple completely

# #================================================dictionaries=======================================================

# my_dic = {}

#===================================================sets============================================================

#A set is a collection which is unordered, unchangeable,and unindexed

my_set = {'Banana','apple','Cherry','Cherry'}

print(my_set)

y = list (my_set)

y.append(3)

y.remove("Cherry")

my_set = set(y)

print(my_set)

my_set2 = {"Jack"}

print(my_set2)