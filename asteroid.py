import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
            x = self.position.x
            y = self.position.y
            pygame.draw.circle(screen, "white", center=(x,y), radius=self.radius, width=LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
             return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20.0, 50.0)
            new_asteroid1_velocity = pygame.math.Vector2.rotate(self.velocity, angle)
            new_asteroid2_velocity = pygame.math.Vector2.rotate(self.velocity, -angle)
            new_asteroid1_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid2_radius = self.radius - ASTEROID_MIN_RADIUS
            new_asteroid1 = Asteroid(x=self.position.x, y=self.position.y, radius=new_asteroid1_radius)
            new_asteroid2 = Asteroid(x=self.position.x, y=self.position.y, radius=new_asteroid2_radius)
            new_asteroid1.velocity = new_asteroid1_velocity * 1.2
            new_asteroid2.velocity = new_asteroid2_velocity * 1.2