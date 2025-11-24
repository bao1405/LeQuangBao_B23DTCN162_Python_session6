import numpy as np

arr = np.array([
    [3, 7, 4, 5],
    [3, 5, 2, 4],
    [6, 3, 9, 7],
    [4, 8, 3, 5]
])

# Theo cột (axis=0)
sum_col = arr.sum(axis=0)
mean_col = arr.mean(axis=0)
std_col = arr.std(axis=0)

# Theo hàng (axis=1)
sum_row = arr.sum(axis=1)
mean_row = arr.mean(axis=1)
std_row = arr.std(axis=1)

print("Tổng theo cột:", sum_col)
print("Trung bình theo cột:", mean_col)
print("Độ lệch chuẩn theo cột:", std_col)

print("\nTổng theo hàng:", sum_row)
print("Trung bình theo hàng:", mean_row)
print("Độ lệch chuẩn theo hàng:", std_row)