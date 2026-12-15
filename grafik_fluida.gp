# Gnuplot untuk FISTER Mekanika Fluida
# Jalankan dari folder proyek setelah: python simulasi_fluida.py
# Perintah: gnuplot grafik_fluida.gp
reset
set datafile commentschars "#"
set terminal pdfcairo enhanced color font "Arial,11" size 14cm,9cm
set grid
set border linewidth 1.2
set key outside right center
set style line 1 linewidth 2 pointtype 7 pointsize 1.1
set style line 2 linewidth 2 pointtype 5 pointsize 1.1
set style line 3 linewidth 2 pointtype 9 pointsize 1.1

set output "hasil/grafik_01_debit_vs_diameter.pdf"
set title "Pengaruh Diameter Pipa terhadap Debit"
set xlabel "Diameter dalam pipa (mm)"
set ylabel "Debit volumetrik (L/min)"
plot for [k=1:3] "data/hasil_simulasi.dat" using 1:($2==k?$4:1/0) with linespoints ls k title sprintf("Delta p = %d kPa",k)

set output "hasil/grafik_02_kecepatan_vs_diameter.pdf"
set title "Pengaruh Diameter Pipa terhadap Kecepatan"
set xlabel "Diameter dalam pipa (mm)"
set ylabel "Kecepatan rata-rata (m/s)"
plot for [k=1:3] "data/hasil_simulasi.dat" using 1:($2==k?$3:1/0) with linespoints ls k title sprintf("Delta p = %d kPa",k)

set output "hasil/grafik_03_reynolds_vs_diameter.pdf"
set title "Bilangan Reynolds terhadap Diameter"
set xlabel "Diameter dalam pipa (mm)"
set ylabel "Bilangan Reynolds (-)"
plot for [k=1:3] "data/hasil_simulasi.dat" using 1:($2==k?$5:1/0) with linespoints ls k title sprintf("Delta p = %d kPa",k)

set output "hasil/grafik_04_faktor_gesek_vs_reynolds.pdf"
set title "Faktor Gesek Darcy terhadap Bilangan Reynolds"
set xlabel "Bilangan Reynolds (-)"
set ylabel "Faktor gesek Darcy (-)"
plot "data/hasil_simulasi.dat" using 5:6 with points pt 7 ps 1.5 title "Swamee-Jain"

set output "hasil/grafik_05_debit_vs_tekanan.pdf"
set title "Debit terhadap Beda Tekanan"
set xlabel "Beda tekanan (kPa)"
set ylabel "Debit volumetrik (L/min)"
plot for [k=10:20:5] "data/hasil_simulasi.dat" using ($1==k?$2:1/0):($1==k?$4:1/0) with linespoints ls (int((k-10)/5)+1) title sprintf("D = %d mm",k)

set output "hasil/grafik_06_permukaan_debit_3d.pdf"
set title "Permukaan Debit sebagai Fungsi Diameter dan Beda Tekanan"
set xlabel "Diameter (mm)"
set ylabel "Beda tekanan (kPa)"
set zlabel "Debit (L/min)"
set view 60,35
set pm3d at s
set hidden3d
set dgrid3d 31,31
splot "data/permukaan_Q_3D.dat" using 1:2:3 with pm3d notitle

set output
print "Selesai. Enam grafik PDF ditulis ke folder hasil/."
