baris = int(input("Jumlah baris: "))
kolom = int(input("Jumlah kolom: "))

matriks = []
for i in range(baris):
    teks = input("Baris ke-%d: " % i)
    angka = list(map(int, teks.split()))
    matriks.append(angka)

print("\nHasil:")
for b in matriks:
    print(b)