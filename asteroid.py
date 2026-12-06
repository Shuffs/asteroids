import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen,"white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += dt * self.velocity
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        split_angle = random.uniform(20,50)

        new_asteroid_1_velocity = self.velocity.rotate(split_angle)
        new_asteroid_2_velocity = self.velocity.rotate(-split_angle)
       
        new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS

        new_asteroid_1 = Asteroid(self.position[0], self.position[1], new_asteroid_radius)
        new_asteroid_2 = Asteroid(self.position[0], self.position[1], new_asteroid_radius)
        
        new_asteroid_1.velocity = new_asteroid_1_velocity * 1.2 
        new_asteroid_2.velocity = new_asteroid_2_velocity * 1.2
