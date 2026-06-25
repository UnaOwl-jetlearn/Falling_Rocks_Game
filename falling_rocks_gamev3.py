import pygame,random,sys,time
pygame.init()

screen_width = 800
screen_height = 800
screen = pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Avoid The Rocks")

run = True
clock = pygame.time.Clock() # This clock is for controlling the frame rate

player_width = 70
player_height = 70
playerx = 400
playery = 720
player_speed = 7

rock_width = 50
rock_height = 50
rock_speed = 5

rocks = []

score = 0

def create_rock():
    x = random.randrange(10,790)
    y = -rock_height
    return pygame.Rect(x,y,rock_width,rock_height)

def player_move(keypress):
    global playerx,playery
    if keypress[pygame.K_LEFT]:
        playerx -= player_speed
    if keypress[pygame.K_RIGHT]:
        playerx += player_speed
        
#def score_text():
   # global score
    
   # pygame.display.update()

def main():
    global playerx, playery, rocks, score

    run = True
    game_over = False
    font = pygame.font.SysFont("arial", 40)

    while run:
        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        player_rect = pygame.Rect(playerx, playery, player_width, player_height)

        if game_over == False:
            if random.randint(1, 30) == 1:
                rocks.append(create_rock())

            for rock in rocks:
                rock.y += rock_speed
                pygame.draw.rect(screen, "grey", rock)

                if player_rect.colliderect(rock):
                    game_over = True

            for rock in rocks[:]:
                if rock.y > screen_height:
                    score += 1
                    rocks.remove(rock)

            keypress = pygame.key.get_pressed()
            player_move(keypress)

            pygame.draw.rect(screen, "red", player_rect)

            score_text = font.render("Score: " + str(score), True, "white")
            screen.blit(score_text, (20, 20))

        else:
            screen.fill("red")
            gameover_text = font.render("Game Over!", True, "black")
            screen.blit(gameover_text, (300, 300))

        pygame.display.update()
        clock.tick(60)

main()
pygame.quit()