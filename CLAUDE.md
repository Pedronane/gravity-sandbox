# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Run

```bash
python -m venv .venv
.venv/bin/pip install pygame-ce
.venv/bin/python main.py
```

No test suite yet.

## Architecture

Two files:

- `body.py` — `Body(mass, pos, vel, radius, color)` + `step_euler(acc, dt)` + `draw(screen)`
- `main.py` — pygame loop: events → integrate → wrap boundaries → render HUD

**Physics stack (milestone roadmap):**
- M0–M1 done: game loop + Euler integration (`vel += acc*dt`, `pos += vel*dt`)
- M2 next: Newton gravity `F = G·m₁·m₂/r²` on single body
- M3: N-body (list of `Body` objects, pairwise force)
- M4: Velocity Verlet (replace Euler, energy conservation)
- M5–M7: camera/zoom, mouse launch, presets/collisions/pause

**Coordinate system:** pygame 1000×700px, origin top-left. `Vector2` from pygame for all physics. Boundary wrap currently only on x-axis.

**Integration pattern:** `step_euler(acc, dt)` takes external acceleration, caller computes force/mass. Future integrators should follow same interface.
