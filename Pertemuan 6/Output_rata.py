matriks = [
    [1, 22, 333],
    [4444, 5, 66],
    [7, 888, 9]
]

for baris in matriks:
    for elemen in baris:
        print("%6d" % elemen, end="")   # lebar 6, rata kanan
    print()