# This program creates a list of dictionaries of monthly rainfall data for kerala from 1901 to 2018 (data given in csv file) and finds various rainfall statistics   #
# AUTHOR : VASUDEVAN T V #
# -----------------------#

# ALGORITHM
# 1. Create a list of dictionaries of monthly rainfall data for kerala for the period 1901 to 2018 from csv file
# 2. List the rainfall for every year
# 3. Find the highest rainfall and its year
# 4. Find the lowest rainfall and its year

import csv 							# import csv module
reader = csv.DictReader(open('rainfall.csv'))		# opens the csv file ( csv file contains only string values ) and read it as a dictionary
monthly_rainfall_kerala = []				# create an empty list
for line in reader:					       # append dictionaries one by one to the list (each line is a dictionary)
	monthly_rainfall_kerala.append(line)
for item in monthly_rainfall_kerala:		       # iterate over keys in this dictionary
  for key, value in item.iteritems():		# iterate over keys and values in this dictionary
    if key == 'Year':				
      item[key] = int(value)		# change the data types of values from string to integer (for year) 
    else:
      item[key] = float(value)		# change the data types of values from string to float (for others) 

highest_rainfall = 0

print "Year", "Rainfall(in mm)"					# print rainfall for each year
print "----", "---------------"

for item in monthly_rainfall_kerala:
  annual_rainfall = sum( item.values() ) - item['Year']
  print item['Year'], annual_rainfall			
  if annual_rainfall > highest_rainfall:			# calculate and print highest rainfall and its year
    highest_rainfall = annual_rainfall
    highest_rainfall_year = item['Year']

print "highest rainfall:", highest_rainfall, "mm in", highest_rainfall_year

lowest_rainfall = highest_rainfall				# calculate and print lowest rainfall and its year

for item in monthly_rainfall_kerala:
  annual_rainfall = sum( item.values() ) - item['Year']
  if annual_rainfall < lowest_rainfall:			
    lowest_rainfall = annual_rainfall
    lowest_rainfall_year = item['Year']

print "lowest rainfall:", lowest_rainfall, "mm in", lowest_rainfall_year
