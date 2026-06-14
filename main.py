import pygame
from pygame.math import Vector2
from body import Body

WIDTH, HEIGHT = 1920, 1080
G = 1000
FPS = 60
BG = (8, 8, 16)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Gravity Sandbox")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("monospace", 16)

    cx, cy = WIDTH // 2, HEIGHT // 2
    bodies = [
        Body(mass=10000,  pos=(cx,      cy), vel=(0,     0), radius=20, color=(255, 220,  50)),  # Sole
        Body(mass=0.0017, pos=(cx-6,    cy), vel=(0, -1291), radius=2,  color=(169, 169, 169)),  # Mercurio
        Body(mass=0.024,  pos=(cx-11,   cy), vel=(0,  -954), radius=4,  color=(230, 200, 100)),  # Venere
        Body(mass=0.030,  pos=(cx-15,   cy), vel=(0,  -816), radius=4,  color=( 70, 130, 180)),  # Terra
        Body(mass=0.0032, pos=(cx-23,   cy), vel=(0,  -659), radius=3,  color=(188,  74,  60)),  # Marte
        Body(mass=9.54,   pos=(cx-78,   cy), vel=(0,  -358), radius=10, color=(200, 150, 100)),  # Giove
        Body(mass=2.86,   pos=(cx-143,  cy), vel=(0,  -264), radius=8,  color=(210, 180, 140)),  # Saturno
        Body(mass=0.44,   pos=(cx-288,  cy), vel=(0,  -186), radius=6,  color=(130, 220, 220)),  # Urano
        Body(mass=0.51,   pos=(cx-451,  cy), vel=(0,  -149), radius=6,  color=( 63,  84, 186)),  # Nettuno
    ]

    def compute_accs(bodies):
        n = len(bodies)
        accs = [Vector2(0, 0) for _ in bodies]

        for i in range(n):
            for j in range(i + 1, n):
                accs[i] += bodies[i].acc_towards(bodies[j], G)
                accs[j] += bodies[j].acc_towards(bodies[i], G)
        return accs

    def total_energy(bodies):
        K = sum(0.5 * b.mass * b.vel.length_squared() for b in bodies)
        U = 0.0
        n = len(bodies)
        for i in range(n):
            for j in range(i + 1, n):
                r = (bodies[j].pos - bodies[i].pos).length()
                if r > 0:
                    U -= G * bodies[i].mass * bodies[j].mass / r
        return K + U

    for body, a in zip(bodies, compute_accs(bodies)):
        body.acc = a

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        for body in bodies:
            body.verlet_pos(dt)

        new_accs = compute_accs(bodies)

        screen.fill(BG)

        for body, a in zip(bodies, new_accs):     
            body.verlet_vel(a, dt)
            body.draw(screen)


        hud = f"{clock.get_fps():5.1f} FPS   E={total_energy(bodies):+.3e}"
        screen.blit(font.render(hud, True, (120, 120, 140)), (10, 10))

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
