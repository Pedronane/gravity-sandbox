# Orbital Track — da sandbox a simulatore di missione

Continuazione della roadmap di CLAUDE.md (M0–M7 = motore). Da qui in poi la sim diventa lo strumento per imparare meccanica orbitale vera. Ogni milestone: teoria → implementazione (con TODO(human) sulla fisica) → esperimento di verifica → nota Obsidian.

Con Claude usare la skill **astro-tutor** (modalità insegnamento, non generazione).

**Visione finale:** simulatore stile KSP — costruisci un razzo, lo lanci dalla superficie, raggiungi l'orbita, fai manovre e missioni. Ogni pezzo del gioco = un pezzo di fisica che Pietro sa derivare e ha verificato nella sim.

## Fase R — Ripasso M0–M4 (obbligatoria prima di M8)
Stato luglio 2026: Q/A nelle note compilate ma zero recall, `anki_pushed: false` ovunque.

Note di riferimento nel vault (`~/Documents/notes/00 - Notes/`) — le spiegazioni stanno QUI, si rileggono queste, non se ne scrivono di nuove:
| Giorno | Nota | Recall da fare a libro chiuso |
|---|---|---|
| R1 | `Vettori - posizione velocità accelerazione.md` + `Metodo di Eulero.md` | le 4 Q: di Eulero |
| R2 | `Gravitazione - Legge di Newton.md` | le 4 Q: (in particolare: perché m sparisce da a) |
| R3 | `gravity-sandbox/M3 - N-body.md` | le 4 Q: (coppie N(N-1)/2, terza legge) |
| R4 | `Velocity Verlet.md` | le 6 Q: (ordine dei passi, perché conserva E) |
| R5 | esperimento riconsolidamento + push Anki di tutte e 5 | — |

Ciclo per ogni giorno: 1) rispondere alle Q: a libro chiuso per iscritto → 2) aprire la nota e correggersi da soli → 3) sbagliate le si riscrive a parole proprie nella nota.
Esperimento R5: predire PRIMA per iscritto cosa fa l'energia totale con Eulero vs Verlet a dt crescente, poi misurarlo nella sim (il toggle Eulero/Verlet lo scaffolda Claude).
Uscita dalla fase: tutte le Q: rispondibili a libro chiuso + `anki_pushed: true` su tutte e 5 le note.

## M8 — Orbite kepleriane
Sistema Sole+pianeta con unità fisiche reali (m, kg, s + fattore di scala render). Verificare empiricamente le 3 leggi di Keplero misurando nella sim: aree spazzate, T²∝a³.
Teoria: Weber cap. two-body problem · Curtis cap. 2.

## M9 — Energia e vis-viva
HUD con energia specifica ε e momento angolare h. Derivare vis-viva `v² = μ(2/r − 1/a)` e verificarla: ε costante lungo l'orbita? (con Verlet sì, con Euler no — misurare la differenza).
Teoria: Curtis 2.4–2.7.

## M10 — Elementi orbitali
Da stato (r⃗, v⃗) → elementi (a, e, i, ω, Ω, ν) e disegno dell'ellisse predetta sotto la traiettoria integrata: se coincidono, la conversione è giusta.
Teoria: Curtis cap. 4 · Weber classical orbital elements.

## M11 — Manovre e Hohmann
Burn impulsivi prograde/retrograde da tastiera. Calcolare a mano il Δv per un trasferimento di Hohmann LEO→GEO, poi eseguirlo nella sim e confrontare orbita ottenuta vs predetta.
Teoria: Curtis cap. 6 · riferimento reale: trasferimenti interplanetari.

## M12 — Equazione del razzo
Derivare Tsiolkovsky `Δv = vₑ·ln(m₀/m₁)`. Modulo razzo: massa che cala durante il burn, staging. Domanda guida: perché il Falcon 9 ha due stadi?
Teoria: Curtis cap. 11 (rocket dynamics).

## M13 — Patched conics: missione Luna
Sfera d'influenza, trasferimento Terra→Luna nella sim N-body e confronto con la predizione patched-conic. Milestone finale della parte orbitale: "Apollo 8 in pygame".
Teoria: Curtis cap. 8 · storia: traiettorie Apollo free-return.

# Fase KSP — dal simulatore orbitale al gioco di lancio

Da qui la sim diventa giocabile: si costruisce il razzo e lo si pilota. Prerequisiti: M11 (manovre) e M12 (Tsiolkovsky) fatti davvero, perché qui si applicano.

## M14 — Lancio dalla superficie
Pianeta con superficie e atmosfera esponenziale `ρ(h) = ρ₀·e^(−h/H)`. Razzo con spinta orientabile: derivare TWR, drag `D = ½ρv²·Cd·A`, gravity loss. Esperimento: misurare il Δv perso per gravità e drag in un'ascesa verticale vs una gravity turn.
Teoria: Curtis cap. 11 · reale: profilo di ascesa Falcon 9.

