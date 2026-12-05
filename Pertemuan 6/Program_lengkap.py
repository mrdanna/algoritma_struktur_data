# ============================================
# Program: Input matriks, tampilkan rapi, hitung total
# ============================================

print("=== INPUT MATRIKS ===")
baris = int(input("Jumlah baris: "))
kolom = int(input("Jumlah kolom: "))

matriks = []
for i in range(baris):
    data = list(map(int, input("Baris ke-%d: " % i).split()))
    matriks.append(data)

# --- Output rapi ---
print()
print("=== MATRIKS ===")
for b in matriks:
    for elemen in b:
        print("%5d" % elemen, end="")
    print()

# --- Hitung total & rata-rata ---
total = 0
jumlah = 0
for b in matriks:
    for elemen in b:
        total = total + elemen
        jumlah = jumlah + 1

print()
print("Total     :", total)
print("Rata-rata :", total / jumlah)