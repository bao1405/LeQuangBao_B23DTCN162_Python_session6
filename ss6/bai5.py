import numpy as np
import time

# 1. Mảng 1D ngẫu nhiên từ 1 đến 20
arr1 = np.random.randint(1, 21, size=10)

# 2. Vectorization: bình phương và căn bậc hai
squared = arr1 ** 2
square_root = np.sqrt(arr1)

# 3. Sử dụng ufunc
added = np.add(arr1, 5)
multiplied = np.multiply(arr1, 3)
sqrt_ufunc = np.sqrt(arr1)

# 4. So sánh tốc độ: 2D array lớn
arr2 = np.random.randint(1, 21, size=(1000, 1000))

# Vectorized
start_vec = time.time()
vec_result = np.sqrt(arr2)
end_vec = time.time()

# Loop thủ công
start_loop = time.time()
loop_result = np.zeros_like(arr2, dtype=float)
for i in range(arr2.shape[0]):
    for j in range(arr2.shape[1]):
        loop_result[i, j] = np.sqrt(arr2[i, j])
end_loop = time.time()

print("=== 1D Array ===")
print("arr1:", arr1)
print("Squared:", squared)
print("Square Root:", square_root)

print("\n=== Ufunc Results ===")
print("Add 5:", added)
print("Multiply 3:", multiplied)
print("Sqrt (ufunc):", sqrt_ufunc)

print("\n=== Time Comparison ===")
print("Vectorized sqrt:", end_vec - start_vec, "seconds")
print("Loop sqrt:", end_loop - start_loop, "seconds")