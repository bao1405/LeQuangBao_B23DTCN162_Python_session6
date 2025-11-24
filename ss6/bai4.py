import numpy as np

A = np.array([
    [5, 6, 8],
    [7, 2, 4],
    [1, 6, 3]
])

B = np.array([10, 20, 30])

add_result = A + B
sub_result = A - B

print("A + B:\n", add_result)
print("A - B:\n", sub_result)