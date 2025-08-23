import pygame
from constants import *
from player import Player


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    print("...starting fps clock")
    fps_clock = pygame.time.Clock()
    dt = 0 

    print("...creating player")
    new_player = Player(SCREEN_WIDTH/2 , SCREEN_HEIGHT/2)


    print("...starting game loop")
    # Gameloop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        new_player.update(dt)
        new_player.draw(screen)
        
        pygame.display.flip()

        # set framerate to 60 fps
        dt = fps_clock.tick(60)/1000




if __name__ == "__main__":
    main()
