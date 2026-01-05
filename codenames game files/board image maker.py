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
class Board:
    def __init__(self, color_num, blacks, greens):
        """_summary_

        Args:
            color_num (_type_): _description_
            blacks (_type_): _description_
        """
        #set variables for board generation
        self.red_blues = color_num
        self.blues = 0
        self.reds = 0
        self.blacks = blacks
        self.greens = greens
        self.greys = 0
        self.first_is_blue = True
        self.main_bg = None
        self.reset()
        
        self.squares = []
        self.create_board()
        
    def go(self):
        """_summary_
        """
        self.reset()
        self.create_board()
        
    def create_board(self):
        """_summary_
        """
        squares = []
        
        for _ in range(self.blues):
            squares.append("B")
        for _ in range(self.reds):
            squares.append("R")
        for _ in range(self.blacks):
            squares.append("A")
        for _ in range(self.greys):
            squares.append("N")
        for _ in range(self.greens):
            squares.append("G")
            
        random.shuffle(squares)
        
        self.squares = []
        
        for i in range(5):
            self.squares.append(squares[i*5:(i+1)*5])
                    
    def reset(self):
        """_summary_
        """
        global blue_bg, red_bg, num_red_firsts, num_blue_firsts, max_saves
        if num_blue_firsts*2 >= max_saves:
            self.first_is_blue = False
        elif num_red_firsts*2 >= max_saves:
            self.first_is_blue = True
        else:
            self.first_is_blue = random.randint(0,1) == 1
        if self.first_is_blue:
            self.main_bg = blue_bg
        else:
            self.main_bg = red_bg
            
        if self.first_is_blue:
            self.blues = self.red_blues + 1
            self.reds = self.red_blues
        else:
            self.reds = self.red_blues + 1
            self.blues = self.red_blues
        self.greys = 25 - self.blues - self.reds - self.blacks - self.greens

# your GLOBAL variables go here
pygame.display.set_caption("code names board maker.")
#load bgs
blue_bg = pygame.image.load("C:/Users/adivg/Downloads/codenames/board_blue.png")
red_bg = pygame.image.load("C:/Users/adivg/Downloads/codenames/board_red.png")
if blue_bg.get_height() != red_bg.get_height() or blue_bg.get_width() != red_bg.get_width():
    done = True

#values for left most corner of each grid space
grid_xs = [159, 304, 449, 594, 739]
grid_ys = [162, 302, 442, 582, 722]

#load icons
icon_x = 129
icon_y = 128
blue_img = pygame.image.load("C:/Users/adivg/Downloads/codenames/blue_square.png")
blue_img = pygame.transform.scale(blue_img, (icon_x, icon_y))

red_img = pygame.image.load("C:/Users/adivg/Downloads/codenames/red_square.png")
red_img = pygame.transform.scale(red_img, (icon_x, icon_y))

black_img = pygame.image.load("C:/Users/adivg/Downloads/codenames/black_square.png")
black_img = pygame.transform.scale(black_img, (icon_x, icon_y))

green_img = pygame.image.load("C:/Users/adivg/Downloads/codenames/green_square.png")
green_img = pygame.transform.scale(green_img, (icon_x, icon_y))

#put icons in dict
icons = {"B":blue_img, "R":red_img, "A":black_img, "N":None, "G":green_img }

#keep track of which color went first more (to ensure 50/50)
num_red_firsts = 0
num_blue_firsts = 0

#set max saves
saves = 0
max_saves = int(input("set the number of boards you want to make: "))

#set board parameters
blue_red = int(input("how many pairs of red/blue cards (not including extra for first turn): "))
assasins = int(input("how many assasin cards: "))
greens = int(input("how many green cards: "))
board = Board(blue_red, assasins, greens)

print("click space (in the window) to run. ")
started = False

#set screen size to bg
SCREEN_X = blue_bg.get_width()
SCREEN_Y = blue_bg.get_height()
screen = pygame.display.set_mode([SCREEN_X,SCREEN_Y])

# MAIN LOOP
while not done:
    if started:
        # blit bg img
        screen.blit(board.main_bg, (0,0))

        #draw icons to screen for board
        for i, x in enumerate(grid_xs):
            for j, y in enumerate(grid_ys):
                img_type = board.squares[j][i]
                img = icons[img_type]
                if img is not None:
                    screen.blit(img, (x,y))
            
        #add 1 to save number
        saves += 1
        #keep track of who went first (ensure both go first 50/50)
        if board.main_bg == blue_bg:
            num_blue_firsts += 1
        else:
            num_red_firsts += 1
            
        #save image
        pygame.image.save(screen, f"board{saves}.png")
        
        #stop program if enough boards already made
        if saves >= max_saves:
            done = True
        
        #create unique board for next save
        board.go()

    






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