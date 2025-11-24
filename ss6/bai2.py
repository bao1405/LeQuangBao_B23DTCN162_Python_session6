import numpy as np

# Mảng 1 chiều từ 1 đến 10
arr1 = np.arange(1, 11)

# Indexing
first_elem = arr1[0]
last_elem = arr1[-1]
middle_elem = arr1[5]   # hoặc arr1[len(arr1)//2]

# Slicing từ vị trí 2 đến 5 (index 2,3,4)
sliced_arr = arr1[2:5]

# Mảng 2 chiều 3x3
arr2 = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

row2 = arr2[1]        # hàng thứ 2
col3 = arr2[:, 2]     # cột thứ 3

print(first_elem)
print(last_elem)
print(middle_elem)
print(sliced_arr)
print(row2)
print(col3)
