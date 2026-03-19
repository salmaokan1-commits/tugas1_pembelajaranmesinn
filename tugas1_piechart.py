import matplotlib.pyplot as plt

# Data hobi mahasiswa
hobi = ['Main Game', 'Nonton', 'Olahraga', 'Ngoding', 'Ngonten', 'Membaca']
jumlah = [20, 18, 12, 15, 10, 8]

# Warna
warna = ['#6C5CE7', '#00B894', '#0984E3', '#FDCB6E', '#E17055', '#B2BEC3']

# Efek explode
explode = (0.05, 0, 0, 0.08, 0, 0)

plt.figure(figsize=(8, 8))

plt.pie(
    jumlah,
    labels=hobi,
    colors=warna,
    autopct='%1.1f%%',
    startangle=140,
    explode=explode,
    shadow=False,
    wedgeprops={'edgecolor': 'white'}
)

# Judul
plt.title('Hobi Mahasiswa Zaman Now', fontsize=14)

# Donut chart
centre_circle = plt.Circle((0, 0), 0.70, fc='white')
fig = plt.gcf()
fig.gca().add_artist(centre_circle)

plt.tight_layout()
plt.show()