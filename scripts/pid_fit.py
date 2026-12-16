from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
w = pd.read_csv(HERE.parent / "output" / "pid_window_session1.csv")

x = w["int_error_mTorr_min"]
for col in ["MFC04_sccm", "MFC01_sccm"]:
    slope, intercept = np.polyfit(x, w[col], 1)
    print(f"{col}: slope {slope:.4f} sccm per mTorr-min, intercept {intercept:.3f} sccm")

plt.scatter(x, w["MFC04_sccm"], s=3)
plt.xlabel("integral of error (mTorr x min)")
plt.ylabel("CF4 flow (sccm)")

#fit F0 + Kp*error + Ki*integral

e = w["error_mTorr"].to_numpy()
I = w["int_error_mTorr_min"].to_numpy()
t = w["t_s"].to_numpy()

A = np.column_stack([np.ones_like(e), e, I])

for col in ["MFC04_sccm", "MFC01_sccm"]:
    y = w[col].to_numpy()

    coeffs, *_ = np.linalg.lstsq(A, y, rcond=None)
    F0, Kp, Ki = coeffs

    resid_PI = y - A @ coeffs
    resid_I = y - np.polyval(np.polyfit(I, y, 1), I)

    print(f"{col}: F0 {F0:.3f} Kp {Kp:.4f} sccm/mTorr Ki {Ki:.4f} sccm/(mTorr*min)")
    print(f"    RMS residual: I-only {resid_I.std():.4f} vs PI {resid_PI.std():.4f} sccm")

    if col == "MFC04_sccm":
        fig, ax = plt.subplots(2, 1, sharex=True, figsize=(9,6))
        ax[0].plot(t, resid_I, lw=0.7, label="I-only fit")
        ax[0].plot(t, resid_PI, lw=0.7, label="PI fit")
        ax[0].set_ylabel("CF4 residual (sccm)")
        ax[0].legend()
        ax[1].plot(t, e, lw=0.7, c="C3")
        ax[1].set_ylabel("error (mTorr)")
        ax[1].set_xlabel("seconds since PID on")
        fig.tight_layout()
    
# does controller integrate (error - d)
t_min = t / 60.0
B = np.column_stack([np.ones_like(e), I, t_min])

for col in ["MFC04_sccm", "MFC01_sccm"]:
    y = w[col].to_numpy()
    (F0, Ki, c_t), *_ = np.linalg.lstsq(B, y, rcond=None)
    d = -c_t / Ki
    resid_off = y - B @ np.array([F0, Ki, c_t])
    print(f"{col}: F0 {F0:.3f}  Ki {Ki:.4f}  offset d {d:.3f} mTorr  RMS {resid_off.std():.4f}")

    if col == "MFC04_sccm":
        ax[0].plot(t, resid_off, lw=0.7, label="I + offset fit")
        ax[0].legend()

# what units is the controller using
Ki_fit = {}
for col in ["MFC04_sccm", "MFC01_sccm"]:
    y = w[col].to_numpy()
    (F0, Ki, c_t), *_ = np.linalg.lstsq(B, y, rcond=None)
    Ki_fit[col] = Ki

full_scale = {"MFC04_sccm": 50.0, "MFC01_sccm": 200.0}
setpoint   = {"MFC04_sccm": 25.0, "MFC01_sccm": 5.0}

print("\nStep 3: normalized gains (CF4 vs Ar)")
for name, norm in [("plain sccm", {k: 1.0 for k in Ki_fit}),
                   ("% of full scale", full_scale),
                   ("x setpoint", setpoint)]:
    cf4 = Ki_fit["MFC04_sccm"] / norm["MFC04_sccm"]
    ar  = Ki_fit["MFC01_sccm"] / norm["MFC01_sccm"]
    print(f"{name:>16}: CF4 {cf4:.5f}   Ar {ar:.5f}   ratio CF4/Ar {cf4/ar:.2f}")

plt.show()