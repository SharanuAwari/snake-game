from string import whitespace

import pygame
import random
pygame.mixer.init()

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
#def welcome():
    #exit_game = False
    #while not exit_game:
        #game_Window.fill(white)
        #text_screen("Welcome to Snakes", black, 200, 300)
        #for event in pygame.event.get():
            #if event.type == pygame.QUIT:
               # exit_game = True
        #pygame.display.update()
        #clock.tick(60)
pygame.mixer.music.load("beep.mp3")
pygame.mixer.music.play()

    #game loop
def game_loop():
    exit_game = False
    game_over = False
    snake_x = 100
    snake_y = 100
    velocity_x = 2
    velocity_y = 2

    food_x = random.randint(20, screen_width / 2)
    food_y = random.randint(20, screen_height / 2)
    score = 0
    init_velocity = 3
    snake_size = 20
    fps = 60

    clock = pygame.time.Clock()
    font = pygame.font.SysFont(None, 55)
   # with open("highscore.txt", "r") as f:
    #    highscor = f.read()

    def text_screen(text, color, x, y):
        screen_text = font.render(text, True, color)
        game_Window.blit(screen_text, [x, y])

    def plot_snake(game_Window, color, snk_list, snake_size):
        for x, y in snk_list:
            pygame.draw.rect(game_Window, color, [x, y, snake_size, snake_size])

    snk_list = []
    snk_length = 1
    while not exit_game:
        if game_over:
            game_Window.fill(white)
            text_screen("Game Over , Press Enter To Continue",red,100,300)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        game_loop()
        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity
                        velocity_y = 0
                    if event.key == pygame.K_DOWN:
                        velocity_y = init_velocity
                        velocity_x = 0
                    if event.key == pygame.K_UP:
                        velocity_y = -init_velocity
                        velocity_x = 0
                    if event.key == pygame.K_LEFT:
                        velocity_x = -init_velocity
                        velocity_y = 0
            snake_x = snake_x + velocity_x
            snake_y = snake_y + velocity_y

            if abs(snake_x - food_x) <15 and abs(snake_y -food_y) <15:
                score +=1
                print("score: ",score)
                text_screen("score:"+str(score * 1),red,5,5)
                food_x = random.randint(20, screen_width / 2)
                food_y = random.randint(20, screen_height / 2)
                snk_length +=5
            game_Window.fill(white)
            text_screen("score:"+str(score * 1), red, 5, 5)
            pygame.draw.rect(game_Window, red,[food_x, food_y, snake_size, snake_size])

            head = []
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)

            if len(snk_list)>snk_length:
                del snk_list[0]

            if head in snk_list[:-1]:
                game_over = True
                pygame.mixer.music.load("gameover.mp3")
                pygame.mixer.music.play()

            if snake_x<0 or snake_x>screen_width or snake_y<0 or snake_y>screen_height:
                game_over = True
                pygame.mixer.music.load("Collision.mp3")
                pygame.mixer.music.play()

                print("Game Over")


            #pygame.draw.rect(game_Window, black,[snake_x,snake_y,snake_size])
            plot_snake(game_Window, black,snk_list,snake_size)
        pygame.display.update()
        clock.tick(fps)
    pygame.quit()
    quit()
game_loop()
