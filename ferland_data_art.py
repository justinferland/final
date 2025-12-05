#This runs the program and uses the visual_objects file.
#Claud Ai used to help import the visual_objects file correctly.
#Claud AI used to get the main program loop formatted correctly, and understand scrolloffest and mousewheel. 
#re-freshers from:
#https://www.w3schools.com/python/python_class_init.asp
#https://coderivers.org/blog/init-function-in-python/
#https://pythonguild.dev/tutorial/control-flow/while-loop


import csv
import pygame
import os
from visual_objects import *

# pygame dimensions
screenWidth = 900
screenHeight = 700

# Colors
white = (255, 255, 255)
black = (0, 0, 0)
lightBlue = (173, 216, 230)


def main():
    #this brings up the pygame window
    pygame.init()
    screen = pygame.display.set_mode((screenWidth, screenHeight))
    pygame.display.set_caption("Weather Calendar 2024")
    clock = pygame.time.Clock()
    
    # this makes it the arial font
    titleFont = pygame.font.SysFont("Arial", 32, bold=True)
    dayFont = pygame.font.SysFont("Arial", 16)
    
    # Load weather data from CSV file in same space on computer as the other files are stored.
    weatherData = {}
    csv_path = os.path.join(os.path.dirname(__file__), 'boulder.csv')
    with open(csv_path) as file:
        reader = csv.DictReader(file)
        for row in reader:
            weatherData[row['DATE']] = row
    
    # Creates 12 months.
    months = [Month(2024, monthNum, weatherData) for monthNum in range(1, 13)]
    
    scrollOffset = 0
    
    #program while loop.
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEWHEEL:
                scrollOffset += event.y * 40
                scrollOffset = min(scrollOffset, 0)
        
        # This fills the pygame screen with the calendar for the data to be used.
        screen.fill(lightBlue)
        yPosition = scrollOffset + 20
        for month in months:
            month.setPosition(20, yPosition)
            month.draw(screen, titleFont, dayFont)
            yPosition += 550
        
       
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()


# This runs the whole program.
if __name__ == "__main__":
    main()