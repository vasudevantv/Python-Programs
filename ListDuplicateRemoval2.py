# Write a python program to remove duplicates from a list
list1 = [9,9,5,6,3,4,1,9,2,4,2]
print("Original List : ", list1)
list2 = []
for i in list1:
  if i not in list2:
    list2.append(i)
print("Duplicates Removed List : ", list2)
