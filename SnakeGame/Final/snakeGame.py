import pygame
import sys
from pygame.math import Vector2
from pygame.font import Font
from model import Snake, Apple, Buttons
from grid import Grids
from utils import draw
from utils import getTextRect
from enum import Enum
import time

pygame.init()

class ScreenState(Enum):
    START = 1
    MAIN = 2

class SnakeGame:
    def __init__(self):
        # Creating Display
        self.cellSize = 25 # How wide will each square be
        self.numCellsHigh = 25 # How high the screen be (in number of cells)
        self.numCellsWide = 20 # How high the screen be (in number of cells)
        self.screenHeight = self.cellSize * self.numCellsHigh 
        self.screenWidth = self.cellSize * self.numCellsWide

        self.screen = pygame.display.set_mode((self.screenWidth, self.screenHeight))
        pygame.display.set_caption("Snake Game") # Name of the game

        self.clock = pygame.time.Clock()
        self.gameSpeed = 10 #in fps

        # Font
        self.Buggiesfont50 = Font("_assets/Buggies.ttf", 50) # Font(location, size)
        self.Buggiesfont30 = Font("_assets/Buggies.ttf", 30)
        self.Buggiesfont100 = Font("_assets/Buggies.ttf", 100)

        # Screen State
        self.screenState = ScreenState.START
   
    # Input Handling
    def inputHandling(self):
        for event in pygame.event.get():
            # Escape Key
            if event.type == pygame.KEYDOWN:
                if event.key == (pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()

            if self.screenState == ScreenState.START:
                left, middle, right = pygame.mouse.get_pressed()
                if self.startButton.checkForClick(Vector2(pygame.mouse.get_pos()[0], pygame.mouse.get_pos()[1])):
                    if left:
                        self.onStartButtonClick()
                    else:
                        self.startButton.onHover()
                else:
                    self.startButton.onNotHover()
                    self.settingButton.onNotHover()
                    self.quitButton.onNotHover()

            elif self.screenState == ScreenState.MAIN:
                if (event.type == pygame.KEYDOWN):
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

    # Prepare for main game
    def startMainGame(self):
        # Load in the grid and the models
        self.snake = Snake()
        self.apple = Apple(self.snake.body)
        self.grids = Grids()
        # Score
        self.score = 0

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

    def startScreen(self):
        # Starting Screen
        self.background = (130, 117, 247)
        self.backgroundRect = pygame.Rect(0, 0, self.screenWidth, self.screenHeight) # (startingX, startingY, lengthX, lengthY)
        pygame.draw.rect(self.screen, self.background, self.backgroundRect)

        self.startButton = Buttons(
            text = "Start Game",
            color = (255, 255, 255),
            size = Vector2(150, 50),
            position = Vector2(self.screenWidth/2 - 75, self.screenHeight/2 - 25 - 50),
            textColor = (0, 0, 0),
            hoverColor = (240, 240, 240),
            font = self.Buggiesfont30,
            borderRadius = 5
        )
        
        self.settingButton = Buttons(
            text = "Settings",
            color = (255, 255, 255),
            size = Vector2(150, 50),
            position = Vector2(self.screenWidth/2 - 75, self.screenHeight/2 + 35 - 50),
            textColor = (0, 0, 0),
            hoverColor = (240, 240, 240),
            font = self.Buggiesfont30,
            borderRadius = 5
        )

        self.quitButton = Buttons(
            text = "Quit",
            color = (255, 255, 255),
            size = Vector2(150, 50),
            position = Vector2(self.screenWidth/2 - 75, self.screenHeight/2 + 95 - 50),
            hoverColor = (240, 240, 240),
            textColor = (0, 0, 0),
            font = self.Buggiesfont30,
            borderRadius = 5
        )

    # Display on screen
    def displayScreen(self):
        self.text, self.textRect = getTextRect(f"Score: {self.score}", color= (0, 0, 0), font = self.Buggiesfont50, center= Vector2(75, 50))
        self.displayGame()
        self.screen.blit(self.text, self.textRect)
        pygame.display.update()
        
    def displayGame(self):
        for i, gridRow in enumerate(self.grids.coords):
            for j, grid in enumerate(gridRow):
                draw(Vector2(i, j), self.screen, grid.size, grid.color)
        for coord in self.snake.body:
            draw(coord, self.screen, self.snake.size, self.snake.color)
        draw(self.apple.coord, self.screen, self.apple.size, self.apple.color)
        
    def displayStartScreen(self):
        self.startButton.draw(self.screen)
        self.settingButton.draw(self.screen)
        self.quitButton.draw(self.screen)
        pygame.display.update()

    def onStartButtonClick(self):
        self.screenState = ScreenState.MAIN
        self.startMainGame()
        self.countDown()

    def countDown(self):
        for i in range(3, 0, -1):
            countDownText, countDownTextRect = getTextRect(str(i), color=(240, 240, 240), font=self.Buggiesfont100, center=(self.screenWidth/2, self.screenHeight/2))
            self.displayGame()
            self.screen.blit(countDownText, countDownTextRect)
            pygame.display.update()
            time.sleep(1)
    

if __name__ == "__main__":
    game = SnakeGame()
    game.startScreen()
    while True:
        game.inputHandling()
        if game.screenState == ScreenState.START:
            game.displayStartScreen()
        elif game.screenState == ScreenState.MAIN:
            game.gameProcess()
            game.displayScreen()
            game.clock.tick(game.gameSpeed)

