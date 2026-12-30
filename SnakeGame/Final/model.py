from pygame.math import Vector2
import pygame
from utils import randomCoord
from utils import getTextRect

class Snake:
    color = (88, 99, 255)
    direction = Vector2(1, 0) # To the right first
    previousCoordinate = Vector2(0, 0)
    def __init__(self, cellSize=25, numCellsHigh=25, numCellsWide=20):
        self.startCoord = randomCoord(numCellsWide - 4, numCellsHigh)
        self.body = [Vector2(self.startCoord.x + 3 - i, self.startCoord.y) for i in range(4)]
        self.size = cellSize

    def moveSnake(self):
        self.body.insert(0, Vector2(self.body[0].x + self.direction.x, self.body[0].y + self.direction.y))
        self.previousCoordinate =  self.body.pop(len(self.body)-1)

    def detectBorderCollision(self, numCellsHigh=25, numCellsWide=20):
        for coord in self.body:
            if coord.x > numCellsWide or coord.x < 0 or coord.y > numCellsHigh or coord.y < 0:
                return True
        return False
    
    def detectSelfCollision(self):
        head = self.body[0]
        for coord in self.body[1: ]:
            if head == coord:
                return True
        return False
    
    def extendLength(self):
        self.body.append(self.previousCoordinate)

class Apple:
    color = (255, 0, 20) # red
    scoreChange = 1
    def __init__(self, snakeCoords, cellSize=25, numCellsHigh=25, numCellsWide=20):
        self.size = cellSize
        self.randomiseAppleCoord(numCellsWide, numCellsHigh, snakeCoords)
        
    def randomiseAppleCoord(self, numCellsWide, numCellsHigh, snakeCoords):
        while True:
            coord = randomCoord(numCellsWide, numCellsHigh)
            if coord not in snakeCoords:
                break
        self.coord = coord

class Buttons:
    def __init__(self, color, textColor, font, size, position, text, hoverColor,  borderRadius = 0):
        self.notHoverColor = color
        self.hoverColor = hoverColor
        self.color = color
        self.topLeftPos = position
        self.size = size
        self.borderRadius = borderRadius
        self.buttonText = ButtonText(text, textColor, font, Vector2(position.x + size.x/2, position.y + size.y/2))
    
    def draw(self, screen):
        rect = pygame.Rect(self.topLeftPos.x, self.topLeftPos.y, self.size.x, self.size.y) # (startingX, startingY, lengthX, lengthY)
        pygame.draw.rect(screen, self.color, rect, border_radius = self.borderRadius)
        screen.blit(self.buttonText.text, self.buttonText.textRect)

    def checkForClick(self, coordClick):
        if coordClick.x >= self.topLeftPos.x and coordClick.x <= self.topLeftPos.x + self.size.x and coordClick.y >= self.topLeftPos.y and coordClick.y <= self.topLeftPos.y + self.size.y:
            return True
        else:
            return False
        
    def onHover(self):
        self.color = self.hoverColor
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
        
    def onNotHover(self):
        self.color = self.notHoverColor
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)

class ButtonText:
    def __init__(self, text, color, font, center):
        self.text, self.textRect = getTextRect(text, color= color, font = font, center= center)

    
    


