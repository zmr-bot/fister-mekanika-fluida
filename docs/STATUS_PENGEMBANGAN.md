# Audit awal dan status pengembangan FISTER

## Komponen yang sudah tersedia pada arsip sumber

- `simulasi_fluida.py`: model Python aliran tunak dengan metode biseksi.
- Perhitungan Reynolds, Darcy–Weisbach, Swamee–Jain, dan Colebrook–White.
- Data CSV/DAT hasil simulasi untuk sembilan kombinasi parameter.
- Data kalibrasi pulsa ilustratif; bukan hasil kalibrasi sensor nyata.
- Enam grafik PDF dan skrip Gnuplot.
- Laporan LaTeX (`main.tex`) dan PDF hasil kompilasi.
- Daftar 45 artikel jurnal dalam file teks.

## Tambahan pada paket ini

- `app.py`: dashboard Streamlit yang menggunakan fungsi model yang sudah ada.
- `requirements.txt`: dependensi Python untuk model dan dashboard.
- `README.md`: petunjuk instalasi, eksekusi, batas model, dan struktur.
- `tests/test_model.py`: pengujian dasar untuk keluaran dan residual model.

## Batas klaim

Dashboard hanya memvisualisasikan model tunak yang ada. Dashboard bukan sistem sensor real-time. Arsip belum menunjukkan implementasi MOC, MATLAB, Simulink, Simscape, atau deteksi kebocoran tervalidasi. Penambahan fitur tersebut perlu didasarkan pada persamaan, data, dan tujuan penelitian yang disepakati.

## Catatan audit yang perlu ditindaklanjuti

1. Periksa konsistensi daftar pustaka 45 artikel terhadap metadata publikasi dan sitasi di `main.tex`.
2. Pastikan parameter kekasaran pipa, sifat air, panjang pipa, serta asumsi suhu sesuai rancangan penelitian.
3. Uji model pada batas domain dan evaluasi sensitivitas numerik.
4. Lakukan eksperimen serta kalibrasi sensor sebelum menyatakan validasi fisik.
5. Tentukan apakah penelitian memang memerlukan analisis transien/MOC. Jangan menambahkan MOC hanya untuk meniru repository lain.
