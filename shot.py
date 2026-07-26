import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS, LINE_WIDTH, PLAYER_SHOOT_COOLDOWN_SECONDS

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = pygame.Vector2(0, 0)

    def draw(self, screen: pygame.Surface) -> None:
        x = self.position.x
        y = self.position.y
        pygame.draw.circle(screen, "white", center=(x,y), radius=SHOT_RADIUS, width=LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt