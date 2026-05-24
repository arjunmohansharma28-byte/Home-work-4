import pygame
pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("My First Game")
font = pygame.font.SysFont("freesansbold", 36)
running = True
while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((0, 250, 233))
    mytext = font.render("My First Game!", True, (0, 0, 0))
    screen.blit(mytext, (170, 180))
    pygame.display.flip()
pygame.quit()