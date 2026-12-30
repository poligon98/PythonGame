from pygame.math import Vector2
from utils import randomCoord

class Snake:
    color = (88, 99, 255)
    direction = Vector2(1, 0) # To the right first
    def __init__(self, cellSize=25, numCellsHigh=25, numCellsWide=20):
        self.startCoord = randomCoord(numCellsWide - 4, numCellsHigh)
        self.body = [Vector2(self.startCoord.x + 3 - i, self.startCoord.y) for i in range(4)]
        self.size = cellSize

class Apple:
    color = (255, 0, 20) # red
    def __init__(self, snakeCoords, cellSize=25, numCellsHigh=25, numCellsWide=20):
        self.size = cellSize
        while True:
            self.coord = randomCoord(numCellsWide, numCellsHigh)
            if self.coord not in snakeCoords:
                break

