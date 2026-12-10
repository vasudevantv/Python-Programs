# This program creates a list of dictionaries of monthly rainfall data for kerala from 1901 to 2018 (data given in csv file) and finds various rainfall statistics   #
# AUTHOR : VASUDEVAN T V #
# -----------------------#

# ALGORITHM
# 1. Create a list of dictionaries of monthly rainfall data for kerala for the period 1901 to 2018 from csv file
# 2. Find the total annual rainfall for the given year
# 3. Find the total winter rainfall for the specified year by adding the rainfalls of January and February
# 4. Find the total pre monsoon rainfall for the input year by adding the rainfalls of March, April and May
# 5. Find the total south west monsoon rainfall for the given year by adding the rainfalls of June, July, August and September
# 6. Find the total north east monsoon rainfall for the given year by adding the rainfalls of October, November and December
# 7. Display the monthly rainfall also for the given year
# 8. Display data not available for any other year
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
print "Enter the Year"
year = int(raw_input())
for item in monthly_rainfall_kerala:
  if item['Year']  == year:
    print "-------------------------------------------------------"
    print "Rainfall Statistics", year, "- Kerala (mm)" 
    print "-------------------------------------------------------"
    print "Annual Rainfall - ", sum( item.values() ) - item['Year']
    print "-------------------------------------------------------"
    print "Winter Rainfall (Jan - Feb) - ", item['Jan'] + item['Feb']
    print "Pre-Monsoon Rainfall (Mar - May) - ", item['Mar'] + item['Apr'] + item['May'] 
    print "South West Monsoon Rainfall (Jun - Sep) - ", item['Jun'] + item['Jul'] + item['Aug'] + item['Sep']
    print "North East Monsoon Rainfall (Oct - Dec) - ", item['Oct'] + item['Nov'] + item['Dec'] 
    print "-------------------------------------------------------"
    print "Rainfall-Jan", item['Jan']
    print "Rainfall-Feb", item['Feb']
    print "Rainfall-Mar", item['Mar']
    print "Rainfall-Apr", item['Apr']
    print "Rainfall-May", item['May']
    print "Rainfall-Jun", item['Jun']
    print "Rainfall-Jul", item['Jul']
    print "Rainfall-Aug", item['Aug']
    print "Rainfall-Sep", item['Sep']
    print "Rainfall-Oct", item['Oct']
    print "Rainfall-Nov", item['Nov']
    print "Rainfall-Dec", item['Dec']
    break                                                
else:                                                           
  print "Data not available"
