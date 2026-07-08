import pygame
from circleshape import CircleShape
from constants import *
import random
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # 1. Immediately kill itself (removes it from the game groups)
        self.kill()
        
        # 2. If it is already a small asteroid, we are done
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
            
        # 3. Otherwise, spawn 2 new, smaller asteroids
        log_event("asteroid_split")
        
        # Generate a random angle between 20 and 50 degrees
        random_angle = random.uniform(20, 50)
        
        # Rotate the current velocity to get the new directions
        vec1 = self.velocity.rotate(random_angle)
        vec2 = self.velocity.rotate(-random_angle)
        
        # Calculate the new, smaller radius
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        # Instantiate the two new asteroid fragments at the current location
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        
        # Set their velocities and speed them up by multiplying by 1.2
        asteroid1.velocity = vec1 * 1.2
        asteroid2.velocity = vec2 * 1.2