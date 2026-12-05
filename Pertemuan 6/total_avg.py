nilai = [
    [80, 75, 90],
    [70, 88, 92],
    [95, 60, 85]
]

total = 0
jumlah_elemen = 0

for baris in nilai:
    for elemen in baris:
        total = total + elemen
        jumlah_elemen = jumlah_elemen + 1

rata_rata = total / jumlah_elemen

print("Total       :", total)
print("Jumlah data :", jumlah_elemen)
print("Rata-rata   :", rata_rata)

# Output:
# Total       : 735
# Jumlah data : 9
# Rata-rata   : 81.66666666666667