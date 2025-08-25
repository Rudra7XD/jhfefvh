import pygame

pygame.init()   
screen = pygame.display.set_mode((800, 600))
done = False
green = (30, 0, 155)
window = pygame.display.set_mode((800, 600))
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    pygame.draw.circle(window , green, (100,100),70)
    pygame.draw.circle(window , green , (200,200),50,5)
    pygame.display.flip()      
                       