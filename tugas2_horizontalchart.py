import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Data (Input Tetap Sama)
kegiatan = ['Kuliah', 'Tidur', 'Main Game', 'Nonton', 'Ngoding', 'Sosial Media']
jam = [6, 7, 3, 2, 4, 5]

# Buat DataFrame
df = pd.DataFrame({
    'Kegiatan': kegiatan,
    'Jam per Hari': jam
})

# Analisis Data Sederhana: Menghitung Rata-rata
rata_rata = df['Jam per Hari'].mean()

# Urutkan data berdasarkan jam terkecil ke terbesar
df.sort_values(by='Jam per Hari', ascending=True, inplace=True)

plt.figure(figsize=(10, 6))

# Output Berbeda: Menggunakan Bar Horizontal
colors = ['#A29BFE' if val < rata_rata else '#00CEC9' for val in df['Jam per Hari']]
bars = plt.barh(df['Kegiatan'], df['Jam per Hari'], color=colors)

# Tambahkan garis vertikal rata-rata (Analisis Statistik)
plt.axvline(rata_rata, color='#D63031', linestyle='--', label=f'Rata-rata: {rata_rata:.1f} jam')

# Tambahin angka di ujung bar
for bar in bars:
    lebar = bar.get_width()
    plt.text(
        lebar + 0.1,
        bar.get_y() + bar.get_height()/2,
        f'{lebar} jam',
        va='center'
    )

# Styling
plt.xlabel('Jam per Hari')
plt.title('Eksperimen 1: Analisis Durasi di Atas/Bawah Rata-rata')
plt.legend()
plt.grid(axis='x', linestyle=':', alpha=0.6)

plt.tight_layout()
plt.show()