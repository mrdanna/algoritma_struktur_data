import numpy as np

# Dari list of lists
A = np.array([[1, 2, 3],
              [4, 5, 6]])

print(A)
print("Shape :", A.shape)      # (2, 3) → 2 baris, 3 kolom
print("Dtype :", A.dtype)      # int64
print("Ndims :", A.ndim)       # 2

# Output:
# [[1 2 3]
#  [4 5 6]]
# Shape : (2, 3)
# Dtype : int64
# Ndims : 2