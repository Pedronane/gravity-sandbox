import pygame
from pygame.math import Vector2

class Body:
    def __init__(self, mass, pos, vel, radius, color):
        self.mass = mass
        self.pos = Vector2(pos)
        self.vel = Vector2(vel)
        self.acc = Vector2(0,0)
        self.radius = radius
        self.color = color

    def verlet_pos(self, dt):
        self.pos += self.vel * dt + 0.5 * self.acc * dt**2

    def verlet_vel(self, new_acc, dt):
        self.vel += 0.5 * (self.acc + new_acc) * dt
        self.acc = new_acc
    
    def step_euler(self, acc, dt):
        self.vel += acc * dt
        self.pos += self.vel * dt

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.pos, self.radius)
        if self.vel.length() > 0:
            end = self.pos + self.vel.normalize() * 30
            pygame.draw.line(screen, self.color, self.pos, end, 2)

    def acc_towards(self, body, G):
        vector = body.pos - self.pos
        distance = vector.length() 
        if distance < 1:
            return Vector2(0,0)
        versor = vector.normalize()
        a = G*(body.mass / distance**2)*versor
        return a
