import pygame
from pygame.math import Vector2
from body import Body

WIDTH, HEIGHT = 1000, 700
FPS = 60
BG = (8, 8, 16)

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Gravity Sandbox")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("monospace", 16)

    body = Body(mass=1, pos=(100, HEIGHT // 2), vel=(120, 0), radius=12, color=(120, 200, 255))

    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        body.step_euler(Vector2(0, 0), dt)
        if body.pos.x > WIDTH + 20:
            body.pos.x = -20

        screen.fill(BG)
        body.draw(screen)

        hud = f"{clock.get_fps():5.1f} FPS   pos=({body.pos.x:6.1f},{body.pos.y:6.1f})   vel={body.vel.length():5.1f} px/s"
        screen.blit(font.render(hud, True, (120, 120, 140)), (10, 10))

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
