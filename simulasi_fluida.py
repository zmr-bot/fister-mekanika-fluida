#!/usr/bin/env python3
"""Simulasi aliran pipa untuk proyek FISTER Mekanika Fluida.

Model: aliran tunak, inkompresibel, satu fase, pipa lurus horizontal.
Penyelesaian: bisection untuk kecepatan dari persamaan Darcy-Weisbach.
Pembanding: faktor gesek Colebrook-White iteratif.
Semua data keluaran bersifat SIMULASI, bukan pengukuran eksperimen.
"""
from pathlib import Path
import csv
import math
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
DATA.mkdir(exist_ok=True)

# Parameter air sekitar 20 derajat C dan pipa PVC (nilai model/asumsi)
RHO = 998.2          # kg/m^3
MU = 1.002e-3        # Pa.s
NU = MU / RHO        # m^2/s
EPS = 1.5e-6         # m, kekasaran absolut nominal pipa PVC (asumsi model)
PIPE_LENGTH = 2.0   # m, panjang segmen uji
DIAMETERS_MM = [10.0, 15.0, 20.0]
PRESSURE_DROPS_KPA = [1.0, 2.0, 3.0]


def reynolds(v: float, diameter: float) -> float:
    return RHO * v * diameter / MU


def darcy_friction_factor(Re: float, diameter: float) -> float:
    """Darcy friction factor; laminar 64/Re, turbulent Swamee-Jain.
    Transisi 2300--5000 sengaja ditolak karena korelasi transisi tidak
    menjadi bagian model utama studi ini.
    """
    if Re <= 0:
        raise ValueError("Reynolds harus positif")
    if Re < 2300:
        return 64.0 / Re
    if Re < 5000:
        raise ValueError(
            f"Re={Re:.1f} berada pada daerah transisi; ubah parameter atau model."
        )
    relative_roughness = EPS / diameter
    return 0.25 / math.log10(
        relative_roughness / 3.7 + 5.74 / (Re ** 0.9)
    ) ** 2


def pressure_drop_model(v: float, diameter: float) -> float:
    Re = reynolds(v, diameter)
    f = darcy_friction_factor(Re, diameter)
    return f * (PIPE_LENGTH / diameter) * (RHO * v * v / 2.0)


def bisection_velocity(diameter: float, delta_p: float,
                       tol: float = 1e-11, max_iter: int = 300):
    """Cari v sehingga Delta-p_Darcy(v) = delta_p."""
    # Seluruh studi dibatasi pada aliran turbulen penuh (Re >= 5000).
    lo, hi = (5000.0 * MU / (RHO * diameter)) * 1.000001, 20.0
    flo = pressure_drop_model(lo, diameter) - delta_p
    fhi = pressure_drop_model(hi, diameter) - delta_p
    if flo * fhi > 0:
        raise RuntimeError("Interval biseksi tidak mengurung akar")
    for it in range(1, max_iter + 1):
        mid = 0.5 * (lo + hi)
        fm = pressure_drop_model(mid, diameter) - delta_p
        if abs(fm) < tol or (hi - lo) < tol:
            return mid, it, abs(fm)
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    raise RuntimeError("Biseksi belum konvergen")


def colebrook_friction_factor(Re: float, diameter: float,
                              tol: float = 1e-12, max_iter: int = 200):
    """Solusi iteratif Colebrook-White sebagai pembanding independen."""
    if Re < 5000:
        raise ValueError("Pembanding Colebrook dipakai untuk aliran turbulen")
    rr = EPS / diameter
    f = 0.03
    for it in range(1, max_iter + 1):
        inv_sqrt_f = -2.0 * math.log10(rr / 3.7 + 2.51 / (Re * math.sqrt(f)))
        f_new = 1.0 / (inv_sqrt_f * inv_sqrt_f)
        if abs(f_new - f) < tol:
            return f_new, it
        f = f_new
    raise RuntimeError("Iterasi Colebrook belum konvergen")


