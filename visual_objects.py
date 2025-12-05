# These are the classes that are used in this program.
# There are 2 classes, Month and DayBox which set up the calendar months and the date boxes that show the weather for each day.
# Claude AI used to help explain the .append method, get the drawing method for pygame correct, and the numbers to format the date boxes.
# Claude AI used to help explain the "in enumerate" method, screen.blit, import calendar, 
# as well as recomendations as to the best numbers to use wile drawing everything out.


# Extra resources used were: 
# https://realpython.com/python-classes/
# https://www.pygame.org/docs/ref/draw.html
# https://ryanstutorials.net/pygame-tutorial/pygame-shapes.php
#https://docs.python.org/3/library/csv.html


import pygame
import calendar

# Colors for drawing.
white = (255, 255, 255)
black = (0, 0, 0)


class DayBox:
    # A box that shows one day's weather.
    
    def __init__(self, date, tempHigh, tempLow, inchesOfRain):
        # Store date and weather data.
        self.date = date
        self.tempHigh = tempHigh
        self.tempLow = tempLow
        self.inchesOfRain = inchesOfRain
        
        # Position on screen.
        self.x = 0
        self.y = 0
    
    def setPosition(self, x, y):
        # Move box to new position.
        self.x = x
        self.y = y
    
    def draw(self, screen, font):
        # Draw the box with white background and black border.
        pygame.draw.rect(screen, white, (self.x, self.y, 120, 80))
        pygame.draw.rect(screen, black, (self.x, self.y, 120, 80), 1)
        
        # Show weather info if there's a date, which there should be
        if self.date:
            dayNumber = self.date.split('-')[2]
            screen.blit(font.render(dayNumber, True, black), (self.x + 5, self.y + 5))
            screen.blit(font.render(f"High: {self.tempHigh}", True, black), (self.x + 5, self.y + 25))
            screen.blit(font.render(f"Low: {self.tempLow}", True, black), (self.x + 5, self.y + 45))
            screen.blit(font.render(f"Rain: {self.inchesOfRain}", True, black), (self.x + 5, self.y + 65))


class Month:
    # A calendar month with all its days.
    
    def __init__(self, year, numberOfMonth, weatherData):


        # This stores the year (like 2024), the month number (1 for January, 2 for February etc),
        # and the month name (like March, etc.)


        self.year = year
        self.numberOfMonth = numberOfMonth
        self.nameOfMonth = calendar.month_name[numberOfMonth]
        self.dayBoxes = []
        self.x = 0
        self.y = 0
        
        # This creates all the day boxes for the month.
        self.createDayBoxes(weatherData)
    
    def createDayBoxes(self, weatherData):
        # This makes a day box for each day and makes all the weeks in the month from the calander import.
        
        weeks = calendar.monthcalendar(self.year, self.numberOfMonth)
        for week in weeks:
            weekBoxes = []
            
            # Go through each day in the week.
            for dayOfMonth in week:
                # If day is 0, it's an empty space (before the month starts or after it ends).
                if dayOfMonth == 0:
                    weekBoxes.append(DayBox("", "", "", ""))
                else:
                    # Create the date string, get weather data for this date
                    # and make a day box with the weather information
                    dateString = f"{self.year}-{self.numberOfMonth:02d}-{dayOfMonth:02d}"
                    weather = weatherData.get(dateString, {})
                    weekBoxes.append(DayBox(dateString, weather.get('TMAX', ''), 
                                            weather.get('TMIN', ''), weather.get('PRCP', '')))
            
            # Add this completed week to the month's day boxes.
            self.dayBoxes.append(weekBoxes)
    
    def setPosition(self, x, y):
        # Move the month and all its day boxes.
        # Set the month's position.
        self.x = x
        self.y = y
        
        # Start positioning day boxes below the title and day names (70 pixels down).
        currentY = y + 70
        
        # Position each day box in its appropriate column and row.
        # Also moves down to the next week (80 pixels per week).
        for week in self.dayBoxes:
            for i, dayBox in enumerate(week):
                dayBox.setPosition(x + i * 120, currentY)
            currentY += 80
    
    def draw(self, screen, titleFont, dayFont):
        # Draw the month name, day names, and all day boxes.
        # Draw the month name at the top.
        screen.blit(titleFont.render(self.nameOfMonth, True, black), (self.x, self.y))
        
        # Draw the day names (Mon, Tue, etc.) below the month name.
        dayNames = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        for i, name in enumerate(dayNames):
            screen.blit(dayFont.render(name, True, black), (self.x + i * 120 + 5, self.y + 40))
        
        # Draw all the day boxes for this month.
        for week in self.dayBoxes:
            for dayBox in week:
                dayBox.draw(screen, dayFont)
