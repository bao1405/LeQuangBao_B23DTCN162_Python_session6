import numpy as np

A = np.array([[6,9,7],
              [2,1,5],
              [7,8,3]], dtype=float)

# Inverse
A_inv = np.linalg.inv(A)

# Eigen decomposition of A
eigvals, eigvecs = np.linalg.eig(A)

# Eigen decomposition of inverse
eigvals_inv, eigvecs_inv = np.linalg.eig(A_inv)

# Verify A @ A_inv is identity
identity_check = A @ A_inv

# Compare eigenvalues: eigenvalues of inverse should be 1/eigvals
recip_eigvals = 1.0 / eigvals

print("\nMa trận nghịch đảo A_inv:")
print(A_inv)

print("\nGiá trị riêng của A:")
print(eigvals)

print("\nVéc tơ riêng của A (cột mỗi véc-tơ):")
print(eigvecs)
