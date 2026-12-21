# Energy Simulator

A lightweight, Python-based physics and optical simulation sandbox exploring how systems can observe energy behavior, measure outcomes, and improve through feedback.

> *"TruthEngine asks 'What do we know?' Energy Simulator asks 'What happens if?'"*

## Purpose

Simulation is a faster, lower-cost way to learn before committing to physical hardware. The first goal of Energy Simulator isn't to build a universal physics platform—it's to prove a clear, observable learning loop:

**Understand → Simulate → Measure → Adjust → Learn → Improve**

It models a simple tabletop laser-mirror-target setup to demonstrate radiation pressure ($F = (1 + \alpha)P/c$), absorbed thermal load, predicted torsion-vane deflection, and signal-to-noise ratio (SNR) against thermal drift—and exports structured evidence directly for **TruthEngine**.

---

## Current Features (v0.2 Prototype)

- **Interactive Experiment UI (Tkinter):** Live sliders for **Power**, **Laser Angle**, **Mirror Angle**, **Optimization Step**, and **Mirror Reflectivity (%)**.
- **Real-Time Physics Readout:** Computes and displays:
  - Photon Force (`pN`)
  - Absorbed Heat (`mW`)
  - Static Torsion-Vane Deflection (`mrad`)
  - Estimated Thermal Drift (`mrad`) & Photon-to-Thermal SNR (`CLEAR` vs. `MASKED_BY_HEAT`)
- **Automated Optimization:** Scans mirror angles step-by-step to locate and lock onto the highest-energy target alignment.
- **Visual Feedback & History:** Live beam drawing, Energy vs. Mirror Angle graph, and run history.
- **TruthReport JSON Export:** One-click **Export TruthReport** button writes structured `truthreport_run_XXXX.json` payloads ready for comparison and viewing in [TruthEngine](https://github.com/hurley-garage/TruthEngine).

---

## Quick Start

### Prerequisites
- Python 3.x (uses standard library `tkinter`, `math`, `json`, `datetime`—no external packages or API keys required).

### Run the Simulator
```bash
python visualization_main.py
```
*(For console-only testing, run `python main.py`.)*

### Try the Feedback Loop
1. Keep **Power** at `100` (`100 mW`) and **Mirror Angle** at `5°`.
2. Set **Mirror Reflectivity** to `80%`, click **Run Experiment**, then click **Export TruthReport**.
3. Slide **Mirror Reflectivity** up to `99%`, click **Run Experiment**, and click **Export TruthReport**.
4. Compare the two exported JSON files using `compare_truthreports.py` and view them in `truthengine_v02.html` inside the **TruthEngine** repo.

At `100 mW` and `5°` incidence, raising mirror reflectivity from `80%` to `99%` boosts photon force by `+10.6%` while cutting absorbed heat by `-95.0%`—flipping the predicted signal status from `MASKED_BY_HEAT` to `CLEAR`.

---

## Project Structure

- `visualization_main.py` — Main Tkinter application entry point.
- `main.py` — Console runner.
- `experiment.py` — Coordinates simulation runs and state.
- `light_source.py` — Incoming laser/light properties (`power`, `angle`).
- `mirror.py` — Mirror reflectivity (`efficiency`), `absorption`, and angle.
- `reflection_interaction.py` — Reflection geometry, photon force, absorbed heat, deflection, and thermal-drift SNR math.
- `measurement.py` — Target hit detection, distance efficiency, and received energy.
- `target.py` — Target geometry and hit state.
- `optimizer.py` — Angle-scanning optimization routine.
- `visualization/`
  - `drawing.py` — Laser, mirror, beam, and target canvas rendering.
  - `light_controls.py` — Live input sliders (Power, Angles, Step, Reflectivity).
  - `controls.py` — Action buttons (Run, Optimize, Reset, **Export TruthReport**).
  - `report_view.py` — Live energy flow, physics, status, and optimization readout.
  - `graph_view.py` — Energy vs. Mirror Angle plot.
  - `history_view.py` — Recent experiment run log.

---

## Design Principles

1. **KISS first:** Keep models readable, small, and easy to inspect.
2. **Simulate before building:** Validate relationships in software before purchasing hardware.
3. **One source of truth:** UI displays state; physics stays inside simulation modules.
4. **Add as needed:** Expand capabilities only when real experiments justify them.

---

## Roadmap

- Refine beam spread/divergence and target geometry realism.
- Separate optimization trial history from normal experiment history.
- Save and reload full experiment configurations in JSON.
- Validate tabletop simulation results with an inexpensive physical testbed (low-power laser, mirror, servo, light sensor, microcontroller).
- Connect live runs directly into the **FlightDeck** / **TruthEngine** multi-agent workflow.
