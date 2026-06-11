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

    def acc(self, body, G):
        vector = body.pos - self.pos
        distance = vector.length() 
        if distance < 1:
            return Vector2(0,0)
        versor = vector.normalize()
        a = G*(body.mass / distance**2)*versor
        return a
