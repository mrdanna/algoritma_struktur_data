baris = int(input("Jumlah baris: "))
kolom = int(input("Jumlah kolom: "))

matriks = [list(map(int, input("Baris ke-%d: " % i).split()))
           for i in range(baris)]

print("\nHasil:")
for b in matriks:
    print(b)