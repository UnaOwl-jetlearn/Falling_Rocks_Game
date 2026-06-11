import pygame, random,sys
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
player_speed = 0.2

rock_width = 50
rock_height = 50
rock_speed = 7

rocks = []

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

def main():
    global playerx,playery,rock_height,rock_width,x,y
    run = True
    player_rect = pygame.Rect(playerx,playery,player_width,player_height)
    
    while run:
        screen.fill("black")
        for i in pygame.event.get():
            if i.type == pygame.QUIT:
                run = False

        for i in rocks:
            pygame.draw.rect(screen,"blue",i)
        keypress = pygame.key.get_pressed()
        player_move(keypress)
        player_rect.x = playerx

        pygame.draw.rect(screen,"red",player_rect)
        pygame.display.update()
main()