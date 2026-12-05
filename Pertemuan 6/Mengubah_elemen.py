A = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

print("Sebelum :", A[1][1])    # 50
A[1][1] = 55
print("Sesudah :", A[1][1])    # 55

# Mengganti seluruh baris sekaligus
A[2] = [0, 0, 0]
for b in A:
    print(b)

# Output:
# [10, 20, 30]
# [40, 55, 60]
# [0, 0, 0]