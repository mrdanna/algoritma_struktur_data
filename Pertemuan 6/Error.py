A = [
    [1, 2, 3],
    [4, 5, 6]
]

try:
    print(A[5][0])       # baris 5 tidak ada
except IndexError:
    print("IndexError: baris melebihi batas!")

try:
    print(A[0][7])       # kolom 7 tidak ada
except IndexError:
    print("IndexError: kolom melebihi batas!")