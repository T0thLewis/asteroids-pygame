import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        Asteroid.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        random_angle = random.uniform(20, 50)
        asteroid_one_angle = self.velocity.rotate(random_angle)
        asteroid_two_angle = self.velocity.rotate(-random_angle)
        asteroid_new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_one = Asteroid(self.position.x, self.position.y, asteroid_new_radius)
        asteroid_two = Asteroid(self.position.x, self.position.y, asteroid_new_radius)
        asteroid_one.velocity = asteroid_one_angle * 1.2
        asteroid_two.velocity = asteroid_two_angle * 1.2
