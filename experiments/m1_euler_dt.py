import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from pygame.math import Vector2
from body import Body
import math

G = 1000
M_SUN = 10000
R0 = 200
T_TOTAL = 60

def circular_speed(G, M, r):
    # TODO(human): restituisci il modulo della velocità per un'orbita circolare
    # a distanza r da una massa M. Input: G, M, r. Output: float (modulo, px/s).
    # La formula l'hai già usata in M2 — è anche nell'hub del vault.
    v = math.sqrt(G*M/r)
    return v

def run(dt):
    sun = Body(mass=M_SUN, pos=(0, 0), vel=(0, 0), radius=1, color=(0, 0, 0))
    v0 = circular_speed(G, M_SUN, R0)
    planet = Body(mass=1, pos=(R0, 0), vel=(0, -v0), radius=1, color=(0, 0, 0))
    for _ in range(int(T_TOTAL / dt)):
        acc = planet.acc_towards(sun, G)
        planet.step_euler(acc, dt)
    return (planet.pos - sun.pos).length()

if __name__ == "__main__":
    print(f"orbita circolare, r iniziale = {R0}, tempo simulato = {T_TOTAL}s (Eulero)")
    for dt in (1/240, 1/60, 1/15, 1/4):
        r = run(dt)
        print(f"dt = {dt:8.5f}s   r finale = {r:8.2f}   deriva = {r - R0:+8.2f}")
