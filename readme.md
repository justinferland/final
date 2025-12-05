Weather Calendar Data For The Year 2024

This program takes a csv file that has weather data from 2024 and displays it in a calander format so that it is much easier for a person to read.
it relies on three files to work: visual_objects, ferland_data_art, and the csv file contains the data, boulder.csv

visual_objects.py
This file contains the class definitions for the calendar visualization. It has two classes: DayBox which represents each day and displays the weather data (high/low temperature and rainfall).The second class is "Month", which organizes all the days in a month into a calendar grid. This file is imported by the main program and doesn't run on its own, it only defines the classes. 

ferland_data_art.py
This is the main program file that runs the program. It imports the classes from visual_objects, reads weather data from the csv file, makess 12 Month objects (one for each month of 2024), and displays them. To use it, make sure visual_objects.py and boulder.csv are in the same folder on your computer.


 boulder.csv
 THis is the data being used. it has columns for DATE, TMAX (high temperature), TMIN (low temperature), and PRCP (precipitation/rainfall). 


