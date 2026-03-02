import numpy as np
from scipy.optimize import linear_sum_assignment

# Tabel pekerjaan dan karyawan
cost_matrix = np.array([
    [210, 150, 130],
    [150, 175, 200],
    [200, 115, 190],
    
])

# Menerapkan Hungarian Algorithm
row_ind, col_ind = linear_sum_assignment(cost_matrix)

# Mencetak hasil penugasan optimal
print("Penugasan Optimal:")
for i in range(len(row_ind)):
    print(f"Karyawan {row_ind[i]} akan mengerjakan Pekerjaan {col_ind[i]}")

# Menghitung biaya minimum
min_cost = cost_matrix[row_ind, col_ind].sum()
print(f"\nBiaya Minimum: {min_cost}")
