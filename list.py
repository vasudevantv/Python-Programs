# This program creates a list of numbers, finds the minimum and maximum values of the list and displays the size of the list #
# AUTHOR : VASUDEVAN T V #
# -----------------------#

# ALGORITHM
# 1. Enter the numbers of the list
# 2. Find the minimum value of the list
# 3. Find the maximum value of the list 
# 4. Find the size of the list

list1 = eval(raw_input("Enter numbers of the list:"))   # eval() is used for evaluating python expressions
print "Minimum value of the list:", min(list1)
print "Maximum value of the list:", max(list1)
print "Size of the list:", len(list1)
