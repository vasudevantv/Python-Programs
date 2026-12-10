# Write a program to count number of lines in a file
count = 0
inputFile = open("file1.txt", "r")
for line in inputFile:
	count = count + 1
print("Number of Lines:", count)
