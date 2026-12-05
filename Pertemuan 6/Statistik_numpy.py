import numpy as np

A = np.array([[3, 8, 2],
              [7, 15, 4],
              [9, 6, 1]])

print("Max         :", A.max())
print("Min         :", A.min())
print("Total       :", A.sum())
print("Rata-rata   :", A.mean())
print("Max per baris:", A.max(axis=1))    # [8 15 9]
print("Max per kolom:", A.max(axis=0))    # [9 15 4]