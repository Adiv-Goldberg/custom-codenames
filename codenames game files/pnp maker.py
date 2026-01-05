""" 
author: Adiv Goldberg
date:
program:
1)
"""
# import the pygame module
import pygame, random, math

# will make it easier to use pygame functions
from pygame.draw import line, circle, rect
from random import randint
import os

# initializes the pygame module
pygame.init()
# Letter paper size in pixels at DPI: 8.5 x 11 inches
PPI = 300
SCREEN_X = int(8.5 * PPI)  # 816 pixels
SCREEN_Y = int(11 * PPI)   # 1056 pixels

# creates a screen variable of size 800 x 600
screen = pygame.display.set_mode([SCREEN_X,SCREEN_Y])

# controls the main game while loop
done = False

# sets the frame rate of the program
clock = pygame.time.Clock()

# colour variables, (R, G, B) from 0-255
WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
ORANGE = (255, 127, 0)

#CLASSES
        
        
        



# your FUNCTIONS go here
def load_images_from_folder(folder_path):
    images = {}
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            img_path = os.path.join(folder_path, filename)
            try:
                image = pygame.image.load(img_path).convert_alpha()
                images[filename] = image
            except pygame.error as e:
                print(e)
                print(f"Failed to load image: {img_path}")
    return list(images.values())

def resize_images(img, width, height):
    return pygame.transform.scale(img, (width, height))

def draw_bg():
    global WHITE, BLACK ,bleed_color, x_off, y_off, tcw, tch, rows, cols, card_width, card_height, margin
    screen.fill(WHITE)
    for row in range(rows):
        row_start = margin + y_off + row * (card_height + margin)
        row_end = row_start + card_height
        line(screen, BLACK, (0, row_start), (SCREEN_X, row_start), 3)
        line(screen, BLACK, (0, row_end), (SCREEN_X, row_end), 3)
        
    for col in range(cols):
        col_start = margin + x_off + col * (card_width + margin)
        col_end = col_start + card_width
        line(screen, BLACK, (col_start, 0), (col_start, SCREEN_Y), 3)
        line(screen, BLACK, (col_end, 0), (col_end, SCREEN_Y), 3)
        
    rect(screen, bleed_color, (x_off, y_off, tcw, tch))

# your GLOBAL variables go here
# card_width = float(input("width of card: "))
# card_height = float(input("height of card: "))
card_width = 2.83465
card_height = 1.88976

# Convert card dimensions from inches to pixels
card_width = int(card_width * PPI)
card_height = int(card_height * PPI)

# Get the images from the folder
#imgs_filepath = input("filepath of imgs: ")
imgs_filepath = r"C:\Users\adivg\Downloads\codenames\cb cards"
images = load_images_from_folder(imgs_filepath)

images = [resize_images(img, card_width, card_height) for img in images]

#margin = float(input("margin size: "))
margin = 0.25
margin *= PPI

page_num = 1

cols = int(SCREEN_X / (card_width + margin))
rows  = int(SCREEN_Y / (card_height + margin))

bleed_color = (144, 6, 0)

tcw = cols*(card_width + margin) + margin
tch = rows*(card_height + margin) + margin
x_off = SCREEN_X/2 - tcw/2
y_off = SCREEN_Y/2 - tch/2

# MAIN LOOP
pygame.display.set_caption("lesson:")

# makes the background the colour WHITE
draw_bg()

xMouse, yMouse = pygame.mouse.get_pos()
clicks = pygame.mouse.get_pressed()

key = pygame.key.get_pressed()

for i, img in enumerate(images):
    row = int(i / (cols))
    col = i % cols
    
    #modulate rows/cols
    row %= rows
    col %= cols
        
    if row == 0 and col == 0 and i != 0:
        pygame.image.save(screen, f"cards_front_{page_num}.png")
        page_num += 1
        #clear screen
        draw_bg()
        
    x = margin + col*(card_width + margin)
    y = margin + row*(card_height + margin)
    
    screen.blit(img, (x + x_off, y + y_off))
    pygame.display.flip()
    
pygame.image.save(screen, f"cards_front_{page_num}.png")
    
pygame.quit()