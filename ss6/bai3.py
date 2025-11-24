import numpy as np

arr = np.array([
    [88, 35, 62],
    [11, 98, 34],
    [64, 24, 48]
])

# Thống kê toàn mảng
Min = arr.min()
Max = arr.max()
Sum = arr.sum()
Mean = arr.mean()
STD = arr.std()

# Theo cột
SumOfColumn = arr.sum(axis=0)
MeanOfColumn = arr.mean(axis=0)

# Theo hàng
SumOfRow = arr.sum(axis=1)
MeanOfRow = arr.mean(axis=1)

print("Min:", Min)
print("Max:", Max)
print("Sum:", Sum)
print("Mean:", Mean)
print("STD:", STD)

print("SumOfColumn:", SumOfColumn)
print("MeanOfColumn:", MeanOfColumn)

print("SumOfRow:", SumOfRow)
print("MeanOfRow:", MeanOfRow)