import numpy as np

# Baris = hari (0=Senin, ..., 6=Minggu)
# Kolom = minuman (0=Kopi, 1=Teh, 2=Jus, 3=Susu)
penjualan = [
    [8, 5, 3, 4],    # Senin
    [6, 4, 2, 3],    # Selasa
    [10, 6, 5, 4],   # Rabu
    [4, 2, 1, 3],    # Kamis
    [12, 7, 6, 5],   # Jumat
    [7, 4, 3, 4],    # Sabtu
    [9, 5, 4, 4]     # Minggu
]

penjualan_np = np.array(penjualan)
TARGET_MINUMAN = 3   # Jika penjualan minuman < 3, diganti jadi 3