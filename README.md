# FISTER Mekanika Fluida — paket Overleaf dan komputasi

## Isi paket
- `main.tex`: laporan LaTeX. Grafik PGFPlots menggunakan koordinat inline, jadi **tidak membutuhkan file data eksternal saat dikompilasi di Overleaf**.
- `simulasi_fluida.py`: model Darcy–Weisbach, penyelesaian kecepatan dengan biseksi, pembanding Colebrook, dan ekspor CSV/DAT.
- `grafik_fluida.gp`: skrip Gnuplot untuk menghasilkan 5 grafik 2D dan 1 grafik 3D dalam PDF.
- `data/hasil_simulasi.csv`: tabel hasil simulasi 9 kombinasi.
- `data/hasil_simulasi.dat`: data numerik untuk Gnuplot.
- `data/permukaan_Q_3D.dat`: grid permukaan 3D.
- `data/kalibrasi_ilustratif.csv`: contoh data kalibrasi K-factor **ilustratif**.
- `hasil_run.txt`: ringkasan pemeriksaan numerik.

## Cara menjalankan Python
Pastikan Python 3 dan NumPy terpasang:
```bash
python -m pip install numpy
python simulasi_fluida.py
```

## Cara menjalankan Gnuplot
Instal Gnuplot, lalu dari folder proyek:
```bash
gnuplot grafik_fluida.gp
```
Hasil PDF Gnuplot disimpan ke `hasil/`.

## Cara memakai di Overleaf
1. Upload ZIP proyek melalui **New Project → Upload Project**.
2. Pastikan `main.tex` menjadi Main document.
3. Pilih compiler **pdfLaTeX**.
4. Klik **Recompile**.

LaTeX memakai PGFPlots dengan data inline sehingga tidak ada error `Could not read table file`. Python dan Gnuplot adalah lampiran/alat komputasi terpisah; Overleaf standar tidak mengeksekusi Python atau Gnuplot secara otomatis.

## Kasus dan asumsi
Model aliran tunak, inkompresibel, air sekitar 20 °C, pipa lurus horizontal, diameter konstan per kasus, dan rugi mayor Darcy–Weisbach. Parameter panjang pipa 2 m, kekasaran absolut 1.5 µm, diameter 10/15/20 mm, beda tekanan 1/2/3 kPa. Semua nilai ini adalah parameter studi simulasi dan harus diganti dengan parameter rig eksperimen jika tersedia.

Model turbulen penuh menggunakan Swamee–Jain dan pembanding Colebrook–White. Rentang parameter dipilih agar Re > 5000. Daerah transisi tidak diklaim tervalidasi.

## Instrumentasi
Rantai ukur yang diusulkan: flow sensor turbin/pulse output → pencacah pulsa mikrokontroler; differential pressure transmitter → ADC; mikrokontroler → serial/USB → Python → CSV/grafik. K-factor flow sensor dan karakteristik transmitter pada laporan adalah asumsi desain/ilustrasi yang perlu dikalibrasi dan diverifikasi dengan datasheet alat nyata.

## Penting
Semua angka bawaan adalah hasil simulasi, bukan hasil eksperimen atau kalibrasi nyata. Jangan menyebutnya data pengukuran. Untuk laporan final, masukkan data aktual, nomor model sensor, datasheet, sertifikat/hasil kalibrasi, dan kondisi pengujian.


Versi ini memuat tinjauan pustaka dan 45 artikel jurnal ilmiah yang dikelompokkan menurut aliran pipa, pengukuran debit, serta kalibrasi dan instrumentasi. Data eksperimen tetap harus diperoleh dari pengukuran nyata; data simulasi tidak boleh disebut sebagai data sensor.
