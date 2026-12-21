import math

SPEED_OF_LIGHT = 299_792_458.0  # m/s


class ReflectionInteraction:

    def __init__(self):
        self.name = "Reflection"

    def execute(self, experiment):
        light = experiment.light
        mirror = experiment.mirror

        # Current incoming light angle and mirror angle (degrees)
        incoming_angle = light.angle
        mirror_angle = mirror.angle

        # Simple reflection calculation (preserved)
        outgoing_angle = (2 * mirror_angle - incoming_angle) % 360

        # Store reflected beam angle
        experiment.beam_angle = outgoing_angle

        # --- Photon momentum & thermal-loss additions ---
        # Default to a 5 mW (0.005 W) diode laser if light_source has no power attribute yet
        # Read UI Power slider (light.power, treated as mW) -> convert to Watts
        power_mw = getattr(light, "power", 5.0)
        power_watts = power_mw * 0.001
        alpha = mirror.efficiency
        absorption = getattr(mirror, "absorption", max(0.0, 1.0 - alpha))

        # Angle between incoming beam and mirror surface normal
        delta_deg = (incoming_angle - mirror_angle) % 180
        incidence_rad = math.radians(min(delta_deg, 180 - delta_deg))
        cos_theta = max(0.0, math.cos(incidence_rad))

        # Radiation-pressure force (Newtons and pico-Newtons)
        force_newtons = ((1.0 + alpha) * power_watts * cos_theta) / SPEED_OF_LIGHT
        force_pn = force_newtons * 1e12

        # Power converted to heat inside the mirror (Watts and milliWatts)
        absorbed_watts = power_watts * absorption
        absorbed_mw = absorbed_watts * 1000.0

        # Static torsion-vane deflection (mrad) using default tabletop fiber constants
        lever_arm_m = 0.05            # 5 cm vane arm
        torsion_k = 1.0e-8            # N*m / rad (thin torsion fiber)
        deflection_rad = (force_newtons * lever_arm_m) / torsion_k
        experiment.deflection_mrad = deflection_rad * 1000.0

                # Rough un-evacuated thermal-drift estimate (mrad) from absorbed heat
        thermal_drift_coeff = 0.50  # mrad per mW absorbed (air-current / heating rule of thumb)
        thermal_drift_mrad = absorbed_mw * thermal_drift_coeff
        photon_snr = (experiment.deflection_mrad / thermal_drift_mrad) if thermal_drift_mrad > 0 else float("inf")

        experiment.thermal_drift_mrad = thermal_drift_mrad
        experiment.photon_snr = photon_snr



        # Store measurable outputs on the experiment object
        experiment.photon_force_n = force_newtons
        experiment.photon_force_pn = force_pn
        experiment.absorbed_power_w = absorbed_watts
        experiment.absorbed_power_mw = absorbed_mw

        return outgoing_angle
