# FISTER — Mekanika Fluida

Repository ini memuat laporan LaTeX, model numerik Python, data simulasi, grafik, dan dashboard interaktif untuk studi aliran air tunak pada pipa lurus horizontal.

## Status ilmiah dan batas model

- Model saat ini: aliran tunak, inkompresibel, satu fase, pipa lurus horizontal.
- Persamaan utama: kontinuitas dan Darcy–Weisbach.
- Faktor gesek: Swamee–Jain, diperiksa silang dengan iterasi Colebrook–White.
- Penyelesaian kecepatan: metode biseksi.
- Parameter bawaan: air sekitar 20 °C, panjang pipa nominal 2 m, diameter 10/15/20 mm, beda tekanan 1/2/3 kPa.
- Data numerik dan kalibrasi yang disediakan adalah hasil simulasi/ilustrasi, bukan pengukuran eksperimen.

Model utama menolak daerah Reynolds 2300–5000. Hasil penelitian yang tersedia berada pada rentang turbulen yang dihitung dalam `hasil_run.txt`. Asumsi, parameter, dan batas penggunaan dijelaskan lebih lengkap di `main.tex`.

## Isi repository

```text
.
├── app.py
├── simulasi_fluida.py
├── requirements.txt
├── README.md
├── main.tex
├── main.pdf
├── grafik_fluida.gp
├── data/
├── hasil/
├── docs/
└── tests/
```

## Menjalankan model numerik

```bash
python -m pip install -r requirements.txt
python simulasi_fluida.py
```

Perintah tersebut membuat/memperbarui `data/hasil_simulasi.csv`, `data/hasil_simulasi.dat`, `data/permukaan_Q_3D.dat`, `data/kalibrasi_ilustratif.csv`, dan `hasil_run.txt`.

## Menjalankan dashboard

```bash
streamlit run app.py
```

Dashboard menampilkan debit, kecepatan, Reynolds, faktor gesek, residual numerik, grafik variasi parameter, dan unduhan CSV untuk satu kasus terpilih.

## Menjalankan pengujian

```bash
python -m unittest discover -s tests -v
```

## Membuat grafik Gnuplot

Jika Gnuplot telah terpasang:

```bash
gnuplot grafik_fluida.gp
```

Jalankan dari direktori root repository.

## Fitur yang belum diimplementasikan

Hal-hal berikut dicatat sebagai pengembangan lanjutan, bukan fitur yang sudah selesai atau tervalidasi:

- Model aliran transien menggunakan Method of Characteristics (MOC).
- Perbandingan dengan MATLAB dan Simulink.
- Model Simscape.
- Sensor virtual/akuisisi data dan kalibrasi berbasis data eksperimen.
- ## 🚀 Live Simulation

Try the FISTER Fluid Mechanics Simulation:

[Open FISTER Simulation Dashboard](https://fister-mekanika-fluida-g4gmjrr9g6phobrnhysmkk.streamlit.app/)

The application provides interactive fluid flow simulation,
parameter adjustment, and graphical visualization.
- Deteksi kebocoran yang tervalidasi.
- Estimasi ketidakpastian berbasis data pengukuran.

Jangan menafsirkan keluaran dashboard atau CSV sebagai data eksperimen. Untuk validasi fisik diperlukan data rig, spesifikasi sensor, prosedur kalibrasi, dan data referensi.
