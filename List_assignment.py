# 1 create an empty list called my_list
my_list =[]
# 2 append the following elements:
10,20,30,40
my_list.extend([10,20,30,40])
# 3 insert the value 15 at the second position in the second position(index 1)
my_list.insert(1,15)
# 4 Extend my_list with another list: [50, 60, 70].
my_list.extend([50,60,70])
# 5 Remove the last element from my_list.
my_list
my_list.pop()
# 7 Find and print the index of the value 30 
index_30 = my_list.index(30)
print("index of 30:",)
#Display the final list
print("final list:", my_list)