def solve_case(d_mm: float, dp_kpa: float) -> dict:
    D = d_mm / 1000.0
    dp = dp_kpa * 1000.0
    v, iterations, residual = bisection_velocity(D, dp)
    Re = reynolds(v, D)
    f_sj = darcy_friction_factor(Re, D)
    f_cb, cb_iter = colebrook_friction_factor(Re, D)
    area = math.pi * D**2 / 4.0
    Q = area * v
    Q_l_min = Q * 60000.0
    dp_check = f_sj * (PIPE_LENGTH / D) * (RHO * v**2 / 2.0)
    rel_residual = abs(dp_check - dp) / dp * 100.0
    f_diff = abs(f_sj - f_cb) / f_cb * 100.0
    return {
        "diameter_mm": d_mm,
        "delta_p_kPa": dp_kpa,
        "velocity_m_s": v,
        "flow_m3_s": Q,
        "flow_L_min": Q_l_min,
        "Reynolds": Re,
        "friction_factor_SJ": f_sj,
        "friction_factor_Colebrook": f_cb,
        "friction_factor_diff_pct": f_diff,
        "pressure_residual_Pa": abs(dp_check - dp),
        "pressure_residual_pct": rel_residual,
        "bisection_iterations": iterations,
        "Colebrook_iterations": cb_iter,
    }


def write_csv(path: Path, rows, fieldnames):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    rows = [solve_case(D, dp) for D in DIAMETERS_MM for dp in PRESSURE_DROPS_KPA]
    fields = list(rows[0].keys())
    write_csv(DATA / "hasil_simulasi.csv", rows, fields)

    # File DAT untuk Gnuplot: D_mm, dp_kPa, v_m/s, Q_L/min, Re, f_Darcy
    with (DATA / "hasil_simulasi.dat").open("w", encoding="utf-8") as f:
        f.write("# D_mm dp_kPa velocity_m_s Q_L_min Reynolds friction_factor\n")
        for r in rows:
            f.write(
                f"{r['diameter_mm']:.6f} {r['delta_p_kPa']:.6f} "
                f"{r['velocity_m_s']:.10f} {r['flow_L_min']:.10f} "
                f"{r['Reynolds']:.6f} {r['friction_factor_SJ']:.10f}\n"
            )

    # Permukaan 3D yang lebih rapat untuk kontur D dan Delta-p.
    with (DATA / "permukaan_Q_3D.dat").open("w", encoding="utf-8") as f:
        for d_mm in np.linspace(10.0, 20.0, 31):
            for dp_kpa in np.linspace(1.0, 3.0, 31):
                r = solve_case(float(d_mm), float(dp_kpa))
                f.write(f"{d_mm:.6f} {dp_kpa:.6f} {r['flow_L_min']:.10f}\n")
            f.write("\n")

    # Data ilustrasi kalibrasi K-factor, bukan data eksperimen nyata.
    calibration = [
        {"volume_L": 0.50, "pulse_count_simulated": 224},
        {"volume_L": 1.00, "pulse_count_simulated": 451},
        {"volume_L": 1.50, "pulse_count_simulated": 676},
    ]
    for r in calibration:
        r["K_pulse_per_L"] = r["pulse_count_simulated"] / r["volume_L"]
    write_csv(DATA / "kalibrasi_ilustratif.csv", calibration,
              ["volume_L", "pulse_count_simulated", "K_pulse_per_L"])

    # Ringkasan validasi numerik
    max_res = max(r["pressure_residual_pct"] for r in rows)
    max_fdiff = max(r["friction_factor_diff_pct"] for r in rows)
    summary = [
        "HASIL SIMULASI FISTER MEKANIKA FLUIDA",
        "Semua angka merupakan hasil model/simulasi, bukan eksperimen.",
        f"Jumlah kombinasi: {len(rows)}",
        f"Maksimum residual tekanan: {max_res:.6e} %",
        f"Maksimum beda faktor gesek Swamee-Jain vs Colebrook: {max_fdiff:.6f} %",
        "Rentang Reynolds: %.1f sampai %.1f" %
        (min(r["Reynolds"] for r in rows), max(r["Reynolds"] for r in rows)),
    ]
    (ROOT / "hasil_run.txt").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print("\n".join(summary))
    print("CSV dan DAT tersimpan pada folder data/.")


if __name__ == "__main__":
    main()
