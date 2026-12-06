import sys
import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from shot import Shot
import json


def main():
    print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    
    with open("score.json", "r") as file:
        data = json.load(file)

    high_score = data["high_score"]

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

   
    pygame.init()
    
    clock = pygame.time.Clock()
    dt = 0.0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    
    Player.containers = (updatable, drawable) 
    player1 = Player(x, y)
    
    asteroids = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    

    AsteroidField.containers = (updatable)

    
    asteroidField = AsteroidField()

    shots = pygame.sprite.Group()

    Shot.containers = (shots, updatable, drawable)
    
    font = pygame.font.Font(None, 36)


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")

        updatable.update(dt)
        
        for asteroid in asteroids:
            if asteroid.collides_with(player1):
                log_event("player_hit")
                print("Game over!")
                if player1.get_score() > high_score:
                    high_score_dict = {"high_score": player1.get_score()}
                    print(f"New high score: {player1.get_score()}!")
                    with open("score.json", "w") as file:
                        json_high_score = json.dumps(high_score_dict, indent=4)
                        file.write(json_high_score)
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
                    player1.increase_score()

        for sprite in drawable:
            sprite.draw(screen)
        
        score_screen = font.render(f"Score: {player1.get_score()}", True, [255,255,255])
        high_score_screen = font.render(f"High Score: {high_score}", True, [255,255,255])
        screen.blit(score_screen, (20, 20))
        screen.blit(high_score_screen, (20, 50))
        pygame.display.flip()
        
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
