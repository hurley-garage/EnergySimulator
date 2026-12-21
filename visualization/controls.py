import tkinter as tk
import json
from datetime import datetime


class Controls:

    def __init__(
        self,
        parent,
        experiment,
        angle_callback,
        optimize_callback,
        run_callback
    ):

        self.experiment = experiment

        self.angle_callback = angle_callback

        self.frame = tk.Frame(
            parent
        )

        self.frame.pack(
            side=tk.TOP
        )


        self.run_button = tk.Button(
            self.frame,
            text="Run Experiment",
            command=run_callback
        )

        self.run_button.pack(
            side=tk.LEFT,
            padx=10
        )


        self.optimize_button = tk.Button(
            self.frame,
            text="Optimize Mirror Angle",
            command=optimize_callback
        )

        self.optimize_button.pack(
            side=tk.LEFT,
            padx=20
        )


        self.reset_button = tk.Button(
            self.frame,
            text="Reset Experiment",
            command=self.reset_mirror
        )

        self.reset_button.pack(
            side=tk.LEFT
        )

        self.export_button = tk.Button(
            self.frame,
            text="Export TruthReport",
            command=self.export_truth_report
        )

        self.export_button.pack(
            side=tk.LEFT,
            padx=10
        )


    def reset_mirror(self):

        self.experiment.mirror.angle = 0


        if self.experiment.reflection:

            self.experiment.run(
                self.experiment.reflection
            )

        self.angle_callback(
            self.experiment.mirror.angle
        )

    def export_truth_report(self):

        exp = self.experiment
        received = exp.measurement.received_energy if exp.measurement else 0.0
        force_pn = getattr(exp, "photon_force_pn", 0.0)
        heat_mw = getattr(exp, "absorbed_power_mw", 0.0)
        deflection_mrad = getattr(exp, "deflection_mrad", 0.0)

        thermal_drift_mrad = getattr(exp, "thermal_drift_mrad", 0.0)
        photon_snr = getattr(exp, "photon_snr", 0.0)
        
        reflectivity = exp.mirror.efficiency

        report = {
            "claim_id": f"TE-SIM-RUN-{exp.run_number:04d}",
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "claim_text": (
                f"At {exp.light.power:.1f} mW source power, {exp.mirror.angle:.1f}° mirror angle, "
                f"and {reflectivity * 100:.0f}% reflectivity, radiation pressure produces "
                f"{force_pn:.2f} pN force and {deflection_mrad:.3f} mrad static deflection "
                f"with {heat_mw:.2f} mW absorbed heat."
            ),
            "confidence": {
                "rating": "High (Simulated)",
                "score_percent": 95,
                "rationale": "Calculated directly from F = (1 + alpha) * P * cos(theta) / c and static torsion-fiber constants in Energy_Simulator."
            },
            "measurements": {
                "run_number": exp.run_number,
                "source_power_mw": round(exp.light.power, 2),
                "mirror_angle_deg": round(exp.mirror.angle, 2),
                "beam_angle_deg": round(exp.beam_angle, 2) if exp.beam_angle is not None else None,
                "mirror_reflectivity": round(reflectivity, 4),
                "received_energy": round(received, 2),
                "target_hit": bool(exp.result),
                "photon_force_pn": round(force_pn, 2),
                "absorbed_heat_mw": round(heat_mw, 2),
                "vane_deflection_mrad": round(deflection_mrad, 3),

                "estimated_thermal_drift_mrad": round(thermal_drift_mrad, 3),
                "photon_to_thermal_snr": round(photon_snr, 2),
                "signal_status": "CLEAR" if photon_snr >= 2.0 else "MASKED_BY_HEAT"

            },
            "evidence_limitations": [
                "Thermal drift from air currents and surface heating is not yet subtracted.",
                "Assumes static tabletop constants (lever_arm = 0.05 m, torsion_k = 1.0e-8 N*m/rad)."
            ],
            "decision_frame": "TruthEngine provides evidence, not conclusions. You decide what action makes sense for you.",
            "audit_metadata": {
                "evaluated_by": "Energy_Simulator",
                "requires_rapidfix": False
            }
        }

        filename = f"truthreport_run_{exp.run_number:04d}.json"
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)

        print(f"Exported TruthReport -> {filename}")
