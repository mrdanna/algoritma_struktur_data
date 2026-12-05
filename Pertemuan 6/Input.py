baris = int(input("Jumlah baris: "))
kolom = int(input("Jumlah kolom: "))

matriks = []
for i in range(baris):
    baris_data = []
    for j in range(kolom):
        nilai = int(input("Elemen [%d][%d]: " % (i, j)))
        baris_data.append(nilai)
    matriks.append(baris_data)

print("\nHasil:")
for b in matriks:
    print(b)