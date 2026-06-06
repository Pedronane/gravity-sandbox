# Gravity Sandbox

Simulatore gravitazionale N-body 2D in Python + pygame, costruito per imparare fisica e
matematica (vettori, gravitazione di Newton, integrazione numerica) una milestone alla volta.

## Setup
```bash
python -m venv .venv
.venv/bin/pip install pygame-ce
.venv/bin/python main.py
```

## Stato
- [x] M0 — game loop
- [x] M1 — corpi e vettori (integrazione di Eulero `pos += vel*dt`)
- [ ] M2 — gravità di Newton `F = G·m₁·m₂/r²`
- [ ] M3 — N-body
- [ ] M4 — Velocity Verlet (conservazione energia)
- [ ] M5 — camera, zoom, scie orbitali
- [ ] M6 — lancia un pianeta col mouse
- [ ] M7 — preset, collisioni, pausa

## Controlli
`ESC` esci. (Altri in arrivo con le prossime milestone.)
