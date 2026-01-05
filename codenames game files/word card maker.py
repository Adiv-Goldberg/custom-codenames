"""
Author: Adiv Goldberg
Date: June 21, 2025
Program: Codenames Board Generator with Pygame

This program utilizes Pygame to procedurally generate and save images
of Codenames game boards. It shuffles the positions of red, blue,
black (assassin), and neutral squares, varying the starting team
(blue or red) across generations.
"""
# import the pygame module
import pygame, random
# initializes the pygame module
pygame.init()

# controls the main game while loop
done = False

# sets the frame rate of the program
clock = pygame.time.Clock()

#CLASSES
class Card:
    def __init__(self, word_list):
        #set variables for board generation
        self.word_list = word_list
        self.index = 0
        self.word = self.word_list[self.index].upper()
        
    def go(self):
        """_summary_
        """
        self.reset()
                    
    def reset(self):
        """_summary_
        """
        if self.index + 1 < len(self.word_list):
            self.index += 1
        self.word = self.word_list[self.index].upper()

# your GLOBAL variables go here
pygame.display.set_caption("code names word card maker.")
#load bg
bg = pygame.image.load("C:/Users/adivg/Downloads/codenames/word card.png")
font = pygame.font.Font("C:/Users/adivg/Downloads/codenames/Montserrat-Bold.ttf", 110)

#open class
word_list = ["Saba ", "lamb", "Egypt", "sisters", "Dr. Geft", "Nono", "Nona", "muffins", "pretty", "fashion", "Lulu Lemon ", "math", "teacher", "calendar ", "chocolate", "coffee", "starbucks", "hazelnut", "gelato", "subaru", "ribs ", "Toy Town", "games ", "squash ", "black ", "purple", "Ortensia", "manicure", "Goli", "kind", "thoughtful ", "organized ", "Deerhurst", "bagel", "cheese", "clean", "vim", "Josephine ", "chamsa", "ayin harah", "mother", "tongue ", "spinach", "triangles ", "ravioli ", "gnocchi ", "Mayfair", "Yorkdale ", "family", "Coreydale", "earrings ", "loving ", "generous ", "Manhang ", "cook", "Grandma ", "Agnes", "Uber ", "simple", "dinner", "Sheli's ", "shopping", "Balmoral ", "phone", "tehilim", "siddur", "dentist", "breadmaker", "chavruta", "gemara", "Youtube", "engineer", "doctor", "baseball", "physiotherapy", "blue", "yo yo", "candy", "hot wheels", "thomas", "train", "foosball", "number", "blocks", "hair", "glasses", "Thornhill", "Netivot", "orchid", "Shabbat", "wine", "farmy", "spa", "Arizona", "San Diego", "Los Angelos", "Toronto", "McHenry", "Miami", "pool", "beach", "Hacks"]
card = Card(word_list)

#set max saves
saves = 0
max_saves = len(word_list)

#set screen size to bg
SCREEN_X = bg.get_width()
SCREEN_Y = bg.get_height()
screen = pygame.display.set_mode([SCREEN_X,SCREEN_Y])

WHITE = (255,255,255)
# MAIN LOOP
while not done:
    # blit bg img
    screen.blit(bg, (0,0))

    #draw text
    text = "text"
    label = font.render(card.word, True, WHITE)
    screen.blit(label, (SCREEN_X*0.5 - 0.5*label.get_width(), SCREEN_Y*0.5 - 0.5*label.get_height()))
        
    #add 1 to save number
    saves += 1
        
    #save image
    pygame.image.save(screen, f"card{saves}.png")
    
    #stop program if enough boards already made
    if saves >= max_saves:
        done = True
    
    #create unique board for next save
    card.go()








    # allow x button to close window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                started = True
        

    # this line draws everything into the window all at once
    pygame.display.flip()
    # this line limits the frames per second to 60
    clock.tick(60)
    
pygame.quit()