import numpy as np
import time

# Tạo mảng 5x5
A = np.array([
    [ 8,12,14, 6, 4],
    [18,13, 2, 2,12],
    [ 6,18, 5,10,10],
    [ 9, 2, 4,12,12],
    [ 2, 3, 2,17, 3]
])

# Mảng 1D
B = np.array([10,20,30,40,50])

# Broadcasting cộng và trừ
add_result = A + B
sub_result = A - B

# Ufunc: căn bậc hai
sqrt_result = np.sqrt(A)

# Ufunc: cộng 5 vào toàn bộ mảng
add5_result = np.add(A, 5)

# Đo thời gian vòng lặp
start = time.time()
manual = np.zeros_like(A)
for i in range(A.shape[0]):
    for j in range(A.shape[1]):
        manual[i, j] = A[i, j] + 5
end = time.time()
loop_time = end - start

print("Kết quả cộng (broadcasting):\n", add_result)
print("\nKết quả trừ (broadcasting):\n", sub_result)
print("\nKết quả căn bậc hai (ufunc):\n", sqrt_result)
print("\nKết quả cộng 5 vào mảng (ufunc):\n", add5_result)
print("\nThời gian thực thi vòng lặp thủ công:", loop_time, "giây")