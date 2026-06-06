import pygame
from pygame.math import Vector2

class Body:
    def __init__(self, mass, pos, vel, radius, color):
        self.mass = mass
        self.pos = Vector2(pos)
        self.vel = Vector2(vel)
        self.radius = radius
        self.color = color

    def step_euler(self, acc, dt):
        self.vel += acc * dt
        self.pos += self.vel * dt

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.pos, self.radius)
