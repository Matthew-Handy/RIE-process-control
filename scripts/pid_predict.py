#predict what PLASMACON PID settings will show

#results from pid_fit.py

KI = (0.01285 + 0.01264) / 2
KP_MAX = 0.0036 / 25
DEADBAND_MTORR = (0.492 + 0.443) / 2

#Possible units PLASMICON is using internally
pressure_units = {"mTorr": 1.0, "Torr": 1000.0}
output_units = {"fraction": 1.0, "percent": 100.0}
time_units = {"min": 1.0, "s": 60.0}

print(f"{'pressure':>8} {'output':>8} {'time':>4} | {'Kc/Ti':>10} {'Kc max':>10} {'Ti max':>8} {'deadband':>9}")
for p_name, p in pressure_units.items():
    for o_name, o in output_units.items():
        for t_name, t in time_units.items():
            ki = KI * p * o / t
            kc_max = KP_MAX * p * o
            ti_max = kc_max / ki
            db = DEADBAND_MTORR / p
            print(f"{p_name:>8} {o_name:>8} {t_name:>4} | {ki:>10.4g} {kc_max:>10.4g} {ti_max:>8.3g} {db:>9.3g}")