import pygame
import random

# Phase 1: Setup and Window Initialization
pygame.init()

# Define Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (213, 50, 80)
GREEN = (0, 255, 0)
BLUE = (50, 153, 213)

# Create the Display
width = 800
height = 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Snake Game')

# Phase 4: Scoring and Speed (Setup)
clock = pygame.time.Clock()
base_speed = 15

# Fonts
font_style = pygame.font.SysFont("bahnschrift", 25)
score_font = pygame.font.SysFont("comicsansms", 35)

def print_score(score):
    value = score_font.render("Your Score: " + str(score), True, WHITE)
    screen.blit(value, [0, 0])

def draw_snake(block_size, snake_list):
    for x in snake_list:
        pygame.draw.rect(screen, GREEN, [x[0], x[1], block_size, block_size])

def message(msg, color):
    mesg = font_style.render(msg, True, color)
    screen.blit(mesg, [width / 6, height / 3])

def game_loop():
    game_over = False
    game_close = False

    # Phase 2: Define Snake Properties
    block_size = 20
    x1 = width / 2
    y1 = height / 2

    x1_change = 0
    y1_change = 0

    # Phase 3: Snake List
    snake_list = []
    length_of_snake = 1

    # Phase 3: Spawn Food
    foodx = round(random.randrange(0, width - block_size) / float(block_size)) * float(block_size)
    foody = round(random.randrange(0, height - block_size) / float(block_size)) * float(block_size)

    while not game_over:

        while game_close == True:
            screen.fill(BLACK)
            message("You Lost! Press C-Play Again or Q-Quit", RED)
            print_score(length_of_snake - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()
                elif event.type == pygame.QUIT:
                    game_over = True
                    game_close = False

        # Phase 2: Handle Keyboard Input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                # Prevent snake from moving in the opposite direction
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -block_size
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = block_size
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -block_size
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = block_size
                    x1_change = 0

        # Phase 3: Collision Detection * With Walls
        if x1 >= width or x1 < 0 or y1 >= height or y1 < 0:
            game_close = True
        
        # Phase 2: Update Position
        x1 += x1_change
        y1 += y1_change
        screen.fill(BLACK)
        
        # Draw Food
        pygame.draw.rect(screen, RED, [foodx, foody, block_size, block_size])
        
        snake_Head = []
        snake_Head.append(x1)
        snake_Head.append(y1)
        snake_list.append(snake_Head)
        
        if len(snake_list) > length_of_snake:
            del snake_list[0]

        # Phase 3: Collision Detection * With Self
        for x in snake_list[:-1]:
            if x == snake_Head:
                game_close = True
        
        # Phase 2: Draw the Snake
        draw_snake(block_size, snake_list)
        
        # Display Score
        print_score(length_of_snake - 1)

        pygame.display.update()

        # Phase 3: Collision Detection * With Food
        if x1 == foodx and y1 == foody:
            foodx = round(random.randrange(0, width - block_size) / float(block_size)) * float(block_size)
            foody = round(random.randrange(0, height - block_size) / float(block_size)) * float(block_size)
            length_of_snake += 1

        # Phase 4: Increasing Difficulty
        current_speed = base_speed + (length_of_snake - 1) // 5

        # Phase 4: Control the FPS
        clock.tick(current_speed)

    pygame.quit()
    quit()

if __name__ == "__main__":
    game_loop()