## M15 — Costruzione del razzo (VAB)
Editor a parti: serbatoi (massa secca + propellente), motori (spinta, Isp), payload. Il gioco calcola Δv per stadio con Tsiolkovsky — la funzione la scrive Pietro. Domanda guida: perché aggiungere carburante ha rendimenti decrescenti?
Reale: mass fraction di Saturn V vs Falcon 9.

## M16 — Volo orbitale completo
Lancio → inserzione in orbita → circolarizzazione, con nodi di manovra (preview della traiettoria post-burn). Esperimento: Δv totale reale per arrivare in orbita bassa vs Δv teorico vis-viva — da dove viene la differenza?

## M17 — Rendezvous e docking
Incontrare un bersaglio in orbita: phasing, inclinazione, velocità relativa. Teoria: Curtis cap. 7 (relative motion, Clohessy-Wiltshire in versione intuitiva) · reale: docking Crew Dragon–ISS.

## M18 — Missioni
Obiettivi con vincoli (Δv budget, massa, finestre): satellite in GEO, allunaggio, free-return. Ogni missione: predizione scritta dei numeri PRIMA del volo, poi confronto.

# Architettura target

Da 2 file a moduli, introdotti solo quando la milestone li richiede (mai in anticipo):

```
main.py            loop + scene manager (flight / editor / mappa)
body.py            Body: stato fisico, Verlet (già fatto)
physics.py         M8+  costanti SI, G reale, compute_accs, energia, momento angolare
camera.py          M8   pan/zoom, conversione mondo(m) ↔ schermo(px) — UNICO punto di scala
elements.py        M10  (r⃗,v⃗) → (a,e,i,ω,ν) e viceversa, disegno ellisse predetta
maneuver.py        M11  burn impulsivi, nodi di manovra, preview traiettoria
rocket.py          M12  Rocket(stages): massa variabile, spinta, staging
planet.py          M14  superficie, atmosfera ρ(h), collisione/landing
editor.py          M15  VAB: catalogo parti, assemblaggio, readout Δv per stadio
missions.py        M18  obiettivi, budget Δv, verifica vincoli
```

Decisioni fissate:
- **Unità:** da M8 tutto interno in SI (m, kg, s). Il fattore pixel/metro vive solo in camera.py. Le G=1000 attuali muoiono a M8.
- **Tempo:** dt fisico fisso + time-warp come moltiplicatore di substep (non dt più grande — Verlet degrada).
- **Integratore:** Verlet resta l'unico. La spinta del razzo entra come accelerazione esterna sommata alla gravità in compute_accs.

## Divisione del lavoro (vincolante, per ogni milestone)

**Claude scrive:** struttura moduli, rendering, input, HUD, camera, UI editor, plotting degli esperimenti — e lascia `# TODO(human)` con spec (input, output, formula da derivare).
**Pietro scrive:** ogni funzione che contiene fisica. Elenco esplicito:
- M8: costanti reali e condizioni iniziali orbitali; misura aree spazzate e T²/a³
- M9: ε = v²/2 − μ/r, h = r×v, derivazione vis-viva
- M10: conversione stato→elementi orbitali (entrambe le direzioni)
- M11: Δv Hohmann a mano prima, poi applicazione burn
- M12: Tsiolkovsky, consumo massa durante burn, logica staging
- M14: ρ(h), drag, TWR, gravity turn
- M15: calcolo Δv per stadio nell'editor
- M16: quantità di circolarizzazione al nodo
- M17: phasing e velocità relativa
- M18: budget Δv delle missioni

**Ciclo per milestone:** quiz recall sulla precedente → teoria derivata insieme → Claude scaffolda con TODO(human) → Pietro implementa → esperimento predici-poi-lancia (predizione scritta prima) → nota Obsidian a parole sue + Q/A + Anki → ✅.

# Traccia astronauta (parallela, una voce per milestone)

Cosa chiede davvero la selezione ESA oltre alla fisica: a ogni milestone si aggancia un tema reale da approfondire in una nota.
- R: come si studia per ritenere (recall attivo, spaced repetition — serve anche per gli esami UniTN)
- M8–M10: navigazione orbitale (come la ISS sa dov'è)
- M11–M12: propulsione reale (chimica vs elettrica, perché Isp ~450s è il limite)
- M13: storia Apollo (decisioni di missione, non date)
- M14–M16: ascent abort modes, g-load sul corpo umano
- M17: operazioni di docking, ruolo dell'equipaggio vs automazione
- M18: pianificazione missione, margini, "normalization of deviance" (Challenger)

## Risorse
- https://orbital-mechanics.space (Weber, gratuito, Python)
- Curtis, *Orbital Mechanics for Engineering Students* (testo principale)
- Bate/Mueller/White, *Fundamentals of Astrodynamics* (Dover, ~15€)
- MIT OCW: 16.07 Dynamics, poi 16.346 Astrodynamics
- KSP come laboratorio intuitivo parallelo
