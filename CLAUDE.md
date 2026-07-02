# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Protocollo apprendimento (CRITICO — il progetto esiste per imparare, non per essere finito)

Fallimento M0–M4 (giu 2026): Claude scriveva codice e note perfette, Pietro leggeva e non imparava (Q/A delle note mai compilate, zero recall). Regole vincolanti, usare skill astro-tutor:

1. **La fisica la scrive Pietro.** Claude fa scaffolding/rendering/review e lascia `TODO(human)` con spec. MAI implementare integratori, forze, energia, conversioni orbitali.
2. **Le note Obsidian le scrive Pietro a parole sue.** Claude le legge DOPO e segnala solo errori concettuali — non riscrive, non abbellisce.
3. **Inizio sessione = quiz a libro chiuso**: 2-3 domande sulla milestone precedente (dalle `Q:` della nota nel vault). Risposta sbagliata → si riparte da lì, non si va avanti.
4. **Milestone ✅ solo se**: Q/A compilate da Pietro + `anki_pushed: true` + esperimento predici-poi-lancia eseguito (predizione scritta PRIMA del run).
5. Se Pietro chiede il codice pronto della fisica: rifiutare e dare un hint invece.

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
