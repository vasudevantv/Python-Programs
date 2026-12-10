# Write a program to search a word in a file and replace with another word
f1 = open("file1.txt", "r")
f2 = open("file2.txt", "w")
for line in f1:
	f2.write(line.replace("python","C"))
f1 = open("file1.txt", "w")
f2 = open("file2.txt", "r")
for line in f2:
  f1.write(line)
