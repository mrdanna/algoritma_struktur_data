data = [
    [3, 8, 2],
    [7, 15, 4]
]

for i, baris in enumerate(data):
    for j, elemen in enumerate(baris):
        print("data[%d][%d] = %d" % (i, j, elemen))

# Output:
# data[0][0] = 3
# data[0][1] = 8
# data[0][2] = 2
# data[1][0] = 7
# data[1][1] = 15
# data[1][2] = 4