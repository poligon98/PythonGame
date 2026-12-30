import pygame
import sys
from pygame.math import Vector2
from pygame.font import Font
from model import Snake, Apple, Buttons
from grid import Grids
from utils import draw
from utils import getTextRect

pygame.init()

class SnakeGame:
    def __init__(self):
        # Creating Display
        self.cellSize = 25 # How wide will each square be
        self.numCellsHigh = 25 # How high the screen be (in number of cells)
        self.numCellsWide = 20 # How high the screen be (in number of cells)
        self.screenHeight = self.cellSize * self.numCellsHigh 
        self.screenWidth = self.cellSize * self.numCellsWide

        self.screen = pygame.display.set_mode((self.screenWidth, self.screenHeight))
        self.background = (130, 117, 247) # This will be the background of the start screen
        pygame.display.set_caption("Snake Game") # Name of the game

        self.clock = pygame.time.Clock()
        self.gameSpeed = 10 #in fps

        # Load in the grid and the models
        self.snake = Snake()
        self.apple = Apple(self.snake.body)
        self.grids = Grids()

        # Score
        self.score = 0
        self.Buggiesfont50 = Font("_assets/Buggies.ttf", 50) # Font(location, size)
        self.Buggiesfont30 = Font("_assets/Buggies.ttf", 30)
   
    # Input Handling
    def inputHandling(self):
        for event in pygame.event.get():
            if (event.type == pygame.KEYDOWN):
                # 0 -- Quit
                if event.key == (pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()
                # ASWD
                if self.snake.direction.x != 0:
                    if event.key == (pygame.K_w):
                        self.snake.direction = Vector2(0, -1)
                    elif event.key == (pygame.K_s):
                        self.snake.direction = Vector2(0, 1)
                if self.snake.direction.y != 0:
                    if event.key == (pygame.K_a):
                        self.snake.direction = Vector2(-1, -0)
                    elif event.key == (pygame.K_d):
                        self.snake.direction = Vector2(1, 0)
                # Click on the screen
                elif event.key == pygame.BUTTON_LEFT:
                    break
            elif (event.type == pygame.QUIT):
                pygame.quit()
                sys.exit()

    # Game Process
    def gameProcess(self):
        self.snake.moveSnake()
        if self.snake.detectBorderCollision() or self.snake.detectSelfCollision():
            print("GAME OVER!!!")
            pygame.quit()
            sys.exit()

        if self.snake.body[0] == self.apple.coord:
            self.score += self.apple.scoreChange
            print("Score: " + str(self.score))
            self.apple.randomiseAppleCoord(self.numCellsWide, self.numCellsHigh, self.snake.body)
            self.snake.extendLength()

    # Display on screen
    def displayScreen(self):
        self.text, self.textRect = getTextRect(f"Score: {self.score}", color= (0, 0, 0), font = self.Buggiesfont50, center= Vector2(75, 50))
        for i, gridRow in enumerate(self.grids.coords):
            for j, grid in enumerate(gridRow):
                draw(Vector2(i, j), self.screen, grid.size, grid.color)
        for coord in self.snake.body:
            draw(coord, self.screen, self.snake.size, self.snake.color)
        draw(self.apple.coord, self.screen, self.apple.size, self.apple.color)
        self.screen.blit(self.text, self.textRect)
        
        pygame.display.update()

    # Game Loop
    def gameLoop(self):
        self.inputHandling()
        self.gameProcess()
        self.displayScreen()
        self.clock.tick(self.gameSpeed)

    # Starting Screen
    def startScreen(self):
        self.backgroundRect = pygame.Rect(0, 0, self.screenWidth, self.screenHeight) # (startingX, startingY, lengthX, lengthY)
        pygame.draw.rect(self.screen, self.background, self.backgroundRect)

        self.startButton = Buttons(
            text = "Start Game",
            color = (255, 255, 255),
            size = Vector2(150, 50),
            position = Vector2(self.screenWidth/2 - 75, self.screenHeight/2 - 25 - 50),
            textColor = (0, 0, 0),
            font = self.Buggiesfont30,
            borderRadius = 5
        )
        
        self.settingButton = Buttons(
            text = "Settings",
            color = (255, 255, 255),
            size = Vector2(150, 50),
            position = Vector2(self.screenWidth/2 - 75, self.screenHeight/2 + 35 - 50),
            textColor = (0, 0, 0),
            font = self.Buggiesfont30,
            borderRadius = 5
        )
        
    def displayStartScreen(self):
        self.startButton.draw(self.screen)
        self.settingButton.draw(self.screen)
        pygame.display.update()   

if __name__ == "__main__":
    game = SnakeGame()
    game.startScreen()
    while True:
        game.displayStartScreen()
        # game.gameLoop()

