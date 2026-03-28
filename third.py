from string import whitespace

import pygame
pygame.init()
#colors
white=(255,255,255)
red=(255,0,0)
black=(0,0,0)
screen_width = 900
screen_height = 600

game_Window = pygame.display.set_mode((screen_width, screen_height))

pygame.display.set_caption("SnakeWithSharanu")
pygame.display.update()

#generate specific variable
exit_game = False
game_over = False
snake_x = 350
snake_y = 350
snake_size = 200
fps = 30

clock = pygame.time.Clock()


#game loop
while not exit_game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit_game = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                snake_x = snake_x + 1
            if event.key == pygame.K_DOWN:
                snake_y = snake_y + 1
            if event.key == pygame.K_UP:
                snake_y = snake_y - 1
            if event.key == pygame.K_LEFT:
                snake_x = snake_x - 1

    game_Window.fill(red)
    pygame.draw.rect(game_Window, black,[snake_x,snake_y,snake_size,snake_size])
    pygame.display.update()
    clock.tick(fps)
pygame.quit()
quit()