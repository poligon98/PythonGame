import pygame
from pygame import Vector2
from pygame.font import Font
import random

def randomCoord(maxX, maxY,notCoords=[]):
    while True:
        randomX = random.randrange(maxX)
        randomY = random.randrange(maxY)
        randomCoord = Vector2(randomX, randomY)
        if randomCoord not in notCoords:
            break
    return randomCoord

def draw(coord, screen, size, sprite, borderRadius = 0):
    rect = pygame.Rect(coord.x*size, coord.y*size, size, size) # (startingX, startingY, lengthX, lengthY)
    pygame.draw.rect(screen, sprite, rect)

def getTextRect(textToDisplay: str, color, font = -1, center: Vector2 = -1):
    if type(font) != Font:
        font = Font("_assets/Arial.ttf", 20)
    text = font.render(textToDisplay, True, color)
    textRect = text.get_rect()
    if center != -1:
        textRect.center = center
    return text, textRect