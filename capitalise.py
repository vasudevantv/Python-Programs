# Write a program to capitalise each word in a file
inputFile = open("file1.txt", "r")
outputFile = open("file2.txt", "w")
for line in inputFile:
  outputFile.write(line.upper())
