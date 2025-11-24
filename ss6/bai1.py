import numpy as np

# Mảng 1 chiều từ 1 đến 10
arr1 = np.arange(1, 11)
shape1 = arr1.shape
dtype1 = arr1.dtype

# Đổi sang float
arr1_float = arr1.astype(np.float32)   # muốn float32 thì phải ép kiểu
dtype_float = arr1_float.dtype

# Mảng 2 chiều 3x3
arr2 = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

shape2 = arr2.shape
dtype2 = arr2.dtype

print("arr1:", arr1)
print("shape1:", shape1)
print("dtype1:", dtype1)
print("arr1_float:", arr1_float)
print("dtype_float:", dtype_float)

print("arr2:\n", arr2)
print("shape2:", shape2)
print("dtype2:", dtype2)
