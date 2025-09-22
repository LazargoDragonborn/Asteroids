import pygame
import random
from constants import *
from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        old_radius = self.radius
        x, y = self.position
        if old_radius <= ASTEROID_MIN_RADIUS:
            self.kill()
            return
        else:
            random_angle = random.uniform(20,50)
            new_velocity_a = self.velocity.rotate(random_angle)
            new_velocity_b = self.velocity.rotate(-random_angle)
            new_radius = old_radius - ASTEROID_MIN_RADIUS
            a1 = Asteroid(x,y, new_radius)
            a2 = Asteroid(x,y, new_radius)
            a1.velocity = new_velocity_a * 1.2
            a2.velocity = new_velocity_b * 1.2
            self.kill()
