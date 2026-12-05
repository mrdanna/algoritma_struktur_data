def swap_gagal(a, b):
    a, b = b, a      # hanya menukar lokal

x, y = 1, 2
swap_gagal(x, y)
print(x, y)          # 1 2  -> tidak berubah