# FISTER — Fluid Mechanics Simulation

**Proyek simulasi mekanika fluida berbasis Python untuk analisis aliran air tunak dalam pipa lurus horizontal.**

<p align="center">
  <a href="https://fister-mekanika-fluida-g4gmjrr9g6phobrnhysmkk.streamlit.app/">
    <strong>🚀 BUKA FISTER SIMULATION DASHBOARD</strong>
  </a>
</p>

<p align="center">
  <em>Interactive Simulation · Numerical Modeling · Fluid Flow Analysis</em>
</p>

---

## 📌 Tentang Proyek

**FISTER (Fluid Mechanics Simulation)** merupakan proyek pemodelan numerik mekanika fluida yang dikembangkan untuk mempelajari karakteristik aliran air dalam pipa.

Repository ini mengintegrasikan model numerik Python, dashboard interaktif, data simulasi, visualisasi grafik, serta dokumentasi ilmiah berbasis LaTeX.

Dashboard memungkinkan pengguna mengubah parameter simulasi dan mengamati respons numerik melalui metrik serta grafik secara interaktif.

## 🚀 Live Simulation

Aplikasi dapat diakses melalui browser tanpa perlu menjalankan Python secara lokal.

**[Buka FISTER Simulation Dashboard](https://fister-mekanika-fluida-g4gmjrr9g6phobrnhysmkk.streamlit.app/)**

Fitur dashboard:
- Pengaturan diameter pipa.
- Pengaturan beda tekanan.
- Perhitungan debit aliran.
- Perhitungan kecepatan rata-rata.
- Evaluasi bilangan Reynolds.
- Perhitungan faktor gesek Darcy.
- Visualisasi hubungan antarparameter.
- Ekspor hasil simulasi dalam format CSV.

## 🔬 Model dan Metodologi

### Ruang lingkup model

Model saat ini menggunakan asumsi:
- Aliran tunak (*steady flow*).
- Fluida inkompresibel.
- Aliran satu fase.
- Pipa lurus horizontal.

### Persamaan dan metode numerik

| Komponen | Metode |
|---|---|
| Persamaan dasar | Kontinuitas |
| Kehilangan tekanan | Darcy–Weisbach |
| Faktor gesek | Swamee–Jain |
| Pemeriksaan silang | Iterasi Colebrook–White |
| Penyelesaian kecepatan | Metode biseksi |

### Parameter simulasi

- Fluida: air sekitar 20 °C.
- Panjang pipa nominal: 2 m.
- Diameter pipa: 10, 15, dan 20 mm.
- Beda tekanan: 1, 2, dan 3 kPa.

Model utama menolak daerah Reynolds 2300–5000. Hasil penelitian yang tersedia berada pada rentang turbulen sebagaimana dihitung dalam `hasil_run.txt`.

Penjelasan asumsi, parameter, persamaan, dan batas penggunaan tersedia dalam dokumentasi LaTeX (`main.tex`).

## 📂 Struktur Repository

```text
FISTER/
├── app.py
├── simulasi_fluida.py
├── requirements.txt
├── README.md
├── main.tex
├── main.pdf
├── grafik_fluida.gp
│
├── data/
│   ├── hasil_simulasi.csv
│   ├── hasil_simulasi.dat
│   └── ...
│
├── hasil/
│   └── ...
│
├── docs/
│   └── ...
│
└── tests/
    └── test_model.py
```

## ⚙️ Instalasi dan Penggunaan

### 1. Clone repository

```bash
git clone https://github.com/zmr-bot/fister-mekanika-fluida.git
cd fister-mekanika-fluida
```

### 2. Instal dependensi

```bash
python -m pip install -r requirements.txt
```

### 3. Menjalankan model numerik

```bash
python simulasi_fluida.py
```

Perintah ini membuat atau memperbarui:
- `data/hasil_simulasi.csv`
- `data/hasil_simulasi.dat`
- `data/permukaan_Q_3D.dat`
- `data/kalibrasi_ilustratif.csv`
- `hasil_run.txt`

### 4. Menjalankan dashboard GUI

```bash
python -m streamlit run app.py
```

Dashboard dapat dibuka melalui alamat lokal yang ditampilkan di terminal, biasanya `http://localhost:8501`.

### 5. Menjalankan pengujian

```bash
python -m unittest discover -s tests -v
```

### 6. Membuat grafik menggunakan Gnuplot

Jika Gnuplot telah terpasang:

```bash
gnuplot grafik_fluida.gp
```

Jalankan perintah dari direktori utama repository.

## 🧪 Validasi dan Batasan Ilmiah

Data numerik dan data kalibrasi ilustratif yang tersedia merupakan hasil simulasi, bukan hasil pengukuran eksperimen.

Keluaran dashboard maupun CSV tidak boleh ditafsirkan sebagai data eksperimen atau bukti validasi fisik.

Validasi eksperimental memerlukan:
- Rig pengujian aliran fluida.
- Spesifikasi dan karakteristik sensor.
- Prosedur kalibrasi.
- Data pengukuran aktual.
- Data referensi untuk perbandingan.

## 🛠️ Pengembangan Selanjutnya

Fitur berikut merupakan rencana pengembangan dan belum dinyatakan selesai atau tervalidasi:

- Simulasi aliran transien menggunakan *Method of Characteristics* (MOC).
- Analisis perambatan gelombang tekanan (*pressure surge*).
- Perbandingan hasil numerik dengan MATLAB dan Simulink.
- Pengembangan model Simscape.
- Sensor virtual dan akuisisi data.
- Kalibrasi berbasis data eksperimen.
- Pengembangan deteksi kebocoran.
- Estimasi ketidakpastian berbasis data pengukuran.

## 📄 Dokumentasi

Dokumentasi ilmiah proyek tersedia dalam:
- `main.tex` — sumber laporan LaTeX.
- `main.pdf` — hasil kompilasi laporan.
- `docs/` — dokumentasi pengembangan.
- `hasil_run.txt` — ringkasan hasil eksekusi model.

## 👨‍💻 Repository

**GitHub:**  
https://github.com/zmr-bot/fister-mekanika-fluida

**Live Dashboard:**  
https://fister-mekanika-fluida-g4gmjrr9g6phobrnhysmkk.streamlit.app/

---

<p align="center">
  <strong>FISTER — Fluid Mechanics Simulation</strong><br>
  <em>Numerical Modeling and Interactive Fluid Flow Analysis</em>
</p>
