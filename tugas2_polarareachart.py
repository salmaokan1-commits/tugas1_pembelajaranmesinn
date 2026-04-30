import matplotlib.pyplot as plt
import numpy as np

# Data hobi mahasiswa (Input Tetap Sama)
hobi = ['Main Game', 'Nonton', 'Olahraga', 'Ngoding', 'Ngonten', 'Membaca']
jumlah = [20, 18, 12, 15, 10, 8]

# Analisis Data Sederhana: Segmentasi berdasarkan Median
threshold = np.median(jumlah)
colors = ['#FF7675' if j >= threshold else '#74B9FF' for j in jumlah]

# Setup untuk Polar Chart (Output Berbeda)
N = len(hobi)
sudut = np.linspace(0.0, 2 * np.pi, N, endpoint=False)
lebar = [2 * np.pi / N] * N

plt.figure(figsize=(8, 8))
ax = plt.subplot(111, projection='polar')

# Membuat Rose Chart
bars = ax.bar(sudut, jumlah, width=lebar, bottom=0.0, color=colors, edgecolor='white', alpha=0.8)

# Mengatur Label
ax.set_xticks(sudut)
ax.set_xticklabels(hobi)
ax.set_yticklabels([]) # Hilangkan angka radial agar bersih

# Judul dan Keterangan
plt.title('Eksperimen 2: Segmentasi Popularitas Hobi\n(Merah: Diatas Median, Biru: Dibawah Median)', fontsize=13, pad=20)

plt.tight_layout()
plt.show()