import pygame

def main():
    pygame.init()
    screen_width, screen_height = 800, 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("Color changing sprite")

    colors = {
        'red':pygame.Color('red'),
        'green':pygame.Color('green'),
        'blue':pygame.Color('blue'),
        'yellow':pygame.Color('yellow'),
        'white':pygame.Color('white'),
    }
    currunt_color = colors['white']

    x , y = (30,30)
    sprite_width, sprite_height = 50, 50
    clock = pygame.time.Clock()
    done = False
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True
        pressed = pygame.key.get_pressed()        
        if pressed[pygame.K_UP]: y -= 5
        if pressed[pygame.K_DOWN]: y += 5   
        if pressed[pygame.K_LEFT]: x -= 5
        if pressed[pygame.K_RIGHT]: x += 5

        x = min(max(0,x), screen_width - sprite_width)
        x = min(max(0,y), screen_height - sprite_height)

        if x==0 : currunt_color = colors['red']
        elif x == screen_width - sprite_width : currunt_color = colors['blue']
        elif y == 0 : currunt_color = colors['green']
        elif y == screen_height - sprite_height : currunt_color = colors['yellow']
        else: currunt_color = colors['white']

        screen.fill((0,0,0))
        pygame.draw.rect(screen, currunt_color, (x, y, sprite_width, sprite_height))
        pygame.display.flip()

        clock.tick(70)
    pygame.quit()

if __name__ == "__main__":
    main()