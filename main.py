import pygame
from constants import *
from asteroidfield import *
from player import Player
from shot import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    print("...starting fps clock")
    fps_clock = pygame.time.Clock()
    dt = 0 

    # --- Sprite groups ---
    updatable_group = pygame.sprite.Group()
    drawable_group = pygame.sprite.Group()
    asteroid_group = pygame.sprite.Group()
    shot_group = pygame.sprite.Group()

    # --- Container assignments ---
    Player.containers = (updatable_group, drawable_group)
    Asteroid.containers = (asteroid_group, updatable_group, drawable_group)
    AsteroidField.containers = (updatable_group)
    Shot.containers = (updatable_group, drawable_group, shot_group)

    # --- Game objects ---
    new_player = Player(SCREEN_WIDTH/2 , SCREEN_HEIGHT/2)
    new_asteroid_field = AsteroidField()


    print("...starting game loop")
    # Gameloop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable_group.update(dt)
        for rock in asteroid_group:
            if rock.check_collision(new_player):
                print("Game over!")
                exit()
            for shot in shot_group:
                if rock.check_collision(shot):
                    rock.split()
                    shot.kill()


        #  draw objects
        for drawable in drawable_group:
            drawable.draw(screen)
        
        pygame.display.flip()
        dt = fps_clock.tick(60)/1000




if __name__ == "__main__":
    main()
