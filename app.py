"""Dashboard interaktif FISTER Mekanika Fluida.
Menggunakan model tunak yang sudah ada pada simulasi_fluida.py.
Seluruh hasil merupakan simulasi, bukan pengukuran eksperimen.
"""
import pandas as pd
import plotly.express as px
import streamlit as st

from simulasi_fluida import (
    solve_case, DIAMETERS_MM, PRESSURE_DROPS_KPA,
)

st.set_page_config(page_title="FISTER | Mekanika Fluida", page_icon="🌊", layout="wide")
st.title("FISTER — Dashboard Mekanika Fluida")
st.caption("Model aliran air tunak dalam pipa lurus horizontal | Darcy–Weisbach")

st.warning(
    "MODE SIMULASI: angka yang ditampilkan berasal dari model numerik dan "
    "bukan hasil pengukuran laboratorium. Data kalibrasi yang tersedia juga "
    "bersifat ilustratif."
)

with st.sidebar:
    st.header("Parameter simulasi")
    diameter = st.slider("Diameter dalam pipa (mm)", 10.0, 20.0, 15.0, 0.5)
    pressure = st.slider("Beda tekanan (kPa)", 1.0, 3.0, 2.0, 0.1)
    st.divider()
    st.caption("Parameter fisik lain mengikuti asumsi pada simulasi_fluida.py.")

try:
    result = solve_case(diameter, pressure)
except (ValueError, RuntimeError) as exc:
    st.error(f"Kasus tidak dapat diselesaikan oleh model saat ini: {exc}")
    st.info("Model utama membatasi kondisi pada aliran turbulen penuh (Re ≥ 5000).")
    st.stop()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Debit", f"{result['flow_L_min']:.3f} L/min")
c2.metric("Kecepatan rata-rata", f"{result['velocity_m_s']:.3f} m/s")
c3.metric("Bilangan Reynolds", f"{result['Reynolds']:.0f}")
c4.metric("Faktor gesek Darcy", f"{result['friction_factor_SJ']:.5f}")

st.subheader("Hasil untuk parameter terpilih")
detail = pd.DataFrame([
    {"Besaran": "Diameter", "Nilai": f"{result['diameter_mm']:.2f} mm"},
    {"Besaran": "Beda tekanan", "Nilai": f"{result['delta_p_kPa']:.2f} kPa"},
    {"Besaran": "Debit", "Nilai": f"{result['flow_L_min']:.6f} L/min"},
    {"Besaran": "Debit", "Nilai": f"{result['flow_m3_s']:.8e} m³/s"},
    {"Besaran": "Kecepatan", "Nilai": f"{result['velocity_m_s']:.6f} m/s"},
    {"Besaran": "Reynolds", "Nilai": f"{result['Reynolds']:.2f}"},
    {"Besaran": "Faktor gesek Swamee–Jain", "Nilai": f"{result['friction_factor_SJ']:.8f}"},
    {"Besaran": "Faktor gesek Colebrook–White", "Nilai": f"{result['friction_factor_Colebrook']:.8f}"},
    {"Besaran": "Selisih faktor gesek", "Nilai": f"{result['friction_factor_diff_pct']:.5f} %"},
    {"Besaran": "Residual tekanan relatif", "Nilai": f"{result['pressure_residual_pct']:.3e} %"},
    {"Besaran": "Iterasi biseksi", "Nilai": str(result["bisection_iterations"])},
    {"Besaran": "Iterasi Colebrook", "Nilai": str(result["Colebrook_iterations"])},
])
st.dataframe(detail, hide_index=True, use_container_width=True)

st.subheader("Peta pengaruh diameter dan beda tekanan terhadap debit")
rows = []
for d in [10.0 + 0.5*i for i in range(21)]:
    for dp in [1.0 + 0.1*j for j in range(21)]:
        try:
            rows.append(solve_case(d, dp))
        except (ValueError, RuntimeError):
            continue
surface = pd.DataFrame(rows)
if not surface.empty:
    fig = px.scatter(
        surface, x="diameter_mm", y="delta_p_kPa", color="flow_L_min",
        color_continuous_scale="Viridis",
        labels={"diameter_mm":"Diameter (mm)", "delta_p_kPa":"Beda tekanan (kPa)",
                "flow_L_min":"Debit (L/min)"},
        title="Debit simulasi pada variasi parameter"
    )
    fig.update_traces(marker={"size": 9})
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Perbandingan debit terhadap diameter")
curve = []
for d in [10.0 + 0.25*i for i in range(41)]:
    try:
        r = solve_case(d, pressure)
        curve.append(r)
    except (ValueError, RuntimeError):
        pass
if curve:
    chart = px.line(
        pd.DataFrame(curve), x="diameter_mm", y="flow_L_min",
        markers=True, labels={"diameter_mm":"Diameter (mm)", "flow_L_min":"Debit (L/min)"},
        title=f"Debit terhadap diameter pada Δp = {pressure:.1f} kPa"
    )
    st.plotly_chart(chart, use_container_width=True)

st.subheader("Ekspor data")
table = pd.DataFrame([result])
st.download_button(
    "Unduh hasil kasus terpilih (CSV)",
    data=table.to_csv(index=False).encode("utf-8"),
    file_name="hasil_kasus_fister.csv",
    mime="text/csv",
)

st.info(
    "Belum termasuk simulasi transien MOC, sensor real-time, deteksi kebocoran, "
    "verifikasi MATLAB/Simulink, atau model Simscape. Fitur-fitur tersebut "
    "memerlukan formulasi dan/atau data tambahan sebelum dapat diklaim tervalidasi."
)
