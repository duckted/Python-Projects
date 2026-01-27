import pygame
pygame.init()

screen = pygame.display.set_mode((400,400))
pygame.display.set_caption("First game")

x=50
y=50
width=40
height=60
vel=5

run = True

while run:
    pygame.time.delay(100)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    pygame.draw.rect(screen, "blue", (x,y,width,height))


pygame.quit()