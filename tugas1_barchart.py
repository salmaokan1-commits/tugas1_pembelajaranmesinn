import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Data
kegiatan = ['Kuliah', 'Tidur', 'Main Game', 'Nonton', 'Ngoding', 'Sosial Media']
jam = [6, 7, 3, 2, 4, 5]

# Buat DataFrame
df = pd.DataFrame({
    'Kegiatan': kegiatan,
    'Jam per Hari': jam
})

# Urutkan data
df.sort_values(by='Jam per Hari', inplace=True)

# Koordinat X
x = np.arange(len(df))

# Warna
colors = ['#74B9FF' for _ in range(len(df))]
colors[-1] = '#FF7675'  # highlight paling tinggi

plt.figure(figsize=(10, 6))

bars = plt.bar(x, df['Jam per Hari'], color=colors)

# Tambahin angka di atas bar
for bar in bars:
    tinggi = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        tinggi + 0.1,
        f'{tinggi} jam',
        ha='center'
    )

# Styling
plt.xticks(x, df['Kegiatan'], rotation=30)
plt.ylabel('Jam per Hari')
plt.title('Realita Waktu Mahasiswa')

plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.show()