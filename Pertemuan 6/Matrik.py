# Data nilai 2 mahasiswa, 4 mata kuliah
nilai = [
    [80, 75, 90, 85],   # mahasiswa 0
    [70, 88, 92, 78]    # mahasiswa 1
]

print("Jumlah mahasiswa :", len(nilai))       # 2
print("Jumlah mata kuliah:", len(nilai[0]))   # 4
print()

# Tampilkan per mahasiswa
for i, baris in enumerate(nilai):
    print("Mahasiswa ke-%d: %s" % (i, baris